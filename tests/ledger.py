"""Check the cumulative TALLY in one real, uninterrupted game session.

Run from the repository root after building the game.

    python tests/ledger.py
    python tests/ledger.py --emit build/ledger.in
    play/earth-return --plain < build/ledger.in > build/ledger.out
    python tests/ledger.py --check build/ledger.out

The redirection example uses a POSIX shell. The default launches the local
binary on Windows or Linux and checks the output in memory. --emit only
writes commands. --check regenerates the same expectations for a captured
plain transcript. Generate and replay from the same story revision.
"""
from __future__ import annotations

import argparse
from collections import deque
import hashlib
from pathlib import Path
import subprocess

from explore import BIN, changed, eligible, button
from terminal import PAGES, verify_frame


def choices(key, facts):
    return [move for move in PAGES[key].moves if eligible(move[-1], facts)]


def witnesses():
    """Find a shortest legal route per distinct loss text, plus one win."""
    start = ("t_truck", frozenset())
    pending = deque([(start, b"")])
    visited = {start}
    losses = {}
    win = None
    while pending:
        (key, facts), path = pending.popleft()
        page = PAGES[key]
        if page.kind == 1:
            text = tuple(t for detail, guard, t in page.lines
                         if not detail and eligible(guard, facts))
            losses.setdefault((key, text), path)
        elif page.kind == 2 and win is None:
            win = path
        for n, (_, _, _, target, edits, _) in enumerate(choices(key, facts), 1):
            state = (target, changed(edits, facts))
            if state not in visited:
                pending.append((state, path + bytes([n])))
                visited.add(state)
    assert win and losses
    assert {key for key, _ in losses} == {key for key, p in PAGES.items() if p.kind == 1}
    return list(losses.values()), win


def fixture():
    commands = ["tally", ""]
    overlays = {0: []}
    scenes = {}
    seen = set()

    def move(command, state):
        scenes[len(commands)] = state
        commands.append(command)

    def tally(state):
        overlays[len(commands)] = [p.title for key, p in PAGES.items() if key in seen]
        commands.append("tally")
        move("", state)  # Leaving the overlay must restore the exact same frame.

    losses, win = witnesses()
    for seed, path in [*enumerate(losses), (0, win)]:
        state = ("t_truck", frozenset())
        move("start", state)
        for i, number in enumerate(path):
            before = state
            _, verb, label, target, edits, _ = choices(*state)[number - 1]
            state = target, changed(edits, state[1])
            # Mix ordinal, verb and full-label input, including pasted whitespace.
            pasted = " \t " + label.upper().replace(" ", "\t") + "  "
            move((str(button(PAGES[before[0]],before[1],number)), verb, pasted)[(seed + i) % 3], state)
        if PAGES[state[0]].kind == 1:
            seen.add(state[0])
            move("retry", before)
            move(verb, state)
        tally(state)
    fresh = ("t_truck", frozenset())
    move("start", fresh)
    tally(fresh)
    commands.append("quit")
    return ("\n".join(commands) + "\n").encode("ascii"), scenes, overlays, len(losses)


def check(raw, commands, scenes, overlays):
    # Redirected output contains a cursor per input line, without local echo.
    frames = raw.decode("ascii").split(" > ")[1:]
    assert len(frames) == commands, len(frames)
    assert frames[-1].rstrip().endswith("Line closed.")
    for i, (key, facts) in scenes.items():
        verify_frame(frames[i], PAGES[key], facts, "plain")
    for i, expected in overlays.items():
        panel = frames[i]
        assert "INCIDENTS  /  THIS SESSION" in panel and "[ENTER] return" in panel, i
        names = [s.strip()[2:] for s in panel.splitlines() if s.strip().startswith("* ")]
        assert names == expected, (i, names, expected)
        count = (f"Distinct losses witnessed: {len(names)}." if names else "No losses recorded.")
        assert count in panel, (i, count)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--emit", type=Path, help="write LF commands without starting the game")
    group.add_argument("--check", type=Path, help="check captured --plain output")
    args = parser.parse_args()
    data, scenes, overlays, versions = fixture()
    count = len(data.splitlines())
    print(count, "commands,", versions, "loss texts played twice,", len(overlays), "tallies")
    if args.emit:
        args.emit.parent.mkdir(parents=True, exist_ok=True)
        args.emit.write_bytes(data)
        return
    if args.check:
        raw = args.check.read_bytes()
    else:
        proc = subprocess.run([BIN, "--plain"], input=data, capture_output=True, timeout=90)
        assert not proc.returncode and not proc.stderr, (proc.returncode, proc.stderr[-500:])
        raw = proc.stdout
    check(raw, count, scenes, overlays)
    print("PASS", len(overlays[max(overlays)]), "distinct losses retained after winning and restarting")
    print("Transcript SHA256", hashlib.sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
