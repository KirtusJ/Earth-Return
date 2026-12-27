"""Rebuild the two native Earth Return binaries. Python is only a build tool."""
from __future__ import annotations
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess

from pack import compile_story

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache"
BUILD = ROOT / "build"
DIST = ROOT / "play"
HUMBOLDT = "32e42db79d6a222f8ee434e8cf417022855d6b6c"
CANARY = "40454ed08d8c0da3f647e7894f0ff05c27acad36"
BOOTSTRAPS = {
    "humboldt.exe": "05aeed9d3b72d90c73aeddfd677cf3e65db0643dcdb33613cab6ffabb36ac270",
    "humboldt": "c78645390d945f449e1641b918d857e2d8fd304234eccc57c333fe3386611294",
}
EXE = ".exe" if os.name == "nt" else ""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(*args, cwd=BUILD, silent=False):
    p = subprocess.run(list(map(str, args)), cwd=cwd, capture_output=True)
    log = (p.stdout + p.stderr).decode("utf-8", "replace")
    if p.returncode:
        raise SystemExit(f"Failed {args!r}\n{log[-3000:]}")
    if not silent and log:
        print(log.strip())
    return log.strip()


def checkout(parent, folder, repo, commit):
    path = parent / folder
    if not path.exists():
        parent.mkdir(exist_ok=True, parents=True)
        print(f"Fetching {repo} at {commit}")
        run("git", "init", "-q", path)
        run("git", "config", "core.autocrlf", "false", cwd=path)
        run("git", "fetch", "--depth=1", f"https://github.com/KirtusJ/{repo}.git", commit,
            cwd=path, silent=True)
        run("git", "checkout", "-q", "--detach", commit, cwd=path)
    if run("git", "rev-parse", "HEAD", cwd=path, silent=True) != commit:
        raise SystemExit(f"Expected {repo} {commit} at {path}")
    return path


def bootstrap(parent):
    hdir = checkout(parent, "humboldt", "Humboldt", HUMBOLDT)
    cdir = checkout(parent, "compiled", "Canary", CANARY)
    h = hdir / ("humboldt" + EXE)
    if digest(h) != BOOTSTRAPS[h.name]:
        raise SystemExit("Unexpected Humboldt bootstrap. Check the pin and Git checkout.")
    if not EXE:
        h.chmod(0o755)
    c = BUILD / ("canary" + EXE)
    target = "=windows" if EXE else "=linux"
    run(h, "run", "tools/build.txt", "--read", ".", "--allow", "programs", "--allow", "log",
        "--memory", 1000000000, "--steps", 100000000000, "--output", BUILD / "archive",
        cwd=cdir, silent=True)
    src = hdir / "src"
    run(h, "run", src / "build.hb", "archive", target, "--read", src, "--allow", "programs",
        "--output", c)
    if not EXE:
        c.chmod(0o755)
    return h, c, src


def build(parent, story, art):
    BUILD.mkdir(exist_ok=True, parents=True)
    DIST.mkdir(exist_ok=True, parents=True)
    h, c, src = bootstrap(parent)
    scenes, flags = compile_story(story, BUILD)
    print(len(scenes), "scenes,", len(flags), "facts,", sum(s.kind == 1 for s in scenes.values()), "losses")
    run(c, "make", "tables.rows", ROOT / "engine/return.rows", "-o", "return.canary")
    run(c, "check", "return.canary")
    report = run(c, "show", "return.canary", silent=True)
    (BUILD / "contracts.txt").write_text(report + "\n", encoding="utf-8")
    if "may never end" in report or report.count("always ends") != 8:
        raise SystemExit("Not all engine functions have termination checks.")
    run(c, "humboldt", "return.canary", h, "-o", "lab" + EXE)
    lab = BUILD / ("lab" + EXE)
    if not EXE:
        lab.chmod(0o755)
    api = run(lab, "functions", silent=True)
    if any(fn + "(" not in api for fn in ("er_slot", "er_origin", "er_choice", "er_step", "er_meta", "er_test",
                                          "er_replay", "er_sum")):
        raise SystemExit(f"Missing function in the game image:\n{api}")
    content = [ROOT / "ui/game.hn", art, BUILD / "text.hn"]
    (BUILD / "game.txt").write_bytes(b"\n".join(p.read_bytes() for p in content))
    run(h, "make", "game.txt", "--output", "game.hb")
    # The pinned upstream build rechecks its source/bytecode pairs and gate.
    host = BUILD / "host"
    shutil.copytree(src, host, dirs_exist_ok=True)
    command = (src / "humboldt.hn").read_text(encoding="utf-8")
    start = command.index("fn main(f, l)")
    end = command.index("# How many words can follow", start)
    entry = (ROOT / "tools/terminal.hn").read_text(encoding="utf-8")
    (BUILD / "host.txt").write_bytes((command[:start] + entry + command[end:]).encode())
    run(h, "make", "host.txt", "--output", "host/humboldt.hb")
    shutil.copyfile(BUILD / "game.hb", host / "page.txt")
    for target, name in (("=windows", "earth-return.exe"), ("=linux", "earth-return")):
        run(h, "run", src / "build.hb", "=", target, "--read", "host", "--allow", "programs",
            "--output", "outer")
        run(c, "humboldt", "return.canary", "outer", "-o", BUILD / name)
        if not name.endswith(".exe"):
            (BUILD / name).chmod(0o755)
        shutil.copy2(BUILD / name, DIST / name)
        print(name, digest(DIST / name))
    shutil.copyfile(BUILD / "return.canary", DIST / "return.canary")
    (DIST / "SHA256SUMS").write_bytes("".join(
        f"{digest(DIST / name)}  {name}\n"
        for name in ("earth-return", "earth-return.exe", "return.canary")).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deps", type=Path, default=CACHE,
                        help="Directory with pinned humboldt and compiled checkouts")
    args = parser.parse_args()
    build(args.deps.resolve(), ROOT / "story", ROOT / "ui/art.hn")

