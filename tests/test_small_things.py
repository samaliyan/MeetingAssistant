"""6.48: what goes into an export, the last problem and its fix, a sample answer, trying the keys."""
import json

import pytest

PARTS = ("translation", "answers", "marks", "summary", "my_notes", "coach", "screens", "about")


def full_session(app):
    s = app.Session(app.sanitize({"context": "Job at SecretCorp"}))
    b = s.started.timestamp()
    s.add("them", b + 1, b + 2, "What is Kafka?", "en", [], translation="TRANSLATED", answer="ANSWERED",
          answer_fa="MEANING", explain="EXPLAINED", explain_q="WORD", marked=True, qhint="HINT")
    s.add("screen", b + 3, b + 4, "SCREENROW", "en", [], answer="B", ans_state="done")
    s.summary, s.notes_full, s.my_notes, s.feedback = "SUMMED", "FULLNOTES", "PRIVATE", "REVIEWED"
    s.tasks = [{"kind": "task", "what": "TASKED", "owner": "", "due": "", "quote": "", "t": b, "who": "", "done": False}]
    s.screens = [{"t": b, "text": "SCREENED"}]
    s.coach_notes = {"advice": ["NOTED"]}
    return s


WORDS = {"translation": ["TRANSLATED"], "answers": ["ANSWERED", "MEANING", "EXPLAINED", "WORD"], "marks": ["★"],
         "summary": ["SUMMED", "FULLNOTES", "TASKED"], "my_notes": ["PRIVATE", "FULLNOTES"], "coach": ["REVIEWED"],
         "screens": ["SCREENED", "SCREENROW"], "about": ["SecretCorp"]}


@pytest.mark.parametrize("part", PARTS)
def test_a_part_left_out_is_in_no_file(app, part):
    s = full_session(app)
    word = app.export_bytes(s, "docx", preview=True).decode("utf-8")
    assert all(w in word for ws in WORDS.values() for w in ws), word
    for fmt in ("docx", "txt", "json", "srt", "vtt"):
        out = app.export_bytes(s, fmt, [part], preview=True).decode("utf-8")
        assert "What is Kafka?" in out
        for w in WORDS[part] + (["HINT", "NOTED"] if part == "coach" else []):
            assert w not in out, (fmt, w)
    assert '"marked": true' not in app.export_bytes(s, "json", ["marks"]).decode("utf-8")
    assert s.ordered()[0]["translation"] == "TRANSLATED" and s.my_notes == "PRIVATE" and s.ordered()[0]["marked"]   # not changed


def test_full_notes_go_with_the_own_notes_even_when_those_were_emptied(app):
    s = full_session(app)
    s.my_notes = ""
    for fmt in ("docx", "txt", "json"):
        assert "FULLNOTES" not in app.export_bytes(s, fmt, ["my_notes"], preview=True).decode("utf-8")


def test_everything_by_default_and_unknown_parts(app):
    s = full_session(app)
    assert json.loads(app.export_bytes(s, "json")) == json.loads(json.dumps(s.state()))
    assert app.clean_skip("my_notes, nonsense,answers,answers") == ["answers", "my_notes"]
    assert app.clean_skip(None) == app.clean_skip(5) == app.clean_skip([1, {}]) == []
    assert app.sanitize({"export_skip": "x,coach"})["export_skip"] == "coach"
    assert app.sanitize({"export_skip": ["coach"]})["export_skip"] in ("", "coach")


@pytest.mark.parametrize("text,level,word,tab", [
    ("Groq rejected the API key: Invalid API Key", "error", "key", "connection"),
    ("answer error: Groq: HTTP 429 rate limit reached", "info", "limit", "connection"),
    ("save failed: [Errno 28] No space left on device", "info", "disk", "log"),
    ("system sound failed on Speakers: unanticipated host error", "error", "sound device", "audio"),
    ("Live them: the connection is too slow — 3.0 s of audio could not be sent", "warn", "too slow", "connection"),
    ("answer error: OpenRouter error 503: upstream meta-llama/llama-3.3-70b-instruct:free", "info", "internet", "connection"),
    ("Groq: The model 'meta-llama/llama-4-maverick-17b-128e-instruct' does not exist", "error", "not offered", "connection"),
    ("answer error: The service's free limit is reached. Try again in 40 s.", "info", "free limit", "connection"),
    ("answer error: Groq took too long to respond.", "info", "did not answer", "connection"),
    ("answer error: The local AI model is still loading.", "info", "still loading", "connection"),
    ("Local model failed: Vosk could not read this model folder (damaged, or not a Vosk model).", "error", "smaller model", "connection"),
    ('start failed: Traceback (most recent call last):\n  File "_client.py", line 401, in f\nKeyError: 3', "error", "Try once more", "log"),
    ("model download failed: Not enough free disk space: 900 MB needed, 100 MB free.", "warn", "disk", "log"),
    ("vosk download failed: the model file was damaged (x) — press Download again", "warn", "download", "connection"),
    ("answer error: The program cannot read .xyz files by itself (unknown format). Install ffmpeg (then every audio works)", "info", "mp3", "log"),
    ("answer error: The local model cannot read pictures. Choose an online service", "info", "pictures", "connection"),
    ("answer error: Vosk cannot read folders whose path has non-English letters.", "info", "English letters", "log"),
    ("NVIDIA support download failed: Windows did not allow installing the NVIDIA files (in use)", "warn", "in use", "log"),
    ("answer error: Vosk could not start", "info", "smaller model", "connection"),
    ("the meeting sound index could not be written: x", "warn", "disk", "log"),
    ("explain error: Groq closed the answer without sending anything", "info", "service had a problem", "connection"),
    ("start failed: Traceback (most recent call last):\n  File \"app.py\", line 9, in f\nKeyError: 'device'", "error", "Try once more", "log"),
    ("UI error: Cannot read properties of undefined (reading 'connect')", "info", "Try once more", "log"),
    ("vosk download: Traceback (most recent call last):\n  File \"x\", line 5\nhttpx.ConnectTimeout: timed out", "info", "did not answer", "connection"),
    ("model download: Traceback (most recent call last):\n  File \"x\", line 5\nValueError: odd", "info", "download did not finish", "connection"),
    ("Test Answers · Local AI: FAILED — The local AI model is not loaded: Model file not found: C:\\\\a.gguf", "error", "smaller model", "connection"),
    ("answer error: Groq error 503: The service is busy", "info", "did not answer", "connection"),
    ("answer error: Rate limit: The model is busy, too many requests", "info", "free limit", "connection"),
    ("answer error: X error 400: invalid api key, check your base url", "info", "accept the key", "connection"),
    ("answer error: Groq error 500: NameError in backend", "info", "did not answer", "connection"),
    ("answer error: X error 400: Generated JSON did not match the expected schema", "info", "service had a problem", "connection"),
    ("Live speech-to-text stopped for your microphone: no answer from the live service", "error", "service had a problem", "connection"),
    ("something nobody has seen", "error", "Try once more", "log"),
])
def test_the_fix_of_a_problem(app, text, level, word, tab):
    f = app.problem_fix(text, level)
    assert word in f["text"] and f["open"] == tab


def test_ordinary_lines_are_no_problem(app):
    for t in ("Groq connected through the proxy, 120 ms", "meeting started", "audio device chosen: Speakers"):
        assert app.problem_fix(t, "info") is None
    assert app.problem_fix("Model download through the proxy: slow", "warn") is None


def bare(app, **cfg):
    a = app.App.__new__(app.App)
    a.cfg, a.running, a.stopping = app.sanitize(cfg), False, False
    a.overlay = app.Overlay.__new__(app.Overlay)
    a.overlay.app, a.overlay.on = a, False
    return a


def test_trying_the_keys_never_acts_in_a_meeting(app):
    a = bare(app)
    o = a.overlay
    normal = o.wanted_keys()
    assert "g_answer" not in normal                      # (a key of a meeting)
    assert a.api_keys_try(True)["ok"] and o.trying()
    assert {"g_answer", "g_overlay"} <= set(o.wanted_keys())
    a.running = True
    assert not o.trying() and not a.api_keys_try(True)["ok"]       # a meeting started: the keys work again
    a.running = False
    assert a.api_keys_try(False)["ok"] and o.wanted_keys() == normal


def test_sample_answer_uses_the_style_in_the_box(app):
    a = bare(app, answer_style="SAVED", context="the role")
    seen = []
    eng = app.Engine.__new__(app.Engine)
    eng.cfg = a.cfg
    eng.chat_targets = lambda t: []
    eng.run_chat = lambda chain, msgs, *k, **kw: seen.append(msgs) or "The answer.\n###\nمعنی"
    a.tool_engine = lambda: eng
    r = a.api_style_sample("LIKE A PIRATE")
    assert r["ok"] and r["answer"] == "The answer." and r["answer_fa"] == "معنی" and r["question"] == a.SAMPLE_QUESTION
    assert "LIKE A PIRATE" in seen[0][0]["content"] and "SAVED" not in seen[0][0]["content"]
    assert a.cfg["answer_style"] == "SAVED"
    a.cfg["features"] = {"answers": False}
    assert not a.api_style_sample("x")["ok"] and len(seen) == 1
