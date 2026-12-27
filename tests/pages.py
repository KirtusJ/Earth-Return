"""Check LOG and TALLY paging with original E1 field copies. Run python tests/pages.py."""
import re

from terminal import flatten, play


DENTAL = "E1-22111-33212-22111-13212-11111-12221-13-422"
# Already in book order. Restore them backwards to exercise reordering.
LOSSES = (
    ("E1-2231-073", "The understory"),
    ("E1-2233-075", "The short end"),
    ("E1-22111-2-634", "Surface tension"),
    ("E1-22111-11-681", "Running out of room"),
    ("E1-22211-31-045", "The long splinter"),
    ("E1-22111-32-744", "The view from above"),
    ("E1-22112-3-666", "The standing piece"),
    ("E1-22212-21-975", "A shallow cut"),
    ("E1-22112-12-646", "Thrown free"),
    ("E1-22113-2-696", "One stick of timber"),
    ("E1-22113-112-935", "Change of shift"),
)


def numbers(frame):
    return [int(n) for n in re.findall(r"\* (\d+)\. ", flatten(frame))]


def log(mode):
    cmds = ["resume " + DENTAL, "log", "log 1", "LOG 2", "log 3", "log 4", "log 5",
            "log 11", "back", "log 2", "metal", "restart", "log 2", "save"]
    frames = play(cmds, mode)
    assert frames[1] == frames[2]
    for i, page in enumerate(frames[2:6]):
        end = 32 - 10 * i
        assert numbers(page) == list(range(max(1, end - 9), end + 1))
        assert "Now at Dental work." in flatten(page)
        assert ("Earlier entries / LOG " + str(i + 2) in flatten(page)) == (end > 10)
    assert "13. The dry locker / Take Nell's slate" in flatten(frames[3])
    assert "32. An old way through / Wedge the cutters" in flatten(frames[1])
    assert "No earlier entries" in flatten(frames[6])
    assert "LOG 10" in flatten(frames[7])
    assert numbers(frames[9]) == list(range(12, 22))
    assert frames[12] == frames[3]  # The LOG request also cancels RESTART.
    assert "RESUME " + DENTAL in flatten(frames[13])


def names(frame):
    return re.findall(r"(?m)^ +\* ([^\r\n]+)", frame)


def tally(mode):
    titles = [title for _, title in LOSSES]
    load = ["resume " + code for code, _ in reversed(LOSSES)]
    cmds = ["tally 1", *load[:-1], "tally 1", "tally 2", load[-1],
            "tally 1", "tally 2", "tally", "retry", "brace", "tally 2",
            "tally 0", "tally x", "tally 11", "start", "tally"]
    frames = play(cmds, mode)
    assert "No losses recorded." in flatten(frames[0])
    ten, empty, _, first, second, full, _, _, repeat, *tail = frames[len(LOSSES):]
    assert names(ten) == titles[1:] and "Next page" not in ten
    assert "No entries here" in empty
    assert names(first) == titles[:10] and "Next page / TALLY 2" in first
    assert names(second) == titles[10:] and repeat == second
    assert names(full) == titles and tail[-1] == full
    assert "Distinct losses witnessed: 11." in flatten(second)
    for rejected in tail[:3]:
        assert "TALLY 10" in flatten(rejected) and "PAGE 99" not in rejected


if __name__ == "__main__":
    for style in ("plain", "color", "compact"):
        log(style)
        tally(style)
    print("PASS three modes, LOG page boundaries and rewind, TALLY rollover and deduplication")
