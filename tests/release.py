"""Recreate the release comparison on this machine. No build or VM required.

This is an exact check against a fixed release, including spelling, whitespace
and terminal control codes. For a new edition, use the semantic checks first.
"""
import hashlib
import json
import subprocess

from zipfile import ZipFile

from explore import BIN, ROOT
from ledger import fixture


def examples():
    intro = b"help\n\nabout\n\nstart\nlook\n\ngear\n\nlog\n\nsave\n\nlosses\n\nquit\n"
    yield "intro", [], intro
    yield "compact", ["--compact"], intro
    yield "color", ["--color"], intro
    yield "prompt", [], b""
    yield "usage", ["--help"], b"\n"
    yield "badoption", ["--invalid"], b"\n"
    yield "encoding", [], b" \tStArT\r\n\tLOOK \r\n\r\n\xff\n\x1b[2J\n\x00\nsave\nq\n"
    yield "lines", [], b"bad"*32768 + b"\nstart\ngear\nquit"
    yield "restart", [], b"start\n1\nrestart\nno\nlog\nrestart\nyes\nsave\n\nquit\n"
    yield "badcode", [], b"start\n1\nresume e1-0-000\nresume e1-0-AAA\nsave\n\nq\n"
    for name in ("careful","quick"):
        tape = (ROOT/"tests"/"routes"/(name+".txt")).read_bytes()
        for style in ("plain","color","compact"):
            yield name+"_"+style, ["--"+style], tape
    yield "ledger", ["--plain"], fixture()[0]


def digest(data):
    return hashlib.sha256(data).hexdigest()


if __name__ == "__main__":
    record = json.loads((ROOT/"acr/platforms.json").read_bytes())
    for name, expected in record["binaries"].items():
        assert digest((ROOT/"play"/name).read_bytes()) == expected, name
    with ZipFile(ROOT/"play"/"Earth-Return.zip") as package:
        names = {*record["binaries"], "README.txt", "NOTICE.txt", "SHA256SUMS"}
        assert sorted(package.namelist()) == sorted("Earth Return/"+n for n in names)
        for name in names:
            assert package.read("Earth Return/"+name) == (ROOT/"play"/name).read_bytes()
        assert package.getinfo("Earth Return/earth-return").external_attr >> 16 == 0o100755
    seen = set()
    total = 0
    for name, opts, tape in examples():
        result = subprocess.run([BIN,*opts], input=tape, capture_output=True, timeout=90)
        observed = dict(status=result.returncode, stdout_sha256=digest(result.stdout),
                        stdout_bytes=len(result.stdout),stderr_bytes=len(result.stderr))
        assert observed == record["redirect_details"][name], (name, observed)
        seen.add(name)
        total += len(result.stdout)
    assert seen == set(record["redirect_details"])
    assert total == record["stdout_bytes_per_platform"]
    print("PASS", BIN.name, len(seen), "recorded cases,", total, "output bytes")
