"""Audit E1 replay and the incentives of the numbered interface.

The reference digest was obtained before editing 98b4550, with its original
three acts. Breadth-first discovery numbers identify the ordered, rooted
graph independently of fact encoding and changes to the displayed prose.
"""
from collections import deque
from hashlib import sha256

from explore import eligible, changed, printed, spool
from terminal import PAGES, play

ORIGINAL = "1e6f47b2d30979e0ba24d31933910eaec7721806f743cb02f967721939b636d0"


def step(state, move):
    return move[3], changed(move[4],state[1])


def catalog():
    start = "t_truck", frozenset()
    ids = {start: 0}
    todo = deque([(start, b"")])
    digest, menus, arrivals = sha256(), {}, {}
    edges = 0
    while todo:
        state, path = todo.popleft()
        key, facts = state
        page = PAGES[key]
        if key == "k_cache":
            arrivals[state] = path
        order = printed(page, facts)
        if len(order) > 1:
            sig = key, tuple((m[1],m[2]) for m in order)
            menus[sig] = tuple(PAGES[m[3]].kind != 1 for m in order)
        line = [str(ids[state]),key,str(page.kind)]
        original = [m for m in page.moves if eligible(m[-1],facts)]
        for n,m in enumerate(original,1):
            dest = step(state,m)
            if dest not in ids:
                ids[dest] = len(ids)
                todo.append((dest,path+bytes([n])))
            line.extend([m[1], str(ids[dest])])
            edges += 1
        digest.update(("|".join(line)+"\n").encode())
    print(len(ids),edges,digest.hexdigest())
    assert digest.hexdigest() == ORIGINAL
    for act in "tkd":
        records = [v for (key,_),v in menus.items() if key.startswith(act+"_")]
        print(act,len(records),"menus. Survival by position",
              [(sum(r[i] for r in records if len(r)>i),sum(len(r)>i for r in records))
               for i in range(max(map(len,records)))],"last",sum(r[-1] for r in records))
    return arrivals


def fixed(state, pick):
    tape = []
    while PAGES[state[0]].act == 2 and not PAGES[state[0]].kind:
        page = PAGES[state[0]]
        order = printed(page,state[1])
        index = pick % len(order)
        tape.append(str(index+1))
        state = step(state,order[index])
    return state, tape


def check(entries):
    assert len(entries) == 28
    for pick in (0,1,-1):
        for mode in ("plain","color","compact"):
            survived = 0
            for state, history in entries.items():
                last, tape = fixed(state,pick)
                frames = play(["resume "+spool(history), *tape],mode)
                assert "The dry locker" in frames[0]
                assert PAGES[last[0]].title in frames[-1]
                if "LINE LOST" not in frames[-1]:
                    survived += 1
            print(mode,("first","second","last")[pick],survived,"of",len(entries),"crossed")
            assert survived == 0


if __name__ == "__main__":
    check(catalog())
