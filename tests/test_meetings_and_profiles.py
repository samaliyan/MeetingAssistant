"""6.46: the list of past meetings (open, delete), a profile per job, everything on this computer, decisions and tasks,
and the notice about a newer version."""
import datetime
import json
import os
import re
import threading
import time

import httpx
import pytest


@pytest.fixture(autouse=True)
def free_net(app):
    app.LOCAL_ONLY[0] = False
    yield
    app.LOCAL_ONLY[0] = False


def ts(*a):
    return datetime.datetime(*a).timestamp()


def meeting(app, cfg=None, start=(2026, 3, 2, 23, 50, 0), **kw):
    """A meeting with everything a file can hold; it goes past midnight and was continued once."""
    cfg = cfg or app.sanitize({"context": "Network engineer\n# a heading\n---\nCisco", "answer_style": "short\nand clear"})
    s = app.Session(cfg)
    s.started = datetime.datetime(*start)
    s.path = os.path.join(app.MEETINGS_DIR, s.started.strftime("meeting_%Y-%m-%d_%H-%M-%S.md"))
    b = s.started.timestamp()
    a = s.add("them", b + 5, b + 9, "What is OSPF?", "en", [], translation="OSPF چیست؟\nخط دوم", tr_state="done",
              answer="A link state protocol.\n\nIt uses areas.", answer_fa="یک پروتکل مسیریابی.", ans_state="done")
    s.add("me", b + 12, b + 15, "It is a routing protocol.", "en", [], explain="یعنی مسیریابی", explain_q="routing", ex_state="done")
    s.add("screen", b + 30, b + 31, "Pick one:\nA) one\nB) two", "en", [], answer="B", ans_state="done")
    s.add("them", b + 900, b + 903, "Send me the report by Friday.", "en", [], who="Sara", marked=True)
    s.resumes = [b + 1000]
    s.add("me", b + 1010, b + 1012, "Yes, I will send it by Friday.", "en", [])
    s.set_notes(mine="my note\n\n## not a section\n- x", full="full note")
    s.set_summary("## خلاصه\nمتن")
    s.set_feedback("good")
    s.screens = [{"t": b + 40, "text": "screen text\nline 2"}]
    s.set_tasks([{"kind": "task", "what": "گزارش را بفرست", "owner": "Me", "due": "Friday", "t": b + 1010, "who": "Me",
                  "quote": "Yes, I will send it by Friday.", "done": True}, {"kind": "decision", "what": "Use OSPF", "t": b + 5}])
    return s


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


# ---- a saved file can be opened again -------------------------------------------------------------------------
def test_a_meeting_file_is_read_back_word_for_word(app):
    s = meeting(app)
    s.save_if_dirty()
    before = read(s.path)
    cfg = app.sanitize({"context": "another job", "me_label": "Me"})
    o = app.Session.load_md(cfg, s.path)
    assert not o.readonly and o.render() == before
    a, b = s.ordered(), o.ordered()
    assert [(e["source"], e["text"], e["translation"], e["answer"], e["answer_fa"], e["marked"], round(e["t0"])) for e in a] == \
           [(e["source"], e["text"], e["translation"], e["answer"], e["answer_fa"], e["marked"], round(e["t0"])) for e in b]
    assert (o.summary, o.feedback, o.my_notes, o.notes_full) == (s.summary, s.feedback, s.my_notes, s.notes_full)
    assert [(t["what"], t["owner"], t["due"], t["done"], t["quote"]) for t in o.tasks] == \
           [(t["what"], t["owner"], t["due"], t["done"], t["quote"]) for t in s.tasks]
    assert o.val("context").startswith("Network engineer\n# a heading")
    o.set_summary("new")                                       # saved again: the topic of that meeting stays
    o.save_if_dirty()
    after = read(s.path)
    assert "another job" not in after and after.replace("## Summary / خلاصه\n\nnew", "") == \
        before.replace("## Summary / خلاصه\n\n## خلاصه\nمتن", "")
    assert read(s.path + ".bak") == before


def test_other_names_and_recordings_are_read_back(app):
    cfg = app.sanitize({"me_label": "Ali"})
    s = app.Session(cfg)
    b = s.started.timestamp()
    s.add("me", b + 1, b + 2, "Hello", "en", [])
    s.add("them", b + 3, b + 4, "Hi", "en", [], speaker=1)
    s.save_if_dirty()
    o = app.Session.load_md(app.sanitize({"me_label": "Ali"}), s.path)
    assert [e["source"] for e in o.ordered()] == ["me", "them"] and not o.readonly
    r = app.Session(cfg, recording="/x/talk one.mp3")
    m = datetime.datetime.combine(r.started.date(), datetime.time()).timestamp()
    r.add("them", m + 3, m + 5, "First", "en", [])
    r.add("them", m + 4000, m + 4003, "Later", "en", [])
    r.save_if_dirty()
    o = app.Session.load_md(cfg, r.path)
    assert not o.readonly and o.recording == "/x/talk one.mp3" and [e["t0"] for e in o.ordered()] == [m + 3, m + 4000]


def test_a_file_changed_by_hand_is_only_shown(app):
    s = meeting(app)
    s.save_if_dirty()
    text = read(s.path).replace("**[23:50:12] Me:**", "my own remark\n\n**[23:50:12] Me:**")
    with open(s.path, "w", encoding="utf-8") as f:
        f.write(text)
    o = app.Session.load_md(s.cfg, s.path)
    assert o.readonly and len(o.entries) == 5
    o.set_summary("x")
    o.save_if_dirty()
    assert read(s.path) == text and not os.path.exists(s.path + ".bak")


# ---- list, open, delete ------------------------------------------------------------------------------------------
def files_of(app):
    return sorted(os.listdir(app.MEETINGS_DIR))


def test_list_open_and_delete_a_meeting(app):
    a = app.App()
    s1 = meeting(app)
    s1.save_if_dirty()
    s2 = meeting(app, app.sanitize({"context": "Second"}), start=(2026, 3, 5, 9, 0, 0))
    s2.save_if_dirty()
    stem = s1.path[:-3]
    twin = stem + "-2.md"                                      # another meeting of the same second
    with open(twin, "w", encoding="utf-8") as f:
        f.write(read(s1.path))
    mine = [".md.bak", ".docx", ".txt", ".audio.json", ".me.ogg", ".them.ogg", ".them.2.flac"]
    for x in mine:
        open(stem + x, "w").close()
    others = [stem + ".notes.pdf", os.path.join(app.MEETINGS_DIR, "my list.txt"), stem + "x.docx"]
    for x in others:
        open(x, "w").close()
    r = a.api_meetings()["items"]
    assert [x["file"] for x in r] == [os.path.basename(p) for p in (s2.path, twin, s1.path)]
    top = r[2]
    assert top["topic"] == "Network engineer" and top["lines"] == 5 and top["sound"] and top["summary"] and top["tasks"]
    assert top["minutes"] == 17
    assert a.api_open_meeting(os.path.basename(s1.path))["ok"] and len(a.last_session.entries) == 5
    assert a.hello()["tasks"][0]["what"] == "گزارش را بفرست"
    shown = a.last_session
    out = a.api_delete_meeting(os.path.basename(s1.path))
    assert out["ok"] and out["files"] == len(mine) + 1, out
    left = files_of(app)
    assert not any(n.startswith(os.path.basename(stem) + ".") and n != os.path.basename(others[0]) for n in left)
    assert os.path.exists(twin) and all(os.path.exists(x) for x in others)
    assert a.last_session is None and a.review is None
    shown.set_summary("late")                                  # a summary that finishes later does not bring it back
    shown.save_if_dirty()
    assert not os.path.exists(s1.path)


def test_deleting_the_last_meeting_also_removes_the_continue_copy(app):
    s = meeting(app, start=tuple(datetime.datetime.now().timetuple())[:6])
    s.save_if_dirty()
    assert os.path.exists(app.LAST_MEETING)
    a = app.App()
    assert a.resume_info()
    assert a.api_meetings()["items"][0]["last"]
    assert a.api_delete_meeting(os.path.basename(s.path))["ok"]
    assert not os.path.exists(app.LAST_MEETING) and a.resume_info() is None and files_of(app) == []


def test_opening_an_earlier_meeting_leaves_continue_with_the_last_one(app):
    old = meeting(app)
    old.keep_state = False
    old.save_if_dirty()
    last = meeting(app, start=(2026, 5, 1, 10, 0, 0))
    last.save_if_dirty()
    a = app.App()
    assert a.api_open_meeting(os.path.basename(old.path))["ok"]
    a.last_session.set_summary("again")
    a.last_session.save_if_dirty()
    assert json.loads(read(app.LAST_MEETING))["path"] == last.path and a.resumable.path == last.path


@pytest.mark.parametrize("bad", ["../config.json", "..\\config.json", "/etc/passwd", "x.md", "", None,
                                 "sub/meeting_2026-03-02_23-50-00.md", "meeting_2026-03-02_23-50-00.docx"])
def test_only_meeting_files_can_be_named(app, bad):
    a = app.App()
    assert not a.api_delete_meeting(bad)["ok"] and not a.api_open_meeting(bad)["ok"]


def test_the_running_meeting_cannot_be_deleted_or_replaced(app):
    a = app.App()
    s = meeting(app)
    s.save_if_dirty()
    a.session, a.running = s, True
    n = os.path.basename(s.path)
    assert a.api_meetings()["items"][0]["busy"]
    assert not a.api_delete_meeting(n)["ok"] and not a.api_open_meeting(n)["ok"] and os.path.exists(s.path)


def test_a_file_in_use_is_reported_and_the_meeting_stays_in_the_list(app, monkeypatch):
    a = app.App()
    s = meeting(app)
    s.save_if_dirty()
    snd = s.path[:-3] + ".them.ogg"
    open(snd, "w").close()
    real = os.remove

    def remove(p):
        if p == snd:
            raise PermissionError("in use")
        real(p)
    monkeypatch.setattr(app.os, "remove", remove)
    pause, me = app.time.sleep, threading.get_ident()            # (only here: the background threads keep their pauses)
    monkeypatch.setattr(app.time, "sleep", lambda x: None if threading.get_ident() == me else pause(x))
    r = a.api_delete_meeting(os.path.basename(s.path))
    assert not r["ok"] and os.path.basename(snd) in r["error"] and os.path.exists(s.path)
    monkeypatch.setattr(app.os, "remove", real)
    assert a.api_delete_meeting(os.path.basename(s.path))["ok"] and files_of(app) == []


# ---- profiles -------------------------------------------------------------------------------------------------------
def test_a_profile_for_each_job(app):
    a = app.App()
    a.api_save_config(context="Cisco job", about_me="CV", glossary="OSPF", answer_style="short")
    assert a.api_profile("new", "Oracle")["ok"]
    assert (a.cfg["context"], a.cfg["glossary"], a.cfg["about_me"], a.cfg["profile"]) == ("", "", "CV", "Oracle")
    a.api_save_config(context="Oracle job", about_me="CV for Oracle", languages=["de"])
    assert not a.api_profile("new", "oracle")["ok"]
    r = a.api_profile("use", "General")
    assert r["ok"] and (a.cfg["context"], a.cfg["about_me"], a.cfg["glossary"], a.cfg["languages"]) == ("Cisco job", "CV", "OSPF", ["en"])
    assert r["config"]["profiles"] == [{"name": "General", "topic": "Cisco job"}, {"name": "Oracle", "topic": "Oracle job"}]
    b = app.App()                                               # after a restart
    assert b.cfg["profile"] == "General" and b.api_profile("use", "Oracle")["ok"]
    assert (b.cfg["context"], b.cfg["about_me"], b.cfg["languages"]) == ("Oracle job", "CV for Oracle", ["de"])
    assert b.api_profile("rename", "Oracle", "DBA")["ok"] and b.cfg["profile"] == "DBA"
    assert b.api_profile("delete", "DBA")["ok"] and b.cfg["context"] == "Cisco job" and b.cfg["profile"] == "General"
    assert not b.api_profile("delete", "General")["ok"]
    b.running = True
    assert not b.api_profile("new", "X")["ok"]


def test_a_finished_meeting_keeps_its_topic_when_the_profile_changes(app):
    a = app.App()
    a.api_save_config(context="Cisco job")
    s = app.Session(a.cfg)
    s.add("them", time.time(), time.time(), "Hello", "en", [])
    s.save_if_dirty()
    a.last_session = s
    a.api_profile("new", "Oracle")
    a.api_save_config(context="Oracle job")
    s.set_summary("late")
    s.save_if_dirty()
    assert "Cisco job" in read(s.path) and "Oracle job" not in read(s.path)
    assert app.Session.load_last(a.cfg).val("context") == "Cisco job"


def test_profiles_cannot_be_written_by_saving_settings(app):
    a = app.App()
    a.api_save_config(profiles=[{"name": "x", "values": {"api_key": "k"}}], profile="x", local_only=True, local_only_prev={"api_key": "x"})
    assert a.cfg["profiles"] == [] and a.cfg["profile"] == "" and not a.cfg["local_only"]
    assert app.clean_profiles([{"name": " A  b ", "values": {"api_key": "k", "context": "c", "languages": "en"}}, {"name": "a B", "values": {}}, 5]) \
        == [{"name": "A b", "values": {"context": "c"}}]


# ---- everything on this computer -------------------------------------------------------------------------------------
def local_ready(app, a, tmp_path, monkeypatch):
    g = tmp_path / "m.gguf"
    g.write_bytes(b"x")
    a.cfg.update(local_model=str(tmp_path), llm_model=str(g))
    monkeypatch.setattr(app, "model_folder", lambda p: (p, "") if p else ("", "none"))
    monkeypatch.setattr(a, "sync_local", lambda: None)


def test_everything_on_this_computer(app, tmp_path, monkeypatch):
    a = app.App()
    a.api_save_config(api_key="gsk_" + "k" * 40, tr_model="some-model")
    r = a.api_local_only(True)
    assert not r["ok"] and r["missing"] == ["stt", "llm"] and not a.cfg["local_only"] and not app.LOCAL_ONLY[0]
    local_ready(app, a, tmp_path, monkeypatch)
    assert a.api_local_only(True)["ok"] and app.LOCAL_ONLY[0]
    assert [a.cfg[t + "_provider"] for t in ("stt", "tr", "ans")] == ["local", "llm", "llm"] and not a.cfg["use_backup"]
    with pytest.raises(app.APIError, match="Everything on this computer"):
        a.get_api("groq")
    a.api_save_config(use_backup=True)                          # nothing the settings say opens a way out
    eng = a.tool_engine()
    assert eng.chat_targets("ans") == [("llm", "local", None)] and all(t[0] == "local" for t in eng.stt_targets("them"))
    assert a.used_services() == []
    a.api_save_config(ans_provider="groq")
    assert eng.chat_targets("ans") == [] and not a.task_status()["ans"]["ok"] and not a.task_status()["ans"]["fallback"]
    assert not a.api_model_news()["ok"] and not a.api_check_update()["ok"]
    b = app.App()                                               # still so after a restart
    assert b.cfg["local_only"] and app.LOCAL_ONLY[0]
    assert a.api_local_only(False)["ok"] and not app.LOCAL_ONLY[0]
    assert (a.cfg["stt_provider"], a.cfg["tr_provider"], a.cfg["tr_model"], a.cfg["ans_provider"], a.cfg["use_backup"]) == \
        ("groq", "groq", "some-model", "groq", True)


def test_a_service_on_this_same_computer_may_stay(app, tmp_path, monkeypatch):
    a = app.App()
    a.cfg.update(app.sanitize({**a.cfg, "providers": [{"id": "ollama", "name": "Ollama", "base_url": "http://localhost:11434/v1", "api_key": "x"}],
                               "ans_provider": "ollama", "ans_model": "q", "tr_provider": "ollama", "tr_model": "q"}))
    monkeypatch.setattr(app, "model_folder", lambda p: (p, "") if p else ("", "none"))
    monkeypatch.setattr(a, "sync_local", lambda: None)
    a.cfg["local_model"] = str(tmp_path)
    assert a.api_local_only(True)["ok"], a.local_missing()
    assert a.cfg["ans_provider"] == "ollama" and a.get_api("ollama") and a.task_status()["ans"]["ok"]


def test_no_connection_leaves_this_computer(app):
    seen = []

    def answer(req):
        seen.append(req.url.host)
        return httpx.Response(302, headers={"location": "https://evil.example/x"}) if req.url.path == "/go" else httpx.Response(200, json={})
    app.LOCAL_ONLY[0] = True
    c = app.http_client(transport=httpx.MockTransport(answer), follow_redirects=True)
    assert c.get("http://127.0.0.1:9/ok").status_code == 200
    for url in ("https://api.groq.com/x", "http://127.0.0.1:9/go", "http://192.168.1.5/x", "http://127.0.0.1.evil.example/"):
        with pytest.raises(httpx.ConnectError):
            c.get(url)
    assert set(seen) == {"127.0.0.1"}
    with pytest.raises(app.APIError, match="Everything on this computer"):
        app.open_tunnel("api.deepgram.com", 443, "http://127.0.0.1:1")
    assert app.detect_proxy("") == ("", "")
    api = app.GroqAPI("k", "", "https://api.groq.com/openai/v1")
    with pytest.raises(app.APIError, match="Everything on this computer") as e:
        api.request("GET", "/models")
    assert not isinstance(e.value, app.Transient)
    app.LOCAL_ONLY[0] = False
    assert c.get("https://api.groq.com/x").status_code == 200


def test_every_web_client_passes_the_guard(app):
    src = read(app.__file__)
    assert len(re.findall(r"httpx\.Client\(", src)) == 1
    others = [ln.strip() for ln in src.split("\n") if re.search(r"httpx\.(get|post|stream|request)\(|urlopen\(|requests\.|build_opener\(", ln)]
    assert all("127.0.0.1" in ln or "ProxyHandler({})" in ln for ln in others), others


# ---- decisions and tasks ---------------------------------------------------------------------------------------------
def test_tasks_show_the_real_sentence_and_nothing_invented(app):
    rows = [{"t0": 1.0, "text": "We go with Oracle.", "source": "them"}, {"t0": 2.0, "text": "I send it on Friday.", "source": "me"}]
    got = app.tasks_from_model([{"kind": "decision", "what": "Oracle", "owner": "none", "due": None, "line": "[1]"},
                                {"kind": "task", "what": "send it", "owner": "Me", "due": "Friday", "line": 2, "quote": "made up"},
                                {"kind": "task", "what": "no line", "line": 9}, {"kind": "task", "what": "", "line": 1},
                                {"kind": "task", "what": "x", "line": True}, "junk", {"what": ["a"], "line": 1}], rows, lambda r: r["source"])
    assert [(x["kind"], x["what"], x["owner"], x["due"], x["quote"], x["who"]) for x in got] == \
        [("decision", "Oracle", "", "", "We go with Oracle.", "them"), ("task", "send it", "Me", "Friday", "I send it on Friday.", "me")]


def test_find_tasks_writes_them_in_the_file_and_the_exports(app, monkeypatch):
    a = app.App()
    s = app.Session(a.cfg)
    b = time.time()
    s.add("them", b, b + 1, "Please send the report.", "en", [])
    s.add("me", b + 2, b + 3, "I will send it by Friday.", "en", [])
    a.last_session = s
    eng = app.Engine(a, s, workers=False)
    a._set_review(eng)
    replies = ["no json here", '```json\n{"items": [{"kind":"task","what":"Send the report","owner":"Me","due":"by Friday","line":2}]}\n```']
    monkeypatch.setattr(eng, "chat_patient", lambda *x, **k: replies.pop(0))
    eng._find_tasks(s.ordered())
    assert [x["what"] for x in s.tasks] == ["Send the report"]
    md = read(s.path)
    assert "- [ ] Task: Send the report\n  - Who: Me\n  - By: by Friday\n  - Said at " in md and "I will send it by Friday." in md
    r = a.api_tasks("done", 1, True)
    assert r["items"][0]["done"] and "- [x] Task" in read(s.path)
    replies[:] = ['{"items": [{"kind":"task","what":"Send report again","owner":"Me","line":2}]}']
    eng._find_tasks(s.ordered())
    assert s.tasks[0]["done"]                                   # what was ticked stays ticked
    assert b"Decisions and tasks" in app.export_bytes(s, "txt") and app.export_bytes(s, "docx")
    replies[:] = ["no", "no"]
    eng._find_tasks(s.ordered())
    assert len(s.tasks) == 1                                    # a reply that cannot be read keeps the list
    assert a.api_tasks("remove", 1)["items"] == [] and "Decisions and tasks" not in read(s.path)


# ---- a newer version -------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("tag,now,want", [("v6.47", "6.46", "6.47"), ("v6.46", "6.46", ""), ("v6.9", "6.46", ""), ("v6.46.1", "6.46", "6.46.1"),
                                          ("v7.0", "6.46", "7.0"), ("nightly", "6.46", ""), ("v6.47<b>", "6.46", ""), (None, "6.46", "")])
def test_newer_version(app, tag, now, want):
    assert app.newer_version({"tag_name": tag}, now) == want
    assert app.newer_version({"tag_name": tag, "prerelease": True}, now) == ""


def test_update_check_says_what_is_new_and_stays_quiet_offline(app, monkeypatch):
    a = app.App()
    r = a.api_check_update(get=lambda p: {"tag_name": "v99.1", "body": "new things", "html_url": "https://evil.example"})
    assert r["update"] == {"version": "99.1", "notes": "new things", "url": "https://github.com/samaliyan/MeetingAssistant/releases/tag/v99.1"}
    assert a.hello()["update"]["version"] == "99.1"

    def down(p):
        raise app.APIError("no answer")
    assert not a.api_check_update(get=down)["ok"]
    sent = []
    real = httpx.Client
    monkeypatch.setattr(app.httpx, "Client", lambda **k: real(transport=httpx.MockTransport(
        lambda q: sent.append(q) or httpx.Response(200, json={"tag_name": "v1.0"})), **{x: y for x, y in k.items() if x != "proxy"}))
    assert a.api_check_update()["update"] is None
    assert str(sent[0].url) == "https://api.github.com/repos/samaliyan/MeetingAssistant/releases/latest" and not sent[0].content
    assert sent[0].headers["user-agent"] == "MeetingAssistant" and "authorization" not in sent[0].headers and "cookie" not in sent[0].headers


# ---- found by the independent review of 6.46 ------------------------------------------------------------------------
def test_a_late_result_never_brings_a_deleted_meeting_back(app):
    a = app.App()
    late = meeting(app, a.cfg)
    late.save_if_dirty()
    name = os.path.basename(late.path)                         # only a slow summary still holds it
    assert a.last_session is not late
    assert a.api_delete_meeting(name)["ok"]
    late.set_summary("late")
    late.save_if_dirty()
    assert not [n for n in os.listdir(app.MEETINGS_DIR) if n.startswith(name[:-3])]


def test_a_remark_written_with_another_program_is_not_lost(app):
    a = app.App()
    s = meeting(app, a.cfg)
    s.save_if_dirty()
    name = os.path.basename(s.path)
    assert a.api_open_meeting(name)["ok"]
    o = a._shown_session()
    o.set_summary("one")
    o.save_if_dirty()
    with open(s.path, "a", encoding="utf-8") as f:
        f.write("\nMY REMARK\n")
    o.set_summary("two")                                       # still on screen: its version is written, the other one kept beside it
    o.save_if_dirty()
    assert "MY REMARK" in read(s.path + ".edited")
    with open(s.path, "a", encoding="utf-8") as f:
        f.write("\nSECOND REMARK\n")
    r = a.api_open_meeting(name)                               # opened again: read again
    a._shown_session().set_notes(mine="new note")
    a._shown_session().save_if_dirty()
    assert r["ok"] and "SECOND REMARK" in read(s.path)
    assert a.api_delete_meeting(name)["ok"] and not os.path.exists(s.path + ".edited")


def test_local_only_waits_for_every_download(app, tmp_path, monkeypatch):
    a = app.App()
    local_ready(app, a, tmp_path, monkeypatch)
    for name in ("gpu-download", "voice-learn", "link-fetch", "model-download"):
        go = threading.Event()
        t = threading.Thread(target=go.wait, args=(10,), daemon=True, name=name)
        t.start()
        r = a.api_local_only(True)
        go.set()
        t.join()
        assert not r["ok"] and "download" in r["error"], name
    a.cfg["local_only"] = True
    assert a.api_test_proxy("http://proxy.example:8080")["steps"][0]["text"] == app.LOCAL_ONLY_MSG


def test_after_meeting_texts_use_the_topic_of_that_meeting(app, monkeypatch):
    a = app.App()
    a.cfg["context"], a.cfg["glossary"] = "CISCO JOB", "OSPF"
    s = meeting(app, a.cfg)
    s.freeze()
    a.last_session = s
    a.cfg["context"], a.cfg["glossary"] = "ORACLE JOB", "RMAN"
    eng = app.Engine(a, s, workers=False)
    asked = []
    monkeypatch.setattr(eng, "chat_patient", lambda chain, msg, *x, **k: asked.append(json.dumps(msg)) or "text")
    monkeypatch.setattr(eng, "run_chat", lambda chain, msg, *x, **k: asked.append(json.dumps(msg)) or "text")
    eng._summary(s.ordered())
    eng._feedback(s.ordered())
    assert asked and all("ORACLE" not in x and "RMAN" not in x for x in asked) and any("CISCO JOB" in x for x in asked)


def test_two_tasks_of_one_sentence_and_stable_numbers(app, monkeypatch):
    a = app.App()
    s = app.Session(a.cfg)
    b = time.time()
    s.add("them", b, b + 1, "What will you do?", "en", [])
    s.add("me", b + 2, b + 3, "I'll send the report and book the room.", "en", [])
    a.last_session = s
    eng = app.Engine(a, s, workers=False)
    a._set_review(eng)
    both = json.dumps({"items": [{"kind": "task", "what": "Send the report", "owner": "Me", "line": 2},
                                 {"kind": "task", "what": "Book the room", "owner": "Me", "line": 2}]})
    monkeypatch.setattr(eng, "chat_patient", lambda *x, **k: both)
    eng._find_tasks(s.ordered())
    one, two = s.tasks
    assert (one["what"], two["what"]) == ("Send the report", "Book the room")
    a.api_tasks("done", one["id"], True)
    eng._find_tasks(s.ordered())
    assert [x["done"] for x in s.tasks] == [True, False]
    one, two = (dict(x) for x in s.tasks)
    a.api_tasks("remove", one["id"])
    a.api_tasks("remove", one["id"])                           # a double click
    assert [x["what"] for x in s.tasks] == ["Book the room"]
    assert a.api_tasks("restore", item=one)["ok"] and {x["what"] for x in s.tasks} == {"Send the report", "Book the room"}
    r = a.api_tasks("remove", two["id"], session_file="another.md")
    assert not r["ok"] and len(s.tasks) == 2


def test_text_typed_in_a_window_that_shows_another_job(app):
    a = app.App()
    a.api_save_config(context="Cisco topic")
    a.api_profile("new", "Oracle")
    a.api_save_config(context="Oracle topic")
    a.api_profile("use", "General")
    assert a.api_save_config(context="Oracle topic x", me_label="Ali", for_profile="Oracle")["ok"]
    assert a.cfg["context"] == "Cisco topic" and a.cfg["me_label"] == "Ali"
    a.api_profile("use", "Oracle")
    assert a.cfg["context"] == "Oracle topic x"
    a.api_profile("rename", "Oracle", "DBA")
    a.api_save_config(context="after the rename", for_profile="Oracle")
    assert a.cfg["profile"] == "DBA" and a.cfg["context"] == "after the rename"


def test_continued_another_day_and_recordings_keep_their_place(app, tmp_path):
    cfg = app.sanitize({})
    s = app.Session(cfg)
    s.started = datetime.datetime(2026, 5, 7, 10, 0, 0)
    s.path = os.path.join(app.MEETINGS_DIR, "meeting_2026-05-07_10-00-00.md")
    s.add("them", ts(2026, 5, 7, 10, 1), ts(2026, 5, 7, 10, 1, 5), "First day", "en", [])
    s.resumes = [ts(2026, 5, 8, 14, 0)]
    s.add("them", ts(2026, 5, 8, 14, 1), ts(2026, 5, 8, 14, 1, 5), "Second day", "en", [])
    s.save_if_dirty()
    o = app.Session.load_md(cfg, s.path)
    assert not o.readonly and [e["t0"] for e in o.ordered()] == [ts(2026, 5, 7, 10, 1), ts(2026, 5, 8, 14, 1)]
    rec = tmp_path / "talk.mp3"
    rec.write_bytes(b"x")
    r = app.Session(cfg, recording=str(rec))
    r.add("them", r.started.timestamp(), r.started.timestamp() + 1, "Hello there", "en", [])
    r.save_if_dirty()
    o = app.Session.load_md(cfg, r.path)
    assert o.recording == str(rec) and app.session_has_audio(o)
    a = app.App()
    assert a.api_delete_meeting(os.path.basename(r.path))["ok"]
    assert rec.exists() and not os.path.exists(r.path[:-3] + ".audio.json")      # the recording itself is never deleted


def test_my_lines_stay_mine_after_a_new_name(app):
    a = app.App()
    a.api_save_config(me_label="Ali")
    s = app.Session(a.cfg)
    b = s.started.timestamp()
    s.add("me", b + 1, b + 2, "Hello", "en", [])
    s.add("them", b + 3, b + 4, "Hi", "en", [])
    s.save_if_dirty()
    a.api_save_config(me_label="Ali R.")
    assert [e["source"] for e in app.Session.load_md(a.cfg, s.path).ordered()] == ["me", "them"]


def test_marked_words_are_not_in_the_log_and_titles_are_found(app):
    lines = []
    a = app.App()
    real, app.log = app.log, lambda *x, **k: lines.append(" ".join(map(str, x)))
    try:
        a.hub.toast("ok", "★ Marked: secret words", "A line was marked")
    finally:
        app.log = real
    assert lines == ["A line was marked"]
    s = app.Session(app.sanitize({"context": "Oracle bei Siemens"}))
    s.add("them", s.started.timestamp(), s.started.timestamp() + 1, "Hello", "en", [])
    s.save_if_dirty()
    hits, _ = app.search_meetings(app.MEETINGS_DIR, "Siemens")[:2]
    assert hits and hits[0]["who"] == "Title"


def test_cloud_models_of_a_local_service_are_not_local(app):
    assert app.CLOUD_MODEL_RE.search("gpt-oss:120b-cloud") and app.CLOUD_MODEL_RE.search("qwen3:cloud")
    assert not app.CLOUD_MODEL_RE.search("llama3:8b")


# ---- found by the second review (of the fixes) ------------------------------------------------------------------------
def test_a_new_job_with_an_old_name_gets_its_own_texts(app):
    a = app.App()
    a.api_save_config(context="first", for_profile="")
    a.api_profile("new", "Siemens")
    a.api_save_config(context="typed before the first job was made", for_profile="")
    assert a.cfg["context"] == "" and a.cfg["profiles"][0]["values"]["context"] == "typed before the first job was made"
    a.api_save_config(context="old", for_profile="Siemens")
    a.api_profile("rename", "Siemens", "Siemens 2025")
    a.api_profile("new", "Siemens")
    a.api_save_config(context="new", for_profile="Siemens")
    assert a.cfg["profile"] == "Siemens" and a.cfg["context"] == "new"
    a.api_profile("use", "Siemens 2025")
    assert a.cfg["context"] == "old"


def test_every_hand_edited_version_is_kept_and_nothing_stops_the_save(app, monkeypatch):
    s = meeting(app)
    s.save_if_dirty()
    told = []
    monkeypatch.setattr(app, "save_alert", lambda level, text: told.append(text))
    for i, name in enumerate((".edited", ".edited-2")):
        with open(s.path, "a", encoding="utf-8") as f:
            f.write(f"\nREMARK {i}\n")
        s.set_summary(f"v{i}")
        s.save_if_dirty()
        assert f"REMARK {i}" in read(s.path + name) and name in told[-1]
    with open(s.path, "a", encoding="utf-8") as f:
        f.write("\nREMARK 3\n")
    real = app.shutil.copy2

    def copy2(a, b, *x):
        if ".edited" in str(b):
            raise PermissionError("in use")
        return real(a, b, *x)
    monkeypatch.setattr(app.shutil, "copy2", copy2)
    s.set_summary("still saved")
    s.save_if_dirty()
    assert "still saved" in read(s.path) and not getattr(s, "save_bad", False)
    a = app.App()
    assert a.api_delete_meeting(os.path.basename(s.path))["ok"]
    assert not [n for n in os.listdir(app.MEETINGS_DIR) if n.startswith(os.path.basename(s.path)[:-3])]


def test_an_older_file_continued_the_next_morning_stays_writable(app):
    s = app.Session(app.sanitize({}))
    s.started = datetime.datetime(2026, 5, 1, 15, 0, 0)
    s.path = os.path.join(app.MEETINGS_DIR, "meeting_2026-05-01_15-00-00.md")
    s.add("them", ts(2026, 5, 1, 15, 0, 5), ts(2026, 5, 1, 15, 0, 9), "One", "en", [])
    s.resumes = [ts(2026, 5, 2, 10, 0)]
    s.add("them", ts(2026, 5, 2, 10, 1), ts(2026, 5, 2, 10, 1, 5), "Two", "en", [])
    s.save_if_dirty()
    old = read(s.path).replace("continued on 2026-05-02 at 10:00", "continued at 10:00")
    with open(s.path, "w", encoding="utf-8") as f:
        f.write(old)
    o = app.Session.load_md(app.sanitize({}), s.path)
    assert not o.readonly and o.render() == old


def test_undo_after_the_list_was_made_again(app):
    a = app.App()
    s = a.last_session = meeting(app, a.cfg)
    gone = dict(s.tasks[0])
    a.api_tasks("remove", gone["id"])
    s.set_tasks([{"kind": "task", "what": "Another one", "t": gone["t"] + 1, "id": gone["id"]}])
    assert a.api_tasks("restore", item=gone)["ok"]
    a.api_tasks("restore", item=gone)
    assert sorted(x["what"] for x in s.tasks) == sorted(["Another one", gone["what"]]) and len({x["id"] for x in s.tasks}) == 2


def test_a_cloud_model_never_gets_a_picture_in_local_only(app):
    a = app.App()
    a.cfg.update(app.sanitize({**a.cfg, "providers": [{"id": "oll", "name": "Ollama", "base_url": "http://127.0.0.1:11434/v1", "api_key": "x"}],
                               "screen_provider": "oll", "screen_model": "qwen3-vl:235b-cloud"}))
    a.cfg["local_only"], app.LOCAL_ONLY[0] = True, True
    with pytest.raises(app.APIError):
        a.vision_target()
    a.cfg["screen_model"] = "qwen3-vl:8b"
    assert a.vision_target() == ("oll", "qwen3-vl:8b")


def test_the_topic_after_continue(app):
    cfg = app.sanitize({"context": "Old topic"})
    s = app.Session(cfg)
    s.freeze()
    s.was, s.own = {"context": s.own["context"]}, {}           # what Continue does for the same job
    cfg["context"] = ""
    assert s.val("context") == "Old topic"
    cfg["context"], cfg["glossary"] = "New topic", "RMAN"
    assert s.val("context") == "New topic" and s.val("glossary") == "RMAN"
