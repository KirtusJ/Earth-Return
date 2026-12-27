"""Story regression tests. Spoilers. Run directly against play/ without a build.

These checks use the public interface and particular outcomes we care about.
They do not infer the expected outcome from the current story files.
"""
import re

from terminal import play, flatten


def walk(tape):
    frames = list(map(flatten, play(tape.split())))
    for i, frame in enumerate(frames):
        assert "printed number" not in frame and "valid walk" not in frame, (i,frame)
        if i != len(frames)-1:
            assert "LINE LOST" not in frame and "THE END" not in frame, (i,frame)
    return frames[-1]


def paired(a, b, left, right):
    assert left in a and left not in b, left
    assert right in b and right not in a, right


def choices(frame):
    return re.findall(r"\[\d\] ([a-z]+) ", frame)


def check():
    # The same wire a few yards later. A cut strap should also mean
    # that a subsequent inventory no longer claims the crew has a reel.
    early = "yard of slack you left at the truck"
    assert early in walk("start work peel feed rag")
    assert early not in walk("start work peel wrap rag")
    cut = "start work peel wrap fork slack high edge skirt wire snip lower strap"
    gear = walk(cut+" gear")
    assert "take-up reel" not in gear and "You left slack" in gear

    # Promise versus practical help. Inspect the same final door twice.
    start = "start unwrap play reel peel feed rag study slack high edge loop loose collar"
    debt = " promise prop"
    care = " linen"
    to_hand = (" snip upper answer count stop radio inside slate rope glove away rise"
               " ear unclip left")
    narrow = " extra high shade ring top ease"
    to_nell = " braid rap sound below row turn stage face drift"
    road = " ring tool across lower rest down snip drop strip signal rag test green give"
    meal = " lunch fold"
    common = to_hand+" rag"+narrow+" rag"+to_nell
    promise = start+debt+common+meal+road
    quiet = start+care+common+meal+road
    first, second = walk(promise), walk(quiet)
    assert choices(first) == choices(second) and "ride" in choices(first)
    assert "You promised him a ride" in first and "You promised him a ride" not in second
    assert "ashamed of the mess" in walk(promise+" ride")
    assert "ashamed of the mess" not in walk(quiet+" ride")

    # Eat with Nell or arrive empty-handed. Either can get home.
    hungry = start.replace(" unwrap","")+debt+common
    assert "lunch" not in choices(walk(hungry))
    assert "lunch" in choices(walk(start+debt+common))
    bare = hungry+" water time trust"+road
    paired(first,walk(bare),"wax paper","loose rubber")
    assert "sandwich paper" in walk(start+debt+common+meal+" draw")
    assert "sandwich paper" not in walk(hungry+" water time trust draw")

    # The oilcloth is still in the pack in both runs. Only one carries a
    # handprint. Following that distinction reaches a different final menu.
    before = start+debt+to_hand
    held = walk(before+" rag"+narrow)
    clean = walk(before+" snip"+narrow)
    paired(held,clean,"handprint in the rag","shape of a hand")
    assert "rag" in choices(held) and "feed" in choices(clean)
    scar = before+" snip"+narrow+" feed"+to_nell+meal+road
    assert "break" in choices(first) and "break" not in choices(walk(scar))
    assert "LINE LOST" in walk(scar+" touch")
    for route in (promise, quiet, bare, scar):
        assert "square ear of white tape" in walk(route+" glass")
        final = walk(route+" glass room rise chair give")
        assert "THE END" in final and "second foot come down" in final
    print("PASS wire, gear, promise, lunch, print, scar, four complete returns")


if __name__ == "__main__":
    check()
