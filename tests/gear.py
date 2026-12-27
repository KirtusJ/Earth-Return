"""Replay the four GEAR timing reports against play/. Run python tests/gear.py.

The original E1 codes identify the instant the gear should have changed.
All expected inventories here are hand-written. This test reads neither
the story nor the kit rules. Each checkpoint also starts a fresh process
from SAVE, including the loss screens on both sides of a recovery.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess


GAME = Path(__file__).resolve().parents[1] / "play" / (
    "earth-return.exe" if os.name == "nt" else "earth-return"
)
MODES = ("plain", "color", "compact")

CARD = "Red lantern / Type CARD to recall the three instructions."
CUTTERS = "Wire cutters with insulated grips."
PHONE = "Field set in a sealed bag."
RIG = "Dive rig with two side cylinders."
CLOTH = "A piece of oilcloth for the reel."
TAPE = "Crew splice / A square ear of tape for a cold thumbnail."
PAPER = "Wax paper from the sandwich, saved for Nell."

NORMAL = (CARD, CUTTERS, PHONE, RIG, CLOTH, TAPE)
BROKEN = (CARD, PHONE, RIG, CLOTH, TAPE, "Only the handles of your cutters are left.")
LUNCH = NORMAL + ("Two heels of bread, butter to butter, in wax paper.",)
FOLDED = NORMAL + (PAPER,)
RETURN = (CARD, CUTTERS, RIG, TAPE, PAPER, "A piece of copper remains in Nell's arm.",
          "The field set and belt were left in the air chamber.")
HURT = RETURN + ("The pad of your middle finger is gone.",)
SPARE = NORMAL + ("A spare hand lamp that will shine through a thumb.",)
LOAN = NORMAL + ("The spare lamp is with Nell.",)


@dataclass(frozen=True)
class Page:
    title: str
    items: tuple[str, ...]
    loss: bool = False


@dataclass(frozen=True)
class Case:
    code: str
    before: Page
    action: str
    arrival: Page
    branches: tuple[tuple[tuple[str, Page], ...], ...]

    def walk(self):
        yield "resume " + self.code, self.arrival
        yield "back", self.before
        yield self.action, self.arrival
        for branch in self.branches:
            yield from branch
            # Retry the fatal move, then walk back to the event.
            yield "retry", branch[-2][1] if len(branch) > 1 else self.arrival
            if len(branch) > 1:
                yield "back", self.arrival
        yield "back", self.before


CASES = (
    Case("E1-22111-33212-22111-13212-11111-12221-13-422",
         Page("An old way through", NORMAL), "metal", Page("Dental work", BROKEN),
         ((("dive", Page("A better tool", BROKEN, loss=True)),),
          (("keep", Page("Five days", BROKEN)),
           ("brace", Page("A long convalescence", BROKEN, loss=True))))),
    # There is no immediate loss after LUNCH. Only FOLD saves the paper.
    Case("E1-11211-13321-22211-11321-21111-11222-1121-993",
         Page("Five days", LUNCH), "lunch", Page("The expensive bit", NORMAL),
         ((("fold", Page("The buried length", FOLDED)),
           ("draw", Page("French seam", FOLDED, loss=True))),
          (("ask", Page("Short watches", NORMAL)),
           ("pair", Page("The understudy", NORMAL, loss=True))))),
    Case("E1-11221-13321-22211-11321-21111-11222-11211-11211-111-581",
         Page("The second narrow place", RETURN), "flat", Page("The snag", HURT),
         ((("bolt", Page("From the end", HURT, loss=True)),),
          (("loop", Page("The upwelling", HURT)),
           ("sun", Page("A stone in the road", HURT, loss=True))))),
    Case("E1-22111-33212-22211-11121-21111-11222-13-153",
         Page("An inch for the regulator", SPARE), "light", Page("The loan of a light", LOAN),
         ((("pull", Page("The loan repaid", LOAN, loss=True)),),
          (("follow", Page("An old way through", LOAN)),
           ("push", Page("The second regulator", LOAN, loss=True))))),
)


def play(game, mode, steps):
    commands = [c for action, _ in steps for c in (action, "gear", "save")]
    data = ("\n".join(commands) + "\nquit\n").encode("ascii")
    proc = subprocess.run([game, "--" + mode], input=data, capture_output=True, timeout=15)
    assert not proc.returncode and not proc.stderr, (mode, proc.returncode, proc.stderr[-300:])
    raw = proc.stdout.decode("ascii")
    assert ("\x1b" in raw) == (mode == "color")
    frames = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", raw).split(" > ")
    assert len(frames) == len(commands) + 2 and "Line closed." in frames[-1], mode
    results = []
    for index, (action, page) in enumerate(steps):
        scene, gear, save = frames[3 * index + 1:3 * index + 4]
        where = (mode, action, page.title)
        assert page.title in [line.strip() for line in scene.splitlines()], (where, scene)
        assert ("LINE LOST" in scene) == page.loss, where
        assert "PERSONAL EFFECTS" in gear and "[ENTER] return" in gear, where
        body = gear.split("PERSONAL EFFECTS", 1)[1].split("[ENTER] return", 1)[0]
        items = Counter(" ".join(t.split()) for t in re.split(r"(?m)^ +\* ", body)[1:])
        expected = Counter(page.items)
        assert items == expected, (where, "missing", expected - items, "unexpected", items - expected)
        codes = re.findall(r"(?m)^RESUME (E1-[0-9-]+)\r?$", save)
        assert len(codes) == 1, (where, save)
        results.append((page, codes[0]))
    return results


def check(game=GAME):
    restored = checked = 0
    for mode in MODES:
        for case in CASES:
            checkpoints = {case.arrival: case.code}
            for page, code in play(game, mode, list(case.walk())):
                assert checkpoints.setdefault(page, code) == code, (mode, page.title, code)
                checked += 1
            for page, code in checkpoints.items():
                replayed = play(game, mode, [("resume " + code, page)])
                assert replayed == [(page, code)], (mode, page.title, code)
                restored += 1
    print("PASS", len(CASES), "reported events in", len(MODES), "modes,",
          checked, "GEAR checks,", restored, "fresh restores with matching gear and codes")


if __name__ == "__main__":
    check()
