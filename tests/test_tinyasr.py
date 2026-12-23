"""6.43: TinyASR, a light local speech-to-text engine."""
import gzip
import hashlib
import http.server
import os
import threading

import pytest


def test_catalog(app, monkeypatch, tmp_path):
    ids = [m["id"] for m in app.TINY_CATALOG]
    assert ids[0] == "tinyasr-en-fa" and len(ids) == len(set(ids))
    for m in app.TINY_CATALOG:
        assert m["langs"] and all(x in app.LANGS for x in m["langs"])
        assert [f[0] for f in m["files"]][1:] == ["silero_vad.onnx", "tinylid.bin"]
        assert all(len(f[2]) == 64 and f[1] > 1_000_000 for f in m["files"])
    monkeypatch.setattr(app, "RES_DIR", str(tmp_path))
    monkeypatch.setattr(app, "APP_DIR", str(tmp_path))
    monkeypatch.delenv("MA_TINYASR_LIB", raising=False)
    assert not any(m.get("engine") == "tiny" for m in app.stt_catalog())       # not offered without its engine
    lib = tmp_path / "lib"
    lib.write_bytes(b"x")
    monkeypatch.setenv("MA_TINYASR_LIB", str(lib))
    assert any(m.get("engine") == "tiny" for m in app.stt_catalog())


def test_words_become_sentences(app):
    w = [dict(text="Hello", start=0.6, end=0.9), dict(text="there.", start=1.0, end=1.4), dict(text="Next", start=1.5, end=1.7),
         dict(text="one", start=3.0, end=3.2)]
    s = app.tiny_segments(w, 0.5)
    assert [x["text"] for x in s] == [" Hello there.", " Next", " one"]
    assert s[0]["start"] == 0.1 and s[0]["end"] == 0.9
    assert app.tiny_join([dict(text="你"), dict(text="好", join=True)]).strip() == "你好"
    assert app.tiny_segments([]) == []


@pytest.fixture
def served(app, monkeypatch, tmp_path):
    files = {n: gzip.compress(os.urandom(3000)) for n in ("xx.tzf", "silero_vad.onnx", "tinylid.bin")}
    broken = {"name": ""}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            n = os.path.basename(self.path)[:-3]
            b = files.get(n)
            body = b"<html>blocked</html>" if n == broken["name"] else b
            self.send_response(200 if b else 404)
            self.send_header("Content-Length", str(len(body or b"")))
            self.end_headers()
            self.wfile.write(body or b"")

        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(app, "HF_HOSTS", (f"http://127.0.0.1:{srv.server_address[1]}",))
    monkeypatch.setattr(app, "MODELS_DIR", str(tmp_path / "models"))
    item = {"id": "tinyasr-xx", "mb": 1, "engine": "tiny", "ui": "stt", "langs": ["fa"], "note": "",
            "files": tuple((n, len(b), hashlib.sha256(b).hexdigest()) for n, b in files.items())}
    yield item, broken, files
    srv.shutdown()


def test_download_is_checked_and_unpacked(app, monkeypatch, served, tmp_path):
    item, broken, files = served
    broken["name"] = "silero_vad.onnx"                                  # a block page in place of one file
    d = app.TinyDownload(item, "", lambda st: None)
    d.run()
    assert d.state["state"] == "error" and not os.path.isdir(d.dest)
    broken["name"] = ""
    d = app.TinyDownload(item, "", lambda st: None)                    # again: goes on and finishes
    d.run()
    assert d.state["state"] == "done", d.state
    assert sorted(os.listdir(d.dest)) == ["silero_vad.onnx", "tinylid.bin", "xx.tzf"]
    assert open(os.path.join(d.dest, "xx.tzf"), "rb").read() == gzip.decompress(files["xx.tzf"])
    assert app.is_tiny_dir(d.dest) and app.model_label(d.dest) == "xx (TinyASR)"
    monkeypatch.setattr(app, "tiny_lib_path", lambda: "")
    assert "engine" in app.model_folder(d.dest)[1]
    monkeypatch.setattr(app, "tiny_lib_path", lambda: "x")
    assert app.model_folder(d.dest)[0] == os.path.abspath(d.dest)
    assert [m["engine"] for m in app.find_models()] == ["tiny"]
    a = app.App()
    assert a.api_local_delete(d.dest)["ok"] and not os.path.isdir(d.dest)


def test_the_real_engine_when_available(app):
    """Runs only where the engine and a tinyasr-en-fa model folder are given."""
    if not (os.environ.get("MA_TINYASR_LIB") and os.environ.get("MA_TINYASR_MODEL")):
        pytest.skip("no TinyASR engine here")
    from tiny_real import check
    check(app, os.environ["MA_TINYASR_MODEL"])
