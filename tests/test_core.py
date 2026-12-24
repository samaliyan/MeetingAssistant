"""Tests for the parts that need no audio device and no network: pytest tests/"""
import json
import os
import time

import datetime
import pytest


# ---- settings -----------------------------------------------------------------------------
def test_defaults_are_valid(app):
    c = app.sanitize({})
    assert c["languages"] == ["en"] and c["my_language"] == "fa" and c["answer_language"] == "same"
    assert c["config_version"] == app.CONFIG_VERSION


def test_bad_values_are_fixed(app):
    c = app.sanitize({"languages": ["EN", "xx", "fr", "fr"], "my_language": "zz", "answer_language": "??",
                      "sensitivity": 99, "theme": "neon", "stt_provider": "missing"})
    assert c["languages"] == ["en", "fr"]
    assert c["my_language"] == "fa" and c["answer_language"] == "same"
    assert c["sensitivity"] == 10 and c["theme"] == "system" and c["stt_provider"] == "groq"


def test_answer_lines_is_on_by_default_and_can_be_turned_off(app):
    """6.40: the answer is shown one sentence per line; the switch in Setup › Me & answers turns it off."""
    assert app.sanitize({})["answer_lines"] is True
    assert app.sanitize({"answer_lines": False})["answer_lines"] is False
    page = open(os.path.join(app.WEB_DIR, "index.html"), encoding="utf-8").read()
    assert 'data-key="answer_lines"' in page and "function sentences(" in page


def test_legacy_single_language_key_is_converted(app):
    with open(app.CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"config_version": app.CONFIG_VERSION, "language": "de", "api_key": " gsk_x "}, f)
    c = app.load_config()
    assert c["languages"] == ["de"] and c["api_key"] == "gsk_x" and "language" not in c


# ---- languages ----------------------------------------------------------------------------
def test_language_rules(app):
    c = app.sanitize({"languages": ["en"], "my_language": "de"})
    assert app.fixed_lang(c) == "en"
    assert "German" in app.translate_system(c)
    assert "same language as the NEW line (English)" in app.answer_lang_rule(c)
    assert "German" in app.meaning_rule(c, "en")          # answer in English -> its meaning in German
    c["answer_language"] = "de"
    assert app.meaning_rule(c, "en") == ""                # the answer is already in my language


def test_reply_language_check(app):
    assert app.in_language("سلام، حالت چطوره؟", "fa")
    assert not app.in_language("Hello there", "fa")
    assert app.in_language("Hallo zusammen", "de")        # Latin letters are not checked
    assert app.LANG_CODES["english"] == "en" and app.LANG_CODES["castilian"] == "es"


# ---- small helpers ----------------------------------------------------------------------------
def test_token_check_never_raises(app):
    assert app.token_ok("abc", "abc")
    assert not app.token_ok("é", "abc") and not app.token_ok(None, "abc") and not app.token_ok("", "abc")


def test_split_answer(app):
    assert app.split_answer("Sure, I can.\n###\nحتماً.") == ("Sure, I can.", "حتماً.")
    assert app.split_answer("Only English") == ("Only English", "")


def test_filler(app):
    assert app.is_filler("Okay, great.")
    assert not app.is_filler("What is the difference between OSPF and EIGRP?")


# ---- free-plan limits ------------------------------------------------------------------------
def test_quota_record_and_refund(app):
    q = app.SttQuota("m")
    now = time.time()
    handles = []
    for i in range(app.STT_RPM):
        assert q.can_send(now, 3)
        handles.append(q.record(now - 50 + i, 3 + i * 0.1))
    assert not q.can_send(now, 3)                         # requests per minute used up
    total = q.billed_sum
    q.refund(handles[0])                                  # an older request: exactly that one is taken back
    assert q.can_send(now, 3) and q.recent() == app.STT_RPM - 1
    assert abs(q.billed_sum - (total - max(app.MIN_BILLED, 3))) < 1e-9
    q.refund(handles[0])                                  # twice does nothing
    assert q.recent() == app.STT_RPM - 1


# ---- meetings --------------------------------------------------------------------------------
def test_meeting_is_kept_for_continue(app):
    cfg = app.sanitize({})
    s = app.Session(cfg)
    e = s.add("them", time.time(), time.time() + 2, "Can you introduce yourself?", "en", [1])
    s.update(e["id"], translation="خودت را معرفی کن", tr_state="done", answer="Sure.", ans_state="done")
    s.save_if_dirty()
    assert os.path.isfile(s.path) and os.path.isfile(app.LAST_MEETING)
    back = app.Session.load_last(cfg)
    rows = back.ordered()
    assert back.path == s.path and len(rows) == 1 and rows[0]["answer"] == "Sure."
    assert back.answered_before(time.time() + 10, 5) == [("Can you introduce yourself?", "Sure.")]
    back.resumes.append(time.time() + 5)
    back.add("them", time.time() + 6, time.time() + 7, "Thanks.", "en", [2])
    back.save_if_dirty()
    with open(s.path, encoding="utf-8") as f:
        assert "continued at" in f.read()


def test_strip_think(app):
    assert app.strip_think("<think>a <think>b</think> c</think> answer") == "answer"
    assert app.strip_think("text <think>still thinking") == "text "
    assert app.strip_think("plain") == "plain"


def test_proxy_password_is_hidden(app):
    assert app.mask_proxy("http://user:secret@127.0.0.1:8080") == "http://user:***@127.0.0.1:8080"
    assert app.mask_proxy("socks5://127.0.0.1:1080") == "socks5://127.0.0.1:1080"


def test_limits_are_readable(app):
    h = {"x-ratelimit-limit-requests": "14400", "x-ratelimit-remaining-requests": "14390",
         "x-ratelimit-limit-tokens": "6000", "x-ratelimit-remaining-tokens": "5990",
         "x-ratelimit-reset-requests": "2m59.56s"}
    lines = app.describe_limits(h, groq=True)
    assert "14,390 of 14,400 requests today left (full again in 3 min)" in lines
    assert any("tokens this minute" in x for x in lines)


# ---- the local web server (what the window talks to) -------------------------------------------
def test_http_api_needs_the_key(app):
    import threading
    import httpx
    a = app.App()
    app.Handler.app = a
    srv = app.ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        with httpx.Client(trust_env=False, timeout=10) as c:
            assert c.get(base + "/").status_code == 403                        # no key: no page, no key inside
            r = c.get(base + "/?t=" + a.token)
            assert r.status_code == 200 and a.token in r.text and "ma_key" in r.headers.get("set-cookie", "")
            assert c.get(base + "/").status_code == 200                        # a reload works with the cookie
            with httpx.Client(trust_env=False, timeout=10) as other:
                assert other.post(base + "/api/devices", json={}).status_code == 403
                assert other.post(base + "/api/devices", json={}, headers={"X-Token": "wrong"}).status_code == 403
            h = {"X-Token": a.token}
            r = c.post(base + "/api/save_config?x=1", json={"languages": ["fr", "en"], "my_language": "de"}, headers=h)
            cfg = r.json()["config"]
            assert cfg["languages"] == ["fr", "en"] and cfg["my_language"] == "de" and "api_key" not in cfg
            bad = c.post(base + "/api/save_config", content=b'{"languages": [', headers={**h, "Content-Type": "application/json"})
            assert bad.status_code == 400                                       # half a request is never acted on
            r = c.post(base + "/api/save_config", json={"llm_model": "C:/x.gguf", "local_bench": {"quick": "x"}},
                       headers=h).json()
            assert r["config"]["llm_model"] == "" and r["config"]["local_bench"] == {}   # only their own actions set these
            assert c.get(base + "/?t=" + a.token).headers.get("x-frame-options") == "DENY"
            assert c.post(base + "/api/nothing_like_this", json={}, headers=h).json()["ok"] is False
    finally:
        srv.shutdown()
        a.closing.set()


def test_local_ai_is_a_service(app):
    c = app.sanitize({"tr_provider": "llm", "ans_provider": "llm", "tr_model": "x", "llm_model": "/m.gguf"})
    assert c["tr_provider"] == "llm" and c["tr_model"] == ""
    c2 = app.sanitize({"stt_provider": "llm"})
    assert c2["stt_provider"] == "groq"                                          # it cannot do speech to text
    assert app.clean_providers([{"id": "llm"}, {"id": "local"}, {"id": "ok", "models": "gpt-4"}]) == [
        {**app.clean_providers([{"id": "ok"}])[0]}]


# ---- audit round: odd files and inputs never stop the program ----------------------------------
def test_odd_settings_file_is_survived(app):
    with open(app.CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"config_version": "5", "sensitivity": 1e400, "transcribe_me": "false", "tr_provider": "My Service",
                   "providers": [{"id": "My Service", "name": "X", "caps": {"chat": "odd"}}]}, f)
    c = app.load_config()
    assert c["transcribe_me"] is False and c["sensitivity"] == app.DEFAULTS["sensitivity"]
    assert c["tr_provider"] == "myservice" and c["providers"][0]["caps"] == {}


def test_damaged_last_meeting_is_ignored(app):
    for bad in ('{"path": 5}', '[]', '{"path": "x.md", "entries": {"a": 1}}', '{"entries": [1, 2]}', "not json"):
        with open(app.LAST_MEETING, "w", encoding="utf-8") as f:
            f.write(bad)
        assert app.Session.load_last(app.sanitize({})) is None
    s = app.Session(app.sanitize({}))
    s.add("them", time.time(), time.time() + 1, "Hello", "en", [1])
    s.save_if_dirty()
    with open(app.LAST_MEETING, encoding="utf-8") as f:
        d = json.load(f)
    d["entries"].append({"t0": None, "text": 5})              # a damaged line is skipped, the rest is kept
    d["resumes"] = "abc"
    with open(app.LAST_MEETING, "w", encoding="utf-8") as f:
        json.dump(d, f)
    back = app.Session.load_last(app.sanitize({}))
    assert back is not None and len(back.ordered()) == 1 and back.resumes == []


def test_proxy_password_with_odd_characters_is_hidden(app):
    assert app.mask_proxy("http://u:p/ss@1.2.3.4:8080") == "http://u:***@1.2.3.4:8080"
    assert "ss@" not in app.mask_proxy("socks5://u:p@ss@h:1")


def test_network_paths_are_refused(app):
    assert app.is_network_path(r"\\server\share\a.mp3") and app.is_network_path("//server/x")
    assert not app.is_network_path(r"C:\Users\a.mp3")


def test_retry_after_forms(app):
    class R:
        def __init__(self, h):
            self.headers = h
    assert app.retry_after_seconds(R({"retry-after": "12"})) == 12
    assert app.retry_after_seconds(R({"x-ratelimit-reset-requests": "45s"})) == 45
    assert app.retry_after_seconds(R({"x-ratelimit-reset-requests": "2h0m0s"})) == 60
    assert app.retry_after_seconds(R({"retry-after": "inf"})) == 5.0
    assert app.retry_after_seconds(R({})) == 5.0


def test_quota_is_given_back_when_a_sentence_is_dropped(app):
    eng_q = app.SttQuota("whisper-large-v3-turbo")
    h = eng_q.record(time.time(), 4)
    eng_q.refund(h)
    assert eng_q.recent() == 0 and eng_q.billed_sum == 0


def test_continue_copy_is_written_at_the_end(app):
    """A regular save during the meeting may skip the 'Continue' copy; the final save must still write it."""
    cfg = app.sanitize({})
    s = app.Session(cfg)
    e = s.add("them", time.time(), time.time() + 2, "First question?", "en", [1])
    s.save_if_dirty()                                   # writes both files
    s.update(e["id"], answer="Late answer.", ans_state="done")
    s.save_if_dirty(final=False)                        # within 5 s: the 'Continue' copy is skipped
    s.save_if_dirty()                                   # nothing new, but the copy is still behind
    back = app.Session.load_last(cfg)
    assert back.ordered()[0]["answer"] == "Late answer."


def test_continue_copy_is_at_most_5_seconds_behind(app):
    """After a crash 'Continue' has the meeting up to a few seconds before it (it was up to 20 s)."""
    cfg = app.sanitize({})
    s = app.Session(cfg)
    s.add("them", time.time(), time.time() + 2, "First line.", "en", [1])
    s.save_if_dirty()
    s.add("them", time.time() + 3, time.time() + 5, "Second line.", "en", [2])
    s.state_t -= 6                                      # 6 s later, a regular save during the meeting
    s.save_if_dirty(final=False)
    assert [r["text"] for r in app.Session.load_last(cfg).ordered()] == ["First line.", "Second line."]
    # quick to write: it stays every 5 s; a slow disk (writing took over 1 s) makes it every 20 s
    s.add("them", time.time() + 6, time.time() + 8, "Third line.", "en", [3])
    real = app.time.time
    t = [real()]
    app.time.time = lambda: t[0]
    try:
        s.state_t = t[0] - 6
        s.save_if_dirty(final=False)                        # the clock does not move: the write took no time
        assert s.state_every == 5.0
        s.add("them", t[0] + 9, t[0] + 10, "Fourth line.", "en", [4])
        orig = app.json.dumps

        def slow(*a, **k):
            t[0] += 1.5                                     # this write takes 1.5 s
            return orig(*a, **k)
        app.json.dumps = slow
        try:
            s.state_t = t[0] - 6
            s.save_if_dirty(final=False)
        finally:
            app.json.dumps = orig
        assert s.state_every == 20.0
    finally:
        app.time.time = real


def test_keys_are_encrypted_in_the_settings_file(app):
    """API keys and a proxy password are written encrypted (DPAPI on Windows; a stand-in here) and read back;
    old plain files still load; a key that cannot be read (another Windows user) is empty, with a note."""
    import json as _json
    fake = lambda data, protect: bytes(b ^ 0x5A for b in data)          # a stand-in for Windows' DPAPI
    old = app.SECRET_CODEC[0]
    app.SECRET_CODEC[0] = fake
    try:
        cfg = app.sanitize({"api_key": "gsk_" + "a" * 40, "proxy": "http://me:secret@10.0.0.1:8080",
                            "providers": [{"id": "p1", "name": "Mine", "kind": "openai", "base_url": "https://x.example/v1",
                                           "api_key": "sk-" + "b" * 30}]})
        app.save_config(cfg)
        raw = open(app.CONFIG_PATH, encoding="utf-8").read()
        assert "gsk_" not in raw and "sk-bbb" not in raw and "secret" not in raw and raw.count(app.SECRET_TAG) == 3
        back = app.load_config()
        assert back["api_key"] == cfg["api_key"] and back["proxy"] == cfg["proxy"]
        assert back["providers"][0]["api_key"] == "sk-" + "b" * 30
        app.save_config(back)                                          # the backup copy is encrypted too
        assert "gsk_" not in open(app.CONFIG_PATH + ".bak", encoding="utf-8").read()
        # a plain file from an older version still loads (and is encrypted at the next save)
        with open(app.CONFIG_PATH, "w", encoding="utf-8") as f:
            _json.dump({"config_version": app.CONFIG_VERSION, "api_key": "gsk_" + "c" * 40}, f)
        assert app.load_config()["api_key"] == "gsk_" + "c" * 40
        # another Windows user: cannot be read -> empty, and the user is told
        app.save_config(app.sanitize({"api_key": "gsk_" + "d" * 40}))
        def broken(data, protect):
            if protect:
                return fake(data, protect)
            raise OSError("not this user")
        app.SECRET_CODEC[0] = broken
        app.CONFIG_NOTE.clear()
        assert app.load_config()["api_key"] == ""
        assert any("could not be read" in n for n in app.CONFIG_NOTE)
        app.CONFIG_NOTE.clear()
        # no codec (not Windows): written as it is
        app.SECRET_CODEC[0] = None
        assert app.protect_secret("abc") == "abc"
    finally:
        app.SECRET_CODEC[0] = old


def test_a_key_that_cannot_be_read_here_is_never_destroyed(app):
    """The folder opened on another PC / Windows account: its keys cannot be read there (empty), but saving any
    other setting there must write them back unchanged - back on the first PC they still work. A new key given
    there replaces it."""
    fake = lambda data, protect: bytes(b ^ 0x5A for b in data)
    old = app.SECRET_CODEC[0]
    try:
        app.SECRET_CODEC[0] = fake
        app.save_config(app.sanitize({"api_key": "gsk_" + "e" * 40, "proxy": "http://u:pw@1.2.3.4:80"}))
        enc = open(app.CONFIG_PATH, encoding="utf-8").read()

        def other_user(data, protect):
            if protect:
                return fake(data, protect)
            raise OSError("another user")
        app.SECRET_CODEC[0] = other_user
        here = app.load_config()
        assert here["api_key"] == "" and here["proxy"] == ""
        here["answer_size"] = 31
        app.save_config(here)                                       # some other setting is saved there
        app.save_config(here)                                       # (twice: the backup copy too)
        import json as _j
        now = _j.load(open(app.CONFIG_PATH, encoding="utf-8"))
        was = _j.loads(enc)
        assert now["api_key"] == was["api_key"] and now["proxy"] == was["proxy"]
        app.SECRET_CODEC[0] = fake                                  # back on the first PC
        back = app.load_config()
        assert back["api_key"] == "gsk_" + "e" * 40 and back["proxy"] == "http://u:pw@1.2.3.4:80"
        # on the other PC a new key is given: it replaces the old one
        app.SECRET_CODEC[0] = other_user
        here = app.load_config()
        app.forget_kept_secret("api_key")
        here["api_key"] = "gsk_" + "f" * 40
        app.save_config(here)
        app.SECRET_CODEC[0] = fake
        assert app.load_config()["api_key"] == "gsk_" + "f" * 40
    finally:
        app.SECRET_CODEC[0] = old
        app.SECRETS_KEPT.clear()
        app.CONFIG_NOTE.clear()


# ---- 6.40: the meeting file and its 'Continue' copy -----------------------------------------
def _last_copy(app):
    with open(app.LAST_MEETING, encoding="utf-8") as f:
        return json.load(f)


def test_continue_copy_catches_up_in_a_quiet_period(app):
    """A save inside the 5 s pause skips the 'Continue' copy; the next tick writes it even when nobody speaks."""
    s = app.Session(app.sanitize({}))
    s.add("them", time.time(), time.time() + 1, "first line", "en", [])
    s.save_if_dirty(final=False)
    assert len(_last_copy(app)["entries"]) == 1
    s.add("them", time.time(), time.time() + 1, "second line", "en", [])
    s.save_if_dirty(final=False)                               # too soon: only the meeting file
    assert len(_last_copy(app)["entries"]) == 1
    s.state_t -= 30                                   # ... 30 quiet seconds later
    s.save_if_dirty(final=False)
    assert len(_last_copy(app)["entries"]) == 2


def test_half_character_never_stops_saving(app):
    """A lone surrogate (an emoji cut in two by a stream) is replaced; the copy, the export and events go on."""
    s = app.Session(app.sanitize({}))
    e = s.add("them", time.time(), time.time() + 1, "hello \ud83d", "en", [])
    s.update(e["id"], answer="fine \ude00", ans_state="done")
    s.add("them", time.time() + 2, time.time() + 3, "later line", "en", [])
    s.save_if_dirty(final=True)
    d = _last_copy(app)
    assert len(d["entries"]) == 2
    json.dumps(d, ensure_ascii=False).encode("utf-8")
    hub = app.Hub()
    q = hub.subscribe() if hasattr(hub, "subscribe") else None
    hub.publish("toast", text="bad \ud83d")
    if q is not None:
        q.get_nowait().encode("utf-8")


def test_continue_keeps_the_file_as_it_was_once(app):
    """The first save after Continue keeps the earlier .md as .bak: it may hold lines the copy did not have."""
    s = app.Session(app.sanitize({}))
    s.add("them", time.time(), time.time() + 1, "kept line", "en", [])
    s.save_if_dirty(final=True)
    with open(s.path, "a", encoding="utf-8") as f:
        f.write("\nONLY-IN-THE-FILE\n")
    r = app.Session.load_last(app.sanitize({}))
    assert r is not None
    r.add("them", time.time(), time.time() + 1, "after continue", "en", [])
    r.save_if_dirty(final=True)
    with open(r.path + ".bak", encoding="utf-8") as f:
        assert "ONLY-IN-THE-FILE" in f.read()


def test_page_error_never_logs_the_session_key(app):
    a = app.App()
    seen = []
    old = app.log
    app.log = lambda *x, **k: seen.append(" ".join(map(str, x)))
    try:
        a.api_ui_error("boom", f"at f (http://127.0.0.1:1/?t={a.token}:1:1)")
    finally:
        app.log = old
    assert seen and a.token not in " ".join(seen)


# ---- 6.41: small fixes from an outside review -------------------------------------------------
def _segmenter(app, sens=6, source="me"):
    import numpy as np
    events = []
    seg = app.Segmenter(source, 16000, sens, lambda kind, *a, **k: events.append((kind, k)))
    n = int(16000 * app.FRAME_SEC)
    t = np.arange(n) / 16000.0
    loud = (np.sin(2 * np.pi * 220 * t) * 0.3).astype("float32")
    room = (np.random.RandomState(2).randn(n) * 0.0004).astype("float32")
    for _ in range(int(3.0 / app.FRAME_SEC)):              # a quiet room first (sets the noise floor)
        seg.feed(room)
    return seg, events, loud, np.zeros(n, dtype="float32")


def test_forced_cut_at_the_last_frame_starts_no_empty_sentence(app):
    seg, events, loud, silent = _segmenter(app)
    for _ in range(10):
        seg.feed(loud)
    assert seg.active
    seg.rms = [1.0] * (len(seg.rms) - 1) + [0.0]          # the quietest moment is the very last frame
    seg._cut()
    assert not seg.active and seg.frames == []
    assert [k for k, _ in events] == ["start", "discard"] or [k for k, _ in events] == ["start", "segment"]
    for _ in range(10):                                    # the next sound starts a sentence as usual
        seg.feed(loud)
    assert seg.active and [k for k, _ in events].count("start") == 2


def test_start_time_goes_back_as_far_as_the_sensitivity_needed(app):
    for sens in (6, 1):
        now = [100.0]
        seg, events, loud, _silent = _segmenter(app, sens)
        seg.clock = lambda: now[0]
        for _ in range(seg.need_loud):
            seg.feed(loud)
        assert seg.active
        assert abs((100.0 - seg.t0) - seg.need_loud * app.FRAME_SEC) < 1e-6


def test_pause_update_is_not_skipped_by_a_long_silent_step(app):
    seg, events, loud, _silent = _segmenter(app, source="them")
    seg.spec_final = True
    for _ in range(40):                                    # 1.2 s of speech
        seg.feed(loud)
    seg.silence(0.25)                                      # one step right over the old 0.1 - 0.2 s window
    assert [k for k, kw in events if k == "preview" and kw.get("spec")] == ["preview"]
    seg.silence(0.05)                                      # ... and only once per pause
    assert len([k for k, kw in events if k == "preview"]) == 1


def test_proxy_with_only_a_password_is_logged_in_to(app):
    import socket
    import threading
    got = {}

    def serve(srv, kind):
        c, _ = srv.accept()
        with c:
            if kind == "http":
                data = b""
                while b"\r\n\r\n" not in data:
                    data += c.recv(4096)
                got["http"] = data
                c.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")
            else:
                got["hello"] = c.recv(16)
                c.sendall(b"\x05\x02")
                got["login"] = c.recv(600)
                c.sendall(b"\x01\x00")
                c.recv(600)
                c.sendall(b"\x05\x00\x00\x01" + bytes(6))

    for kind, scheme in (("http", "http"), ("socks", "socks5")):
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        th = threading.Thread(target=serve, args=(srv, kind), daemon=True)
        th.start()
        s = app.open_tunnel("example.com", 443, f"{scheme}://:secret@127.0.0.1:{srv.getsockname()[1]}", timeout=5)
        s.close()
        th.join(5)
        srv.close()
    assert b"Proxy-Authorization: Basic " in got["http"]
    assert got["hello"] == b"\x05\x02\x00\x02" and got["login"] == b"\x01\x00\x06secret"


def test_a_whole_answer_counts_its_real_tokens(app):
    """A service that ignores "stream" sends one JSON answer: its own token count is recorded, not an estimate."""
    import httpx
    seen = []
    old_rec, real = app.record_usage, app.httpx.Client
    app.record_usage = lambda name, **k: seen.append(k)
    reply = {"choices": [{"message": {"content": "hello there"}}], "usage": {"total_tokens": 4321}}
    app.httpx.Client = lambda **kw: real(transport=httpx.MockTransport(lambda req: httpx.Response(200, json=reply)),
                                         **{k: v for k, v in kw.items() if k not in ("proxy", "transport")})
    try:
        api = app.GroqAPI("gsk_" + "x" * 40, "")
        text = api.chat_stream("some-model", [{"role": "user", "content": "hi"}], 50, 0.2, None, lambda t: True)
    finally:
        app.record_usage, app.httpx.Client = old_rec, real
        try:
            api.close()
        except Exception:
            pass
    assert text == "hello there" and seen and seen[-1].get("tokens") == 4321


# ---- 6.44: strict audit ---------------------------------------------------------------------
def test_no_id_is_used_twice_on_the_page(app):
    """"Help me say" was dead: its text box had the same id as a line of the say card, and the page took the first."""
    import collections
    import re
    page = open(os.path.join(app.WEB_DIR, "index.html"), encoding="utf-8").read()
    ids = collections.Counter(re.findall(r'\bid="([A-Za-z][\w-]*)"', page))
    twice = [k for k, n in ids.items() if n > 1 and k not in ("bigStart", "openFolder", "voskFix")]     # (one of several versions of one box)
    assert not twice, twice


def test_a_service_that_does_not_reply_is_not_asked_twice(app, monkeypatch):
    a = app.App()
    eng = a.tool_engine()
    asked = []

    def chat(client, model, messages, max_tokens, temperature, effort, on_text, wait=None):
        asked.append((model, wait))
        if model == "silent":
            raise app.SlowReply("took too long")
        return "fine"
    monkeypatch.setattr(app, "chat_compat", chat)
    monkeypatch.setattr(a, "get_api", lambda pid=None: object())
    chain = [("groq", "silent", None), ("groq", "good", None)]
    assert eng.run_chat(chain, [], 10, 0.2, lambda t: None, hurry=True) == "fine"
    assert asked == [("silent", 10.0), ("good", 10.0)] or asked == [("silent", 10.0), ("good", None)]
    asked.clear()
    assert eng.run_chat(chain, [], 10, 0.2, lambda t: None, hurry=True) == "fine"      # it rests: the next question is quick
    assert [m for m, _ in asked] == ["good"]
    asked.clear()
    monkeypatch.setattr(app, "chat_compat", lambda *x, **k: asked.append(k.get("wait")) or "ok")
    eng.run_chat([("groq", "only", None)], [], 10, 0.2, lambda t: None, hurry=True)
    assert asked == [None]                                                               # nothing else: the full time


def test_in_person_sentences_end_sooner_than_my_own(app):
    s = app.Segmenter("me", 16000, 6, lambda *a, **k: None)
    assert s.end_silence(5) == 1.1 and s.max_len == 20.0
    s.set_everyone(True)
    assert s.end_silence(2) == 0.6 and s.end_silence(5) == 0.45 and s.end_silence(9) == 0.35 and s.max_len == 12.0
    s.set_everyone(False)
    assert s.end_silence(5) == 1.1 and s.max_len == 20.0


def test_my_voice_is_waited_for_when_the_live_text_comes_first(app):
    import threading
    a = app.App()
    v = a.voices
    t = time.time()
    rec = {"t0": t, "t_end": t + 3, "who": "me", "spk": 0, "ev": threading.Event(), "emb": None}
    rec["ev"].set()
    threading.Timer(0.4, lambda: v.recent.append(rec)).start()
    assert v.who(t, t + 3) == ("me", 0)
    t0 = time.time()
    assert v.who(t + 100, t + 103)[0] == "them" and time.time() - t0 < 1.6               # no sound at all: not for long


@pytest.fixture
def stt(app, monkeypatch):
    """An engine whose speech services are fakes: replies[(service)] = a text or an error."""
    a = app.App()
    a.cfg.update(app.sanitize({"api_key": "gsk_" + "k" * 40, "stt_provider": "mine", "stt_model": "w", "use_backup": True,
                               "providers": [{"id": "mine", "name": "Mine", "base_url": "http://127.0.0.1:9/v1", "api_key": "x"}]}))
    eng = a.tool_engine()
    replies, asked, toasts = {}, [], []

    class Api:
        def __init__(self, pid):
            self.pid = pid

        def transcribe(self, *x, **k):
            asked.append(self.pid)
            r = replies[self.pid]
            if isinstance(r, Exception):
                raise r
            return {"text": r, "language": "en", "segments": []}
    monkeypatch.setattr(a, "get_api", lambda pid="groq": Api(pid or "groq"))
    monkeypatch.setattr(eng.hub, "toast", lambda level, text, **k: toasts.append(text))
    monkeypatch.setattr(eng, "accept_text", lambda source, text, *x, **k: got.append(text))
    got = []

    def job():
        import numpy as np
        now = time.time()
        return {"segs": [1], "source": "them", "audio": np.zeros(16000, np.float32), "t0": now - 1, "t_end": now, "dur": 1.0,
                "tries": 0, "t_queued": now}

    def run(j, n=8):
        """Lets the job go through the services, without waiting for the pauses in between."""
        eng.pending = []
        cur = j
        for _ in range(n):
            t = eng._pick_model(cur["source"], cur["dur"], time.time(), cur.get("avoid"))
            if t is None:
                return cur
            eng._process(cur, t)
            if not eng.pending:
                return None
            cur = eng.pending.pop()
        return cur
    yield a, eng, replies, asked, toasts, got, job, run


def test_a_refused_key_never_loses_the_sentence(app, stt):
    a, eng, replies, asked, toasts, got, job, run = stt
    a.cfg.update(stt_provider="groq", stt_model="")
    replies["groq"] = app.AuthError("key rejected")
    left = run(job())
    assert left is not None and eng.dropped[0] == 0                      # it waits (before: gone at once)
    assert any("kept" in t for t in toasts)
    replies["groq"] = "hello there"
    a.engine = eng                                                       # a new key is saved: the services are tried again
    a._revive_services()
    assert eng.fatal is None
    assert run(left) is None and got == ["hello there"]


def test_a_service_that_refuses_a_sentence_hands_it_to_the_backup(app, stt):
    a, eng, replies, asked, toasts, got, job, run = stt
    replies.update(mine=app.BadRequest("language not supported"), groq="from the backup")
    assert run(job()) is None and got == ["from the backup"] and asked == ["mine", "mine", "groq"]
    replies["groq"] = app.BadRequest("bad sound")
    asked.clear()
    assert run(job(), 12) is None and eng.dropped[0] == 1                # everybody refused it: dropped, not asked for ever
    assert len(asked) <= 8


def test_a_break_of_ten_minutes_keeps_the_sentences(app, stt):
    a, eng, replies, asked, toasts, got, job, run = stt
    replies.update(mine=app.Transient("no internet"), groq=app.Transient("no internet"))
    j = job()
    j["t_first_fail"] = time.time() - 600
    left = run(j, 3)
    assert left is not None and eng.dropped[0] == 0
    left["t_first_fail"] = time.time() - 1000
    assert run(left, 3) is None and eng.dropped[0] == 1


def test_a_failed_translation_is_tried_again(app, stt, monkeypatch):
    a, eng, *_ = stt
    e = eng.session.add("them", time.time(), time.time() + 1, "hello", "en", [])
    monkeypatch.setattr(eng, "TR_AGAIN", (0.1, 0.1))
    n = []

    def chat(*x, **k):
        n.append(1)
        if len(n) == 1:
            raise app.Transient("away")
        return "سلام"
    monkeypatch.setattr(eng, "run_chat", chat)
    monkeypatch.setattr(eng, "_submit", lambda fn, *x: fn(*x) or True)
    eng._submit_tr(e["id"])
    end = time.time() + 3
    while time.time() < end and eng.session.get(e["id"])["tr_state"] != "done":
        time.sleep(0.05)
    assert eng.session.get(e["id"])["translation"] == "سلام"


def test_search_reads_a_meeting_whose_topic_has_headings(app):
    s = app.Session(app.sanitize({"context": "Job\n## Requirements\n- Oracle"}))
    s.add("them", time.time(), time.time() + 1, "Tell me about RMAN", "en", [])
    s.save_if_dirty()
    rows = app.parse_meeting_md(open(s.path, encoding="utf-8").read())
    assert any(r[0] == "line" and "RMAN" in r[3] for r in rows)
    old = open(s.path, encoding="utf-8").read().replace("\\## ", "## ")     # a file of an earlier version
    assert any(r[0] == "line" and "RMAN" in r[3] for r in app.parse_meeting_md(old))


def test_settings_with_half_a_character_are_saved(app):
    c = app.sanitize({"context": "hi \ud83d"})
    app.save_config(c)
    assert app.load_config()["context"].startswith("hi")


def test_a_sentence_of_say_mode_is_not_kept_for_minutes(app, stt):
    a, eng, replies, asked, toasts, got, job, run = stt
    a.cfg.update(stt_provider="groq", stt_model="")
    replies["groq"] = app.AuthError("key rejected")
    j = dict(job(), say=True)
    eng._process(j, eng._pick_model("them", 1.0, time.time()))
    assert not eng.pending


def test_stop_does_not_wait_for_sentences_nobody_can_write(app, stt):
    a, eng, replies, asked, toasts, got, job, run = stt
    a.cfg.update(stt_provider="groq", stt_model="", use_backup=False)
    replies["groq"] = app.AuthError("key rejected")
    left = run(job())
    eng.pending = [left]
    t = time.time()
    eng.finish(timeout=25)
    assert time.time() - t < 6


def test_sound_goes_only_where_it_was_chosen(app, stt, monkeypatch):
    a, eng, *_ = stt
    a.cfg.update(stt_provider="local", stt_model="", use_backup=False)
    monkeypatch.setattr(app.LOCAL, "state", "ready")
    for who in ("me", "them"):
        assert eng.stt_targets(who) == [("local", "")]                      # a Groq key alone sends nothing
    monkeypatch.setattr(app.LOCAL, "state", "error")
    assert eng.stt_targets("me") == []
    a.cfg["use_backup"] = True
    monkeypatch.setattr(app.LOCAL, "state", "ready")
    assert eng.stt_targets("me")[0] == ("local", "") and eng.stt_targets("me")[1][0] == "groq"
    a.cfg.update(stt_provider="groq", use_backup=False)
    assert eng.stt_targets("them")[0][0] == "groq"                          # Groq itself chosen


def test_text_goes_to_groq_only_as_the_backup_that_is_on(app, stt):
    a, eng, *_ = stt
    a.cfg.update(ans_provider="llm", ans_model="", llm_model="", use_backup=False)
    assert eng.chat_targets("ans") == []
    assert not a.task_status()["ans"]["ok"]
    a.cfg["use_backup"] = True
    assert eng.chat_targets("ans")[0][0] == "groq"


def test_a_picture_never_goes_to_another_service(app, stt):
    a, *_ = stt
    a.cfg.update(screen_provider="gone", screen_model="x")
    with pytest.raises(app.APIError):
        a.vision_target(quick=True)


def test_removing_the_screen_service_does_not_choose_another(app, stt, monkeypatch):
    a, *_ = stt
    a.cfg.update(screen_provider="mine", screen_model="x")
    monkeypatch.setattr(a, "_save_and_publish", lambda *x, **k: {"ok": True})
    a.api_remove_provider("mine")
    a.cfg.update(app.sanitize(dict(a.cfg)))                                 # (also after a restart)
    with pytest.raises(app.APIError):
        a.vision_target(quick=True)


def test_start_refuses_another_mode_than_the_window_shows(app, stt, monkeypatch):
    a, *_ = stt
    monkeypatch.setattr(a, "preflight", lambda: "")
    a.cfg["work_mode"] = "meeting"
    r = a.api_start(mode="screen")
    assert not r["ok"] and "mode" in r["error"] and not a.running


def test_the_continue_copy_is_tried_again_after_a_full_disk(app, monkeypatch):
    s = app.Session(app.App().cfg)
    real = app.os.replace

    def full(*x):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(app.os, "replace", full)
    s._save_state([1])
    assert s.state_dirty
    monkeypatch.setattr(app.os, "replace", real)


def test_search_stops_when_the_list_is_full_and_shows_the_word(app, tmp_path):
    long = "x " * 600 + "budget is approved"
    for d in (1, 2, 3):
        (tmp_path / f"meeting_2026-01-0{d}_10-00-00.md").write_text(
            "# M\n\n" + "".join(f"**[10:00:{i:02d}] Them:** {long} {i}\n\n" for i in range(50)), encoding="utf-8")
    now = datetime.datetime(2026, 1, 5)
    hits, n = app.search_meetings(str(tmp_path), "budget", 0, limit=40, now=now)
    assert n == 1 and len(hits) == 40 and hits[0]["date"].startswith("2026-01-03")
    assert "budget" in hits[0]["text"]


def test_settings_in_use_are_told_apart_from_settings_not_taken(app, stt, monkeypatch):
    a, *_ = stt

    def full(*x, **k):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(app, "save_config", full)
    r = a.api_save_config(work_mode="screen")
    assert not r["ok"] and r["applied"] and r["config"]["work_mode"] == "screen" == a.cfg["work_mode"]


def test_say_mode_skips_a_local_model_without_my_language(app, stt, monkeypatch):
    a, eng, *_ = stt
    a.cfg.update(stt_provider="local", stt_model="", use_backup=True, my_language="fa")
    monkeypatch.setattr(app.LOCAL, "state", "ready")
    monkeypatch.setattr(app.LOCAL, "path", "/m/base.en")
    monkeypatch.setattr(app.LOCAL, "free_for_final", lambda: True)
    now = time.time()
    assert eng._pick_model("me", 1.0, now) == ("local", "")
    assert eng._pick_model("me", 1.0, now, say=True)[0] == "groq"


def test_a_sentence_is_kept_when_nothing_can_write_it_now(app, stt, monkeypatch):
    import numpy as np
    a, eng, replies, asked, toasts, *_ = stt
    a.cfg.update(stt_provider="local", stt_model="", use_backup=False)
    monkeypatch.setattr(app.LOCAL, "state", "error")
    eng.pending = []
    now = time.time()
    eng.on_audio("segment", "them", 7, audio=np.zeros(16000, np.float32), t0=now - 1, t_end=now, dur=1.0)
    assert len(eng.pending) == 1 and eng.dropped[0] == 0
    assert "Use Groq as a backup" in toasts[-1]                              # (a key is there: it is not asked for again)


def test_groq_is_not_contacted_when_nothing_uses_it(app, stt):
    a, *_ = stt
    a.cfg.update(stt_provider="local", tr_provider="llm", ans_provider="llm", llm_model="m", use_backup=False)
    assert a.used_services() == []
    a.cfg["use_backup"] = True
    assert a.used_services() == ["groq"]


def test_the_search_snippet_holds_the_word_in_text_with_vowel_marks(app, tmp_path):
    body = "\u0633\u064e\u0644\u064e\u0627\u0645\u064c " * 400 + "budget " + "z " * 600
    (tmp_path / "meeting_2026-01-01_10-00-00.md").write_text("# M\n\n**[10:00:00] Them:** " + body + "\n", encoding="utf-8")
    hits, _ = app.search_meetings(str(tmp_path), "budget", 0, now=datetime.datetime(2026, 1, 5))
    assert "budget" in hits[0]["text"]


def test_a_meeting_that_cannot_be_saved_gets_a_copy_elsewhere(app, monkeypatch, tmp_path):
    a = app.App()
    s = app.Session(a.cfg)
    s.add("them", time.time(), time.time(), "hello there", "en", [1])
    a.last_session = s
    assert a.api_save_copy()["none"]                                         # nothing is waiting
    real = app.os.replace

    def full(*x):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(app.os, "replace", full)
    s.dirty = True
    s.save_if_dirty()
    (tmp_path / "Documents").mkdir()
    monkeypatch.setattr(app.os.path, "expanduser", lambda p: str(tmp_path))
    monkeypatch.setattr(app.os, "replace", full)
    r = a.api_save_copy()
    monkeypatch.setattr(app.os, "replace", real)
    assert r["ok"] and "Documents" in r["path"] and "hello there" in open(r["path"], encoding="utf-8").read()


def test_one_part_can_be_tested_alone(app, stt):
    a, eng, *_ = stt
    rows = a.api_test_services(task="stt")["results"]
    assert [r["task"] for r in rows] == ["stt"]


def test_every_link_into_setup_leads_somewhere():
    """6.45: five tabs; the old tab names still open their box."""
    import re
    page = open("web/index.html", encoding="utf-8").read()
    panes, subs = set(re.findall(r'data-pane="(\w+)"', page)), set(re.findall(r'data-sub="(\w+)"', page))
    assert panes == set(re.findall(r'data-tab="(\w+)"', page)) == {"meeting", "answers", "audio", "connection", "more"}
    assert subs == {"features", "display", "overlay", "keys", "log"}
    assert set(re.findall(r'(?:openDrawer|selectTab)\("(\w+)"\)', page)) <= panes | subs
    for text in (page, open("app.py", encoding="utf-8").read()):
        assert not re.search(r"Setup › (Features|Display|Keys|Log|Audio|Answers)\b", text)


def test_an_earlier_copy_survives_a_later_one_that_fails_and_every_waiting_meeting_is_copied(app, monkeypatch, tmp_path):
    a = app.App()
    monkeypatch.setattr(app.os.path, "expanduser", lambda p: str(tmp_path))
    (tmp_path / "Documents").mkdir()
    old, new = app.Session(a.cfg), app.Session(a.cfg)
    old.path, new.path = str(tmp_path / "old.md"), str(tmp_path / "new.md")
    for s, t in ((old, "OLD TEXT"), (new, "NEW TEXT")):
        s.save_bad, s.unsaved_text = True, t
    a.session, a.older = new, {old: 0}
    assert a.api_save_copy()["ok"]
    docs = tmp_path / "Documents"
    assert (docs / "old_copy.md").read_text() == "OLD TEXT" and (docs / "new_copy.md").read_text() == "NEW TEXT"
    monkeypatch.setattr(app.os, "fsync", lambda fd: (_ for _ in ()).throw(OSError(28, "No space left on device")))
    old.unsaved_text = "OLD TEXT and more"
    assert not a.api_save_copy()["ok"]
    assert (docs / "old_copy.md").read_text() == "OLD TEXT" and not list(tmp_path.rglob("*.tmp"))


def test_the_teaching_tip_never_covers_the_answer_in_the_overlay():
    """The mouse goes through the overlay: a tip about selecting words is useless there and pushed the answer down."""
    page = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web", "index.html"), encoding="utf-8").read()
    before = page[:page.index('"Tip: select words')]
    assert "!OVERLAY" in before[before.rindex("!S.tipShown"):][:40]
