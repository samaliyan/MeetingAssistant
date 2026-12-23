"""Checks of the real TinyASR engine and model (shared by pytest and tests/win_tinyasr_check.py)."""
import os
import threading
import time
import wave

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FA, EN = "بیمارستان", "fellow americans"


def wav(name):
    with wave.open(os.path.join(DATA, name)) as w:
        assert w.getframerate() == 16000 and w.getnchannels() == 1
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def check(app, folder, say=print):
    """folder: a downloaded tinyasr-en-fa model."""
    fa, en = wav("fa_sample.wav"), wav("en_sample.wav")
    m = app.TinyModel(folder, 2)
    assert m.langs == ["en", "fa"], m.langs
    t = time.time()
    r = m.transcribe(fa, "fa")
    say(f"Persian in {time.time() - t:.2f} s of {len(fa) / 16000:.1f} s: {len(r['text'])} letters")
    assert FA in r["text"] and r["language"] == "fa", r
    r = m.transcribe(en, "en")
    assert EN in r["text"].lower(), r
    segs = r["segments"]
    assert segs and 0 <= segs[0]["start"] < segs[-1]["end"] <= len(en) / 16000 + 0.5, segs
    # several meeting languages: the spoken one is found
    assert m.transcribe(fa, None, among=["en", "fa", "de"])["language"] == "fa"
    assert m.transcribe(en, None, among=["en", "fa", "de"])["language"] == "en"
    # not sure (silence): the language of the sentence before is kept
    m.transcribe(fa, None, among=["en", "fa"])
    assert m.transcribe(np.zeros(24000, np.float32), None, among=["en", "fa"])["language"] == "fa"
    # speech from the very first moment is not lost (it needs the silence put before it)
    loud = np.flatnonzero(np.abs(en) > 0.05)[0]
    assert m.transcribe(en[loud:], "en")["text"]
    # sound that is no speech, broken or empty sound: no crash, no invented sentence
    rng = np.random.RandomState(1)
    for x in (np.zeros(0), np.zeros(10), np.zeros(16000), np.full(16000, np.nan), np.full(8000, np.inf), rng.randn(48000) * 0.02,
              np.ones(16000) * 5):
        assert len(m.transcribe(x.astype(np.float32), "en")["text"]) < 12
    try:
        m.transcribe(en, "de")
        raise SystemExit("a language the model does not know was accepted")
    except app.ModelUnavailable:
        pass
    # closed while a sentence is being written: that one ends well, then the memory is freed
    got = []
    th = threading.Thread(target=lambda: got.append(m.transcribe(np.tile(fa, 6), "fa")))
    th.start()
    time.sleep(0.1)
    m.free()
    th.join(60)
    assert got and FA in got[0]["text"] and m.handle is None
    try:
        m.transcribe(en, "en")
        raise SystemExit("a closed model was used")
    except RuntimeError:
        pass
    # through the program's own local-model slot, with the languages chosen in Setup
    app.LOCAL.meeting_langs = lambda: ["fa", "en"]
    app.LOCAL.load(folder)
    assert app.LOCAL.wait(60) and app.LOCAL.ready(), app.LOCAL.error
    r = app.LOCAL.transcribe(fa, "", None, "network exam", quick=True)
    assert FA in app.clean_transcript(r), r
    segs, lang = app.LOCAL.transcribe_long(np.concatenate([fa, np.zeros(32000, np.float32), fa]), None, None)
    assert lang == "fa" and len(segs) >= 2 and segs[-1]["start"] > len(fa) / 16000, segs
    b = app.LOCAL.bench()
    assert b["quick"] < 5, b
    app.LOCAL.unload()
    say("TinyASR: all checks passed")
