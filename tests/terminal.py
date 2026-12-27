"""Exercise the packaged game over its real terminal protocol, without test hooks.

Run after building. Use --all-states for a longer sweep of every reachable
state with GEAR and a bad command to check that the trail stays intact.
"""
from __future__ import annotations
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
import argparse
import hashlib
import re
import subprocess

from explore import ROOT, BIN, read, walk, spool, eligible, changed, printed, button

ESC = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
PAGES, FLAGS = read()
OBJECTS = [row.split("|",1) for row in (ROOT/"story/kit.txt").read_text().splitlines()
           if row.strip() and not row.startswith("#")]
RUNS = Counter()
COUNTER_LOCK = Lock()


def flatten(s):
    return " ".join(s.split())


def run_bytes(raw, mode):
    p = subprocess.run([BIN, "--"+mode], input=raw, capture_output=True, timeout=45)
    with COUNTER_LOCK:
        RUNS["processes"] += 1
        RUNS["input_lines"] += raw.count(b"\n")
    assert p.returncode == 0 and not p.stderr, (p.returncode,p.stderr[-500:],p.stdout[-400:])
    s = p.stdout.decode("ascii")
    assert ("\x1b" in s) == (mode=="color")
    return ESC.sub("",s)


def play(cmds, mode="plain"):
    raw = ("\n".join(cmds + ["q","start"])+"\n").encode()
    s = run_bytes(raw,mode)
    assert s.count("Line closed.") == 1 and s.rstrip().endswith("Line closed.")
    # Every completed request leaves one interactive cursor. Do not depend
    # on PTY echo. No story paragraph contains this marker.
    parts = s.split(" > ")
    assert len(parts) == len(cmds)+2, (cmds[:4],len(parts),s[-900:])
    return parts[1:-1]


def follow(path):
    room, facts = "t_truck", frozenset()
    for n in path:
        item = [m for m in PAGES[room].moves if eligible(m[-1],facts)][n-1]
        room, facts = item[3], changed(item[4],facts)
    return room, facts


def body(page,facts):
    return [(d,t) for d,c,t in page.lines if eligible(c,facts)]


def verify_frame(frame, page, facts, mode):
    shown = flatten(frame)
    assert page.title in shown, (page.name,shown)
    assert ("LINE LOST" in shown) == (page.kind == 1), shown
    assert ("THE END" in shown) == (page.kind == 2), shown
    assert ("SURFACE" if not page.depth else f"-{page.depth} m") in shown, shown
    items = body(page,facts)
    expected = [page.title]+[text for d,text in items if not d]
    for i,(_,verb,label,*_) in enumerate(printed(page,facts),1):
        expected.append(f"[{i}] {verb} {label}")
    relevant = shown.split(page.title,1)[-1].strip()
    for t in expected[1:]:
        assert relevant.startswith(flatten(t)), (page.name,t,relevant)
        relevant = relevant[len(flatten(t)):].strip()
    assert relevant.startswith(("Number or verb","RETRY","CREDITS")), (page.name,relevant)
    width = max(map(len,frame.splitlines()))
    assert width <= (46 if mode == "compact" else 75), (page.name,width,frame)
    RUNS["verified_frames"] += 1


def render_cases(signatures):
    # A display case is a distinct combination of room, paragraphs, LOOK
    # details and active action records. A different history alone is not one.
    for mode in ("plain","color","compact"):
        columns = height = 0
        cases = list(signatures.values())
        for i in range(0,len(cases),24):
            group = cases[i:i+24]
            cmds = []
            for path,moves in group:
                cmds.extend(["resume "+spool(path),"look","","save","gear","log"])
            frames = iter(play(cmds,mode))
            for path,moves in group:
                name, facts = follow(path)
                page = PAGES[name]
                frame = next(frames)
                verify_frame(frame,page,facts,mode)
                columns = max(columns,*map(len,frame.splitlines()))
                height = max(height,len(frame.splitlines()))
                look = flatten(next(frames))
                for d,t in body(page,facts):
                    if d:
                        assert flatten(t) in look, (name,t,look)
                assert flatten(next(frames)) == flatten(frame), name
                assert "RESUME "+spool(path)+"\n" in next(frames), name
                gear = flatten(next(frames))
                check_gear(gear, facts)
                log = flatten(next(frames))
                assert (page.title in log if path else "Nothing on the reel" in log), log
        print(mode, len(cases), "display cases, max scene columns/rows", columns, height)


def check_gear(gear,facts):
    for cond,text in OBJECTS:
        assert (flatten(text) in gear) == eligible(cond,facts), (cond,text,facts,gear)
    assert gear.count("*") >= 1, gear


def reach_terminals(signatures):
    # Real full playthroughs: no RESUME, using typed verbs. Check each
    # intermediate screen, then retry the last decision and check the tally.
    finished = set()
    for (name,_,_), (path,moves) in signatures.items():
        page = PAGES[name]
        if not page.kind:
            continue
        if name in finished and page.kind != 1:
            continue
        finished.add(name)
        cmds = ["START"]
        expected = [("t_truck",frozenset())]
        for n in path:
            at, facts = expected[-1]
            choices = [m for m in PAGES[at].moves if eligible(m[-1],facts)]
            edge = choices[n-1]
            cmds.append(edge[1].upper())
            expected.append((edge[3],changed(edge[4],facts)))
        if page.kind == 1:
            cmds.extend(["retry",str(button(PAGES[at],facts,path[-1])),"tally"])
        else:
            cmds.extend(["credits","","back"])
        frames = play(cmds)
        for f,(location,facts) in zip(frames,expected):
            verify_frame(f,PAGES[location],facts,"plain")
        if page.kind == 1:
            assert frames[-3] == frames[-5] and frames[-2] == frames[-4], name
            assert "Distinct losses witnessed: 1." in frames[-1] and page.title in flatten(frames[-1])
        else:
            assert frames[-2] == frames[-4] and "line is closed" in frames[-1]
        RUNS["terminal_paths"] += 1
    assert finished == {p.name for p in PAGES.values() if p.kind}


def adverse():
    bad = ["x","314","00","0","-1","3xyz","@t_truck","1; quit","1"+" "*260,
           "resume E1-0-100","resume "+spool(bytes([9])),"resume "+spool(bytes([0,1])),
           "resume E1-1-"+("0"*300),"resume E1-","-1","resume E1-?!?!","resume E2-0-101"]
    actual = play(["start"]+bad+["","UNWRAP","restart","no","look","","BACK","1","restart","yes"])
    assert all("unchanged" in s or "printed number" in s for s in actual[1:1+len(bad)])
    assert actual[0] == actual[len(bad)+1] == actual[-4] == actual[-1]
    assert actual[-9] == actual[-7] == actual[-5] == actual[-3], actual[-9:]
    assert "Discard" in actual[-8] and "Discard" in actual[-2]
    assert play(["start","unwrap"])[1] == play(["start","  OpEN   the Lunch NELL made you  "])[1]
    assert play(["start","work","peel","feed","card"])[-1].count("White tape marks our end.") == 1
    assert "no instructions" in play(["start","card"])[-1]
    for mode in ("plain","compact","color"):
        for cmd, title in [("help","FIELD MANUAL"), ("resume "+spool(b"\x01"), "The two ends"),
                           ("save","FIELD COPY"), ("gear","PERSONAL EFFECTS")]:
            trial = play(["start","work","restart",cmd,"save"], mode)
            assert title in trial[-2] and spool(bytes([1 if cmd.startswith("resume") else 3])) in trial[-1]
        for verb in ("log","tally"):
            for word in ("0","x","-1","11","999"):
                trial = play(["start","work",verb+" "+word,"save"],mode)
                assert "Use "+verb.upper() in trial[2] and spool(b"\x03") in trial[-1]
        for word in ("", "no", "1", "peel", "ye"):
            trial = play(["start","work","restart",word],mode)
            assert trial[1] == trial[-1]
    for raw in [b"1\x00",b"\x1b[2J",b"\xff",b"\x02\x03",b"0"*65537]:
        s = run_bytes(b"start\r\n"+raw+b"\r\nsave\r\nquit\r\n","plain")
        assert "RESUME E1-0-101" in s and "printed number" in s
    assert "The last truck" in run_bytes(b"start","plain")
    assert "START" in run_bytes(b"","plain")
    s = run_bytes(b"start\nwork\nquit\n","plain")
    assert "RESUME "+spool(bytes([3])) in s
    for mode in ("--help","--bogus"):
        p = subprocess.run([BIN,mode],capture_output=True,timeout=3)
        assert p.returncode == (0 if mode=="--help" else 2) and b"EARTH RETURN" in p.stdout


def exhaustive():
    import struct
    path = (ROOT/"build/cases.bin").read_bytes()
    pages = list(PAGES.values())
    jobs = deque()

    def batches():
        p = 8
        pending = []
        while p < len(path):
            word,_,n,h,_ = struct.unpack_from("<QHBBH",path,p)
            history = path[p+14:p+14+h]
            facts = frozenset(f for i,f in enumerate(FLAGS) if (word>>(i+10)) & 1)
            pending.append((pages[(word&1023)-1],facts,history))
            p += 14+h+12*n
            if len(pending) == 512:
                yield pending
                pending = []
        if pending:
            yield pending

    def verify_batch():
        batch, future = jobs.popleft()
        frames = iter(future.result())
        for page, facts, history in batch:
            verify_frame(next(frames),page,facts,"plain")
            check_gear(flatten(next(frames)),facts)
            refusal = ["printed number", "RETRY", "START again"][page.kind]
            assert refusal in next(frames), (page.name, refusal)
            assert "RESUME "+spool(history)+"\n" in next(frames)
        RUNS["full_states"] += len(batch)
        if RUNS["full_states"] % 16384 == 0:
            print("State sweeps verified", RUNS["full_states"], flush=True)

    # Bounded in-flight terminal sessions. Verify and count in source order.
    with ThreadPoolExecutor(max_workers=4) as pool:
        for batch in batches():
            cmds = []
            for _,_,history in batch:
                cmds += ["resume "+spool(history),"gear","9foo","save"]
            jobs.append((batch, pool.submit(play,cmds)))
            if len(jobs) >= 5:
                verify_batch()
        while jobs:
            verify_batch()


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--all-states", action="store_true")
    args = arg.parse_args()
    print(BIN.name,hashlib.sha256(BIN.read_bytes()).hexdigest(),flush=True)
    sigs, stats = walk(PAGES,FLAGS)
    render_cases(sigs)
    reach_terminals(sigs)
    adverse()
    if args.all_states:
        exhaustive()
        assert RUNS["full_states"] == stats["states"]
    print("PASS",dict(RUNS))

