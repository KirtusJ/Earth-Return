# EARTH RETURN

> You have to put the other L in your sister's name on all three copies. The chief has already pulled the carbon out.

Five days ago Nell went into the cave. At four this afternoon the search became a recovery. All you have to do now is wind up the field wire, fetch the upper phone and stay out of the hole.

**A single-player horror story for the terminal.** For adults. Contains drowning, confinement, grief and graphic bodily injury. All equipment and rescue scenarios are fictional. Never use the game as diving or rescue guidance.

## Play

**[Download the game and controls (ZIP)](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/Earth-Return.zip)** and extract the folder, or get the single file for your system below. Open a terminal in the same folder. The game runs offline.

| System | Download | Run |
| --- | --- | --- |
| Windows x64 | [earth-return.exe](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/earth-return.exe) | `.\earth-return.exe --color` |
| Linux x86-64 | [earth-return](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/earth-return) | `chmod +x earth-return` then `./earth-return --color` |

Use Windows Terminal or another truecolor terminal with a dark background. Try 80 columns by 28 rows. Omit `--color` for plain scrolling text. At 48 columns, use `--compact` on its own. Long scenes will scroll in a short window. All three styles have the same clues.

Press **Enter** or type **START**. Choose a number or type the verb beside it. Nothing moves until you do. One walk to the ending takes 49–93 decisions. There are 100 named losses. You can take back any of them.

| Command | What it does |
| --- | --- |
| LOOK / L | Study a detail without spending a turn. |
| GEAR / I | Check your belongings and what you've learned. |
| CARD | Read the instructions again once you reach the lantern. |
| LOG / J | Review your last ten decisions. |
| BACK / RETRY | Undo a choice or return to the moment before a loss. |
| SAVE | Print a line starting with RESUME. Copy that entire line. |
| RESUME E1-… | Paste a saved line here or at the title screen. |
| TALLY | List the losses witnessed in this session, including earlier walks. |
| COLOR / PLAIN / COMPACT | Change the display in place. |
| RESTART | Go back to the truck. During a walk, answer YES to confirm or press Enter to keep going. |
| HELP / QUIT | Read the field manual or close the game. |

**Keeping your place.** SAVE prints a code that works across both platforms for this edition. QUIT also prints one for an unfinished walk after the first move. Keep the line somewhere safe. There are no automatic save files, and the tally resets when you close the program.

## Inside the program

The [Canary rules](engine/return.rows) decide which actions are possible, apply their consequences and replay a history. [Humboldt](ui/game.hn) handles input and draws the [terminal](ui/art.hn). The [three acts](story/) are editable source. No browser, Python or model is required to play.

To build from source, use Git and 64-bit Python 3.11+ in the repository root. The build tool targets Windows x64 and Linux x86-64. We rebuilt both executables on Windows and tested the Linux game in QEMU.

```text
python tools/build.py
python tests/terminal.py
python tests/limits.py
python tests/ledger.py
python tests/consequences.py
```

The first build fetches pinned Humboldt and Canary checkouts into `.cache`. It checks the Canary module and builds both executables in `play`. To refresh the downloadable archive after rebuilding, run `python tools/bundle.py`. See [notices](play/NOTICE.txt) and [binary hashes](play/SHA256SUMS).

**The following links contain spoilers.** The [tests](tests/) include two recorded walks and an optional sweep of every reachable state. The [field book](acr/) records the external references, Tailorbird OS exchanges, Empress probes, private use of Lattice and adversarial review. [Release findings](acr/05-release.md).
