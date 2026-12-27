"""Measure blind positional play with unlimited RETRY, using only terminal text.

Try all buttons in ascending order for first and descending order for last.
For second, start at two, count up and wrap to one, as in the review.
Forget failed buttons on moving on.
This deliberately knows nothing about scenes, gear or the meaning of verbs.
"""
import re
import subprocess

from terminal import BIN, ESC


def trial(preference, mode):
    with subprocess.Popen([BIN, "--" + mode], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as proc:
        def send(command):
            proc.stdin.write((command + "\n").encode())
            proc.stdin.flush()

        def screen():
            buf = bytearray()
            while not (buf.endswith(b"> ") and
                       ESC.sub("", buf.decode("ascii")).endswith(" > ")):
                chunk = proc.stdout.read(1)
                assert chunk and len(buf) < 32768
                buf.extend(chunk)
            return ESC.sub("", buf.decode("ascii"))

        screen()
        send("start")
        failed = set()
        kept = deaths = 0
        view = screen()
        while kept + deaths < 300:
            if "THE END" in view:
                send("quit")
                assert proc.wait(timeout=5) == 0
                return kept, deaths
            keys = re.findall(r"\[(\d+)\] ", view)
            if preference == "last":
                keys.reverse()
            elif preference == "second" and len(keys) > 1:
                keys.append(keys.pop(0))
            key = next(k for k in keys if k not in failed)
            send(key)
            result = screen()
            if "LINE LOST" in result:
                failed.add(key)
                deaths += 1
                send("retry")
                view = screen()
            else:
                failed.clear()
                kept += 1
                view = result
        proc.kill()
        raise AssertionError("did not finish")


if __name__ == "__main__":
    for preference in ("first", "second", "last"):
        runs = [trial(preference, mode) for mode in ("plain", "compact", "color")]
        assert len(set(runs)) == 1
        print(preference, runs[0][0], "retained", runs[0][1], "losses")
