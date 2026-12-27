"""Pack authored records into immutable Canary tables and Humboldt text.
Build-time only. No simulation, route selection, or game state lives here.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import re
import struct
from pathlib import Path

RESERVED = set("""look l help h quit q save load undo back retry again restart start new
log journal j i inventory gear recap map hint title settings color colour plain compact
more menu resume continue credits about exit yes no spool rewind options controls
history where examine inspect status losses tally record field replay card""".split())


@dataclass
class Option:
    verb: str
    label: str
    target: str
    effects: str
    when: str
    source: str


@dataclass
class Scene:
    key: str
    title: str
    act: int
    depth: int
    kind: int
    source: str
    text: list[tuple[bool, str, str]] = field(default_factory=list)
    choices: list[Option] = field(default_factory=list)


def rows(path):
    for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        where = f"{path.name}:{n}"
        if not line.isascii() or not line.isprintable():
            raise ValueError(f"{where}: use printable ASCII, found {line!r}")
        yield line, where


def read_story(folder):
    all_scenes = {}
    kinds = {"": 0, "loss": 1, "end": 2}
    for act, name in enumerate(("timber", "karst", "deep"), 1):
        scene = None
        for line, where in rows(folder / (name + ".txt")):
            if line.startswith("@"):
                parts = line[1:].split("|")
                if len(parts) not in (3, 4):
                    raise ValueError(f"{where}: expected @id|title|depth[|kind]")
                key, title, depth, kind = (parts + [""])[:4]
                if (not re.fullmatch(r"[a-z][a-z0-9_]*", key) or key in all_scenes
                        or not title or kind not in kinds or not 0 <= int(depth) < 4096):
                    raise ValueError(f"{where}: invalid or duplicate scene {line!r}")
                scene = Scene(key, title, act, int(depth), kinds[kind], where)
                all_scenes[key] = scene
                continue
            if not scene:
                raise ValueError(f"{where}: missing scene header")
            if line.startswith(">"):
                parts = line[1:].split("|")
                if len(parts) not in (3, 4, 5):
                    raise ValueError(f"{where}: expected >verb|label|target[|effects|guard]")
                item = Option(*(parts + ["", ""])[:5], where)
                if (not re.fullmatch(r"[a-z]{2,16}", item.verb) or item.verb in RESERVED
                        or not item.label):
                    raise ValueError(f"{where}: empty label or reserved command {item.verb!r}")
                scene.choices.append(item)
            else:
                detail = line.startswith("*")
                if detail:
                    line = line[1:].strip()
                guard = ""
                if line.startswith("?"):
                    guard, line = line[1:].split("|", 1)
                if not line or "|" in line:
                    raise ValueError(f"{where}: malformed paragraph")
                scene.text.append((detail, guard, line))
    for scene in all_scenes.values():
        if bool(scene.kind) == bool(scene.choices) or not any(not d for d, _, _ in scene.text):
            raise ValueError(f"{scene.source}: bad terminal or missing text ({scene.key})")
        for item in scene.choices:
            if item.target not in all_scenes:
                raise ValueError(f"{item.source}: unknown destination {item.target!r}")
    if sum(s.kind == 2 for s in all_scenes.values()) != 1:
        raise ValueError("The book needs exactly one ending.")
    return all_scenes


def pair(text, effects=False):
    """Split require/forbid or take/release. Reject contradictory rows."""
    on, off = set(), set()
    if text:
        for word in text.split(","):
            if not re.fullmatch((r"[+-]" if effects else r"!?") + r"[a-z][a-z0-9_]*", word):
                raise ValueError(f"Bad flag in {text!r}")
            name = word.lstrip("!+-")
            if name in on | off:
                raise ValueError(f"Repeated flag in {text!r}")
            (off if word.startswith(("!", "-")) else on).add(name)
    return on, off


def strings(s):
    return s.encode("ascii") + b"\0"


def data(name, payload):
    if len(payload) > 50000:
        parts = [payload[i:i+50000] for i in range(0, len(payload), 50000)]
        keys = [f"{name}_{i}" for i in range(len(parts))]
        return ("".join(data(k, part) for k, part in zip(keys, parts))
                + f"fn {name}_bytes() {{ return join({', '.join(keys)}) }}\n")
    chunks = [payload[i:i+32].hex(" ") for i in range(0, len(payload), 32)]
    return ("data " + name + " = " + "\n".join(chunks) + "\n"
            + (f"fn {name}_bytes() {{ return {name} }}\n" if name == "BOOK" else ""))


def table(name, values):
    rows = [" ".join(map(str, values[i:i+14])) for i in range(0, len(values), 14)]
    return "table " + name + ": u64 = " + "\n".join(rows) + "\n"


def compile_story(folder, out):
    scenes = read_story(folder)
    idx = {k: n for n, k in enumerate(scenes, 1)}
    flags = sorted({flag for s in scenes.values() for o in s.choices
                    for part in pair(o.effects, True) for flag in part})
    if len(idx) > 1023 or len(flags) > 52:
        raise ValueError("Story exceeds the single-word state contract")
    masks = {f: 1 << (10 + i) for i, f in enumerate(flags)}

    def bits(names):
        missing = names - masks.keys()
        if missing:
            raise ValueError(f"Flags never assigned: {missing}")
        return sum(masks[x] for x in names)

    guards = {(0, 0): 0}

    def guard(expr):
        k = tuple(bits(p) for p in pair(expr))
        return guards.setdefault(k, len(guards))

    # These rows govern the screen only. E1 routes retain the original order.
    order = {}
    for line, where in rows(folder / "order.txt"):
        scene, digits = line.split()
        if scene not in scenes or scene in order:
            raise ValueError(f"{where}: unknown or repeated scene {scene}")
        perm = [int(i)-1 for i in digits]
        if sorted(perm) != list(range(len(scenes[scene].choices))):
            raise ValueError(f"{where}: each source choice must appear once")
        order[scene] = perm
    display = [0]
    places = [3]
    checks, take, release = [0], [0], [0]
    body, names, kit = bytearray(), bytearray(), bytearray()
    titles, labels = bytearray(4), bytearray(4)
    for s in scenes.values():
        titles.extend(struct.pack("<I", len(body)))
        body.extend(strings(s.title))
        for detail, when, text in s.text:
            body.extend(struct.pack("<H", (guard(when) + 1) | (int(detail) << 15)))
            body.extend(strings(text))
        body.extend(b"\0\0")
        first = len(checks)
        display.extend(first+i for i in order.get(s.key, range(len(s.choices))))
        for o in s.choices:
            add, sub = pair(o.effects, True)
            checks.append(guard(o.when))
            take.append(bits(add) | idx[o.target])
            release.append(bits(sub) | 1023)
            labels.extend(struct.pack("<I", len(names)))
            names.extend(strings(o.verb) + strings(o.label))
        places.append(s.kind | s.act << 2 | s.depth << 4 | first << 16 | len(checks) << 32)

    for line, where in rows(folder / "kit.txt"):
        when, text = line.split("|", 1)
        kit.extend(struct.pack("<H", guard(when) + 1))
        kit.extend(strings(text))
    kit.extend(b"\0\0")
    card_id = guard("onjob")
    words = [s for detail, when, s in scenes["t_lamp"].text if not detail and not when][1:4]
    if len(words) != 3:
        raise ValueError("The red lantern needs its three lines.")
    card = b"".join(strings(s) for s in words)
    if len(guards) >= 32767 or len(checks) >= 65536:
        raise ValueError("Too many guards or choices")
    # Edition is the public spool format revision. Story edits retaining the
    # same numbered routes need not change it.
    constants = {"FIRST_SCENE": idx["t_truck"], "SCENE_LIMIT": len(places),
                 "GUARD_LIMIT": len(guards), "EDGE_LIMIT": len(checks), "EDITION": 101}
    req, ban = zip(*guards)
    source = "".join(f"const {k} = {v}\n" for k, v in constants.items())
    for key, values in (("places", places), ("required", req), ("forbidden", ban),
                        ("display", display), ("guards", checks), ("release_bits", release), ("take_bits", take)):
        source += table(key, values)
    (out / "tables.rows").write_bytes(source.encode())
    text = "".join(data(k, v) for k, v in (
        ("BOOK", body), ("SHELF", titles), ("VERBS", names), ("INDEX", labels), ("KIT", kit), ("CARD", card)))
    text += f"const CARD_GUARD = {card_id}\n"
    (out / "text.hn").write_bytes(text.encode())
    return scenes, masks
