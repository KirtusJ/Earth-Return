"""Exhaust legal story decisions, ignoring menu actions, loads and rewinds.

Reads the author's text directly. Does not import the packer or the packed
tables. Each state gets an actual witness and the exact number of histories
reaching it. Counting histories does not turn them into distinct stories.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from struct import pack
import hashlib
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
BIN = ROOT / "play" / ("earth-return.exe" if os.name == "nt" else "earth-return")
LAB = BUILD / ("lab.exe" if os.name == "nt" else "lab")


@dataclass
class Page:
    name: str
    title: str
    number: int
    act: int
    depth: int
    kind: int
    lines: list = field(default_factory=list)
    moves: list = field(default_factory=list)


def read():
    pages = {}
    flags = set()
    i = 0
    for a, story in enumerate(("timber", "karst", "deep"), 1):
        for n, raw in enumerate((ROOT / "story" / (story + ".txt")).read_text(encoding="utf-8-sig").splitlines(), 1):
            t = raw.strip()
            if not t or t.startswith("#"):
                continue
            if t[0] == "@":
                key, title, depth, *rest = t[1:].split("|")
                assert key not in pages, key
                p = Page(key, title, len(pages) + 1, a, int(depth), 0 if not rest else {"loss":1,"end":2}[rest[0]])
                pages[key] = p
            elif t[0] == ">":
                verb, label, name, *fields = t[1:].split("|")
                effects, guard = (fields + ["",""])[:2]
                changes = effects.split(",") if effects else []
                flags.update(s[1:] for s in changes)
                i += 1
                p.moves.append((i, verb, label, name, changes, guard))
            else:
                detail = t.startswith("*")
                t = t.removeprefix("*").strip()
                guard = ""
                if t[0] == "?":
                    guard, t = t[1:].split("|")
                p.lines.append((detail, guard, t))
    return pages, sorted(flags)


def eligible(guard, facts):
    if not guard:
        return True
    return all((x[1:] not in facts if x[0] == "!" else x in facts) for x in guard.split(","))


def changed(changes, facts):
    updated = set(facts)
    for op in changes:
        if op[0] == "+":
            updated.add(op[1:])
        elif op[0] == "-":
            updated.discard(op[1:])
        else:
            raise ValueError(op)
    return frozenset(updated)


def code(path):
    val = 101
    for k in path:
        val = (31 * val + k) % 997
    return val


def spool(path):
    digits = "".join(map(str,path)) or "0"
    return "E1-" + "-".join(digits[i:i+5] for i in range(0,len(digits),5)) + f"-{code(path):03d}"


# The physical order of the source remains the E1 save code order.
# Only visible rows get printed numbers, after applying the permutation.
LAYOUT = {}
for raw in (ROOT/"story/order.txt").read_text(encoding="ascii").splitlines():
    if raw and not raw.startswith("#"):
        key, order = raw.split()
        LAYOUT[key] = [int(d)-1 for d in order]


def printed(page, facts):
    order = LAYOUT.get(page.name, range(len(page.moves)))
    return [page.moves[i] for i in order if eligible(page.moves[i][-1], facts)]


def button(page, facts, ordinal):
    legal = [m for m in page.moves if eligible(m[-1], facts)]
    return 1 + printed(page, facts).index(legal[ordinal-1])


def ordered(pages):
    result, visited, active = [], set(), set()

    def post(key):
        assert key not in active, f"cycle at {key}"
        if key in visited:
            return
        active.add(key)
        for m in pages[key].moves:
            post(m[3])
        active.remove(key)
        result.append(key)
        visited.add(key)

    post("t_truck")
    assert visited == set(pages), f"orphans: {pages.keys() - visited}"
    return reversed(result)


def walk(pages, flags, check=True):
    def word(page, facts):
        return pages[page].number | sum(bits[x] for x in facts)

    bits = {x: (1 << (i + 10)) for i,x in enumerate(flags)}
    first = "t_truck"
    example = {(first, frozenset()): b""}
    population = defaultdict(dict)
    population[first][frozenset()] = (1,0,0)
    seen_actions, seen_text, signatures = set(), set(), {}
    has_way = set()
    table = bytearray(pack("<Q", pages[first].number))
    choices, outcomes, lengths = 0, Counter(), {}
    moves_from, names, by_scene = {}, {}, Counter()
    for key in ordered(pages):
        page = pages[key]
        assert population[key], f"unreachable {key}"
        for facts,(count,low,high) in population.pop(key).items():
            here = word(key,facts)
            names[here] = key
            by_scene[key] += 1
            path = example[key, facts]
            rendered = tuple((detail,text) for detail,cond,text in page.lines if eligible(cond,facts))
            assert any(not d for d,_ in rendered), f"no body at {key}"
            seen_text.update((key,i) for i,(_,cond,_) in enumerate(page.lines) if eligible(cond,facts))
            moves = [m for m in page.moves if eligible(m[-1],facts)]
            verbs = [m[1] for m in moves]
            assert len(moves) <= 9 and len(verbs) == len(set(verbs)), (key,verbs,facts)
            assert (not moves) == bool(page.kind), f"wrong terminal {key} {facts}"
            signature = (key,rendered,tuple(m[0] for m in moves))
            signatures.setdefault(signature,(path,moves))
            if page.kind:
                outcomes[page.kind] += count
                lo, hi = lengths.get(page.kind,(1000,0))
                lengths[page.kind] = (min(low,lo),max(high,hi))
                if page.kind == 2:
                    has_way.add(here)
            assert high <= 112, (key, high)
            table.extend(pack("<QHBBH",here,page.kind + 4*page.act + 16*page.depth,len(moves),len(path),code(path)))
            table.extend(path)
            # Upper byte of each edge record is the E1 slot expected at
            # that SCREEN position. Lower bytes check the original edge.
            layout = [1+moves.index(m) for m in printed(page, facts)]
            assert sorted(layout) == list(range(1,len(moves)+1))
            next_states = []
            for n,(eid,verb,label,to,edits,cond) in enumerate(moves,1):
                seen_actions.add(eid)
                dest = changed(edits,facts)
                w = word(to,dest)
                next_states.append(w)
                choices += 1
                table.extend(pack("<IQ",eid | layout[n-1] << 24,w))
                example.setdefault((to,dest),path+bytes([n]))
                v,l,h = population[to].get(dest,(0,1000,0))
                population[to][dest] = (v+count,min(low+1,l),max(high+1,h))
            assert len(set(next_states)) == len(next_states), ("identical branches",key,verbs,facts)
            moves_from[here] = next_states
    unreachable = [(p.name,m[1],m[5]) for p in pages.values() for m in p.moves if m[0] not in seen_actions]
    cold = [(p.name,guard) for p in pages.values() for i,(_,guard,_) in enumerate(p.lines) if (p.name,i) not in seen_text]
    trapped = set()
    for here, exits in reversed(moves_from.items()):
        if exits:
            if any(dest in has_way for dest in exits):
                has_way.add(here)
            else:
                trapped.add(names[here])
    print("Unseen choices",unreachable,"unseen paragraphs",cold,"unwinnable rooms",sorted(trapped))
    assert not (unreachable or cold or trapped)
    assert [p.name for p in pages.values() if p.kind==2] == ["d_return"]
    stats = {"playing":sum(p.kind==0 for p in pages.values()),
             "authored_losses":sum(p.kind==1 for p in pages.values()),
             "true_endings":sum(p.kind==2 for p in pages.values()),
             "action_rows":len(seen_actions),"states":len(moves_from),"transitions":choices,
             "loss_histories":outcomes[1],"winning_histories":outcomes[2],
             "loss_length":lengths[1],"winning_length":lengths[2],
             "display_cases":len(signatures)}
    print(json.dumps(stats,sort_keys=True))
    if check:
        (BUILD / "cases.bin").write_bytes(table)
        txt = subprocess.check_output([LAB,"run",ROOT/"tests/kernel.hn",BUILD/"cases.bin",
                                       "--allow","functions","--steps","5000000000"],cwd=BUILD,text=True)
        assert txt.strip() == f"Canary: {len(moves_from)} reachable states, {choices} legal transitions",txt
        print(txt.strip())
    return signatures, stats


if __name__ == "__main__":
    walk(*read())

