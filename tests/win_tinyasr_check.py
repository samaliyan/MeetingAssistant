"""Real check of TinyASR on Windows (run by the workflows after tools/build_tinyasr.py, not by pytest).

    python tests/win_tinyasr_check.py

Downloads the English-Persian model with the program's own downloader, then writes real English and Persian speech
with the real tinyasr.dll. A site that cannot be reached is only a warning;
a file that is not the listed one, or an engine that fails, is an error."""
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tests"))
name = "tinyasr.dll" if os.name == "nt" else "libtinyasr.so"
os.environ["MA_TINYASR_LIB"] = os.path.join(ROOT, "tinyasr", name)
os.environ["MA_NO_BROWSER"] = "1"
work = os.path.join(tempfile.mkdtemp(), "برنامه")                  # a folder with Persian letters, as some users have
os.makedirs(work)
shutil.copy2(os.path.join(ROOT, "app.py"), work)
shutil.copytree(os.path.join(ROOT, "web"), os.path.join(work, "web"))
sys.path.insert(0, work)
import app                                                          # noqa: E402
from tiny_real import check                                         # noqa: E402

d = app.TinyDownload(app.TINY_CATALOG[0], "", lambda st: None)
d.run()
if d.state["state"] != "done":
    if "SHA-256" in d.state["error"] or "HTTP 404" in d.state["error"]:      # the site answered: the program's list is wrong
        sys.exit("::error::TinyASR model download is broken: " + d.state["error"])
    print("::warning::TinyASR was not checked: the model could not be downloaded -", d.state["error"])
    sys.exit(0)
check(app, d.dest, lambda t: print("::notice::" + t))
