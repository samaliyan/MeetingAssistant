"""Builds the TinyASR engine (one small library) from its source into tinyasr/ (used by the workflows; needs git and Rust).

    python tools/build_tinyasr.py    -> tinyasr/tinyasr.dll (Windows) or tinyasr/libtinyasr.so, and its LICENSE

The source is fixed to one commit. It is GPL-3.0-or-later (see THIRD_PARTY.md). Its models are not needed here.
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/dkaraush/tinyasr"
COMMIT = "39021c5372df3d311c9968583c60331e03ab097b"


def run(*a, **k):
    print("+", " ".join(a), flush=True)
    subprocess.run(a, check=True, **k)


def main():
    src, out = os.path.join(ROOT, "tinyasr-src"), os.path.join(ROOT, "tinyasr")
    if not os.path.isdir(os.path.join(src, ".git")):            # without the models (1.3 GB in the same repository)
        run("git", "clone", "--quiet", "--filter=blob:none", "--no-checkout", REPO, src)
    run("git", "sparse-checkout", "set", "--no-cone", "/src/", "/include/", "/Cargo.toml", "/LICENSE", "/README.md", cwd=src)
    run("git", "checkout", "--quiet", COMMIT, cwd=src)
    env = dict(os.environ)
    if os.name == "nt":                                         # no Visual C++ runtime needed on the user's computer
        env["RUSTFLAGS"] = (env.get("RUSTFLAGS", "") + " -C target-feature=+crt-static").strip()
    run("cargo", "rustc", "--release", "--features", "c-api", "--crate-type", "cdylib", "--target-dir", "target",
        cwd=src, env=env)
    name = "tinyasr.dll" if os.name == "nt" else "libtinyasr.so"
    os.makedirs(out, exist_ok=True)
    shutil.copy2(os.path.join(src, "target", "release", name), os.path.join(out, name))
    shutil.copy2(os.path.join(src, "LICENSE"), os.path.join(out, "LICENSE"))
    print("built", os.path.join(out, name), os.path.getsize(os.path.join(out, name)), "bytes")


if __name__ == "__main__":
    sys.exit(main())
