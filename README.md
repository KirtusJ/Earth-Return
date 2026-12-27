# EARTH RETURN

*The chief has already pulled the carbon out. You have to put the other L in your sister's name on all three copies.*

The search has been called off. Before you go home, wind up the field wire and bring the last phone back from the woods.

A single-player work of interactive horror for the terminal. For adults. Includes entrapment, drowning, grief, and graphic bodily injury.

## Play

Download the program for your computer and run it in a terminal. Each game file stands alone. No install, account or network connection. Fiction only. Never use the game as rescue or diving guidance.

| System | File | Command from its folder |
| --- | --- | --- |
| Windows x64 | [earth-return.exe](play/earth-return.exe) | `.\earth-return.exe` |
| Linux x86-64 | [earth-return](play/earth-return) | `chmod +x earth-return` then `./earth-return` |

For the full color illustration, add `--color` in Windows Terminal or another truecolor terminal. The default is plain scrolling text. Use `--compact` on narrow screens. An 80-column terminal with 28 rows gives the text room to breathe.

Type **START**. Choose by number or verb and press Enter. Take as long as you like. There is one true ending.

| Command | What it does |
| --- | --- |
| LOOK / L | Study a detail without spending a turn. |
| GEAR / I | Check your belongings and what you've learned. |
| LOG / J | Read your ten most recent moves. |
| BACK / RETRY | Undo a decision or pick up just before a loss. |
| SAVE | Print a copyable line. Keep it before quitting. |
| RESUME E1-… | Replay a saved route. No save files are written. |
| TALLY | List the losses you found during this session. |
| COLOR / PLAIN / COMPACT | Switch display styles. |
| HELP / QUIT | Show controls or close the game. |

## Inside the program

[Canary](engine/return.rows) selects legal actions, applies consequences and replays a trail. [Humboldt](ui/game.hn) parses commands, draws the [terminal](ui/art.hn), and calls those checked functions. The story is human-readable source. The Python tools pack the book and run tests offline from pinned checkouts. No Python is required to play.

On Windows x64 or Linux x86-64 with Git and 64-bit Python 3.11+, run `python tools/build.py` from this folder. The first build fetches pinned upstream checkouts into .cache. Then run `python tests/explore.py`. See [notices](play/NOTICE.txt) and [binary hashes](play/SHA256SUMS).

The [review and development record](acr/01-grounding.md) and story files contain spoilers. Lattice was used privately to follow dependencies and test branches. You do not need it to run this game.

