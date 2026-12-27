"""Play every legal numbered move in plain mode. Run after explore.py.

Each case starts at a previously verified E1 witness. Test the physical
number, resulting scene, exact saved trail and recovery in the native game.
"""
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from struct import unpack_from

from explore import BIN, BUILD, spool
from terminal import PAGES, play


def cases():
    pages = list(PAGES.values())
    data = (BUILD/"cases.bin").read_bytes()
    i = 8
    group = []
    while i < len(data):
        state, _, count, length, _ = unpack_from("<QHBBH",data,i)
        i += 14
        trail = data[i:i+length]
        i += length
        actions = [unpack_from("<IQ",data,i+12*k) for k in range(count)]
        i += 12*count
        if not count:
            continue
        group.append((pages[(state&1023)-1], trail,
                      [(edge>>24, pages[(actions[(edge>>24)-1][1]&1023)-1])
                       for edge,_ in actions]))
        if len(group) == 160:
            yield group
            group = []
    if group:
        yield group


def check(group):
    commands = []
    for _,prefix,edges in group:
        resume = "resume "+spool(prefix)
        commands.append(resume)
        for n,(slot,destination) in enumerate(edges,1):
            commands.extend((str(n),"save"))
            commands.append(("back","retry",resume)[destination.kind])
    frames = iter(play(commands))
    counts = Counter()
    for source,prefix,edges in group:
        initial = next(frames)
        assert source.title in initial
        for slot, dest in edges:
            frame = next(frames)
            assert dest.title in frame, (source.name,dest.name,frame)
            assert ("LINE LOST" in frame) == (dest.kind == 1)
            assert ("THE END" in frame) == (dest.kind == 2)
            assert "RESUME "+spool(prefix+bytes([slot]))+"\n" in next(frames)
            assert initial == next(frames), (source.name, dest.name)
            counts[dest.kind] += 1
    return counts


if __name__ == "__main__":
    print(BIN.name, sha256(BIN.read_bytes()).hexdigest(),flush=True)
    counts, pending = Counter(), deque()
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i,group in enumerate(cases(),1):
            pending.append(pool.submit(check,group))
            if len(pending) >= 6:
                counts.update(pending.popleft().result())
            if i%50 == 0:
                print("Checked",sum(counts.values()),flush=True)
        while pending:
            counts.update(pending.popleft().result())
    print("Steps",sum(counts.values()),"BACK",counts[0],"RETRY",counts[1],"ending",counts[2])
    assert counts == {0:118849,1:68272,2:8640}
    print("PASS")
