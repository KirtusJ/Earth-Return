"""Play the shortest and longest ways out. Requires tests/explore.py first.

The graph fixtures are in forward topological order. Keep only the shortest
and longest history to each pending state. At the end, compare the four
selected walks with the authored text through the shipping console.
"""
from struct import unpack_from

from explore import BUILD, spool, button
from terminal import PAGES, play, follow, verify_frame, flatten, eligible


def extend(records, key, short, long):
    if key in records:
        a, b = records[key]
        short = min(a, short, key=len)
        long = max(b, long, key=len)
    records[key] = short, long


def extremes():
    data = (BUILD / "cases.bin").read_bytes()
    root, = unpack_from("<Q", data)
    todo = {root: (b"", b"")}
    results = {}
    p = 8
    while p < len(data):
        word, metadata, n, h, _ = unpack_from("<QHBBH", data, p)
        a, b = todo.pop(word)
        p += 14+h
        if n == 0:
            extend(results, metadata & 3, a, b)
        for choice in range(1, n+1):
            _, destination = unpack_from("<IQ", data, p)
            p += 12
            step = bytes([choice])
            extend(todo, destination, a+step, b+step)
    assert not todo and set(results) == {1, 2}
    return results


def check(path, kind, mode):
    # No jumps on the first walk. Then enter the same code on the title
    # screen in a separate process and compare the history after resumption.
    digits = []
    for i, n in enumerate(path):
        key, facts = follow(path[:i])
        digits.append(str(button(PAGES[key], facts, n)))
    first = play(["start", *digits, "save", "log", ""], mode)
    for i in range(len(path)+1):
        key, facts = follow(path[:i])
        verify_frame(first[i], PAGES[key], facts, mode)
    key, facts = follow(path)
    assert PAGES[key].kind == kind
    save = "RESUME "+spool(path)
    assert save+"\n" in first[-3] and first[-1] == first[-4]
    log = flatten(first[-2])
    for i in range(max(0, len(path)-10), len(path)):
        name, before = follow(path[:i])
        page = PAGES[name]
        action = [m for m in page.moves if eligible(m[-1],before)][path[i]-1]
        assert f"{i+1}. {page.title} / {action[2]}" in log
    if len(path) > 10:
        assert " 1. The last truck / " not in " "+log
    extra = "RESUME "+spool(path+b"\x01")
    too_long = "RESUME "+spool(bytes([1])*113)
    typo = save[:-1]+str((int(save[-1])+1)%10)
    second = play([save,"log","",extra,too_long,typo,"save",""], mode)
    assert second[0] == second[2] == second[-1] == first[-1]
    assert second[1] == first[-2] and second[-2] == first[-3]
    assert all("unchanged" in frame for frame in second[3:6])


if __name__ == "__main__":
    for kind, pair in extremes().items():
        for path in pair:
            for mode in ("plain","color","compact"):
                check(path,kind,mode)
            print("PASS", ["","loss","win"][kind],len(path),"moves in all three modes")
