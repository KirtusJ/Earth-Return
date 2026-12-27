![EARTH RETURN. A line worker crouches beneath a red lantern where the spruce roots part over a slit in the limestone.](brand/earth-return.png)

# Earth Return

**Second edition** · Interactive survival horror · One player · Windows x64 and Linux x86-64

> You have to put the other L in your sister's name on all three copies. The chief has already pulled the carbon out.

Nell went into the cave five days ago. The search is over. Your last job is to reel in the wire through the woods and collect the field phone at the cave mouth.

There's only one wire. The earth carries the other half of the call.

## Play

**Distribution notice.** The first edition ZIP was withdrawn after a Microsoft Defender detection. Leave any flagged copy blocked. The finding remains unresolved. Read the [incident and build notes](SECURITY.md) before running the game.

Choose the second edition program for your system. Each file runs offline in a terminal. No installation, network connection, browser or language runtime is needed.

| Program | Run from the download folder |
| --- | --- |
| [Windows x64](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/earth-return.exe) | `.\earth-return.exe --color` |
| [Linux x86-64](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/earth-return) | `chmod +x earth-return` then `./earth-return --color` |

[SHA-256 checksums](play/SHA256SUMS) · [Plain text manual](play/README.txt) · [Credits and licenses](play/NOTICE.txt)

Use a dark truecolor terminal such as Windows Terminal. Try 80 columns and 28 rows. Omit `--color` for plain scrolling text, or use `--compact` on its own at 48 columns. Long passages can scroll. Every clue is available in all three modes.

Press **Enter** to start. Type a printed number or the verb beside it, then press Enter again. Nothing moves until you do. Try **LOOK** before you leave the truck.

**For adults.** Contains confinement, drowning, grief, injury and graphic body horror. The diving and rescue scenes are fiction.

## Field manual

| Command | Use |
| --- | --- |
| LOOK / L | Notice a detail without spending a turn. |
| GEAR / I | Check what you carry and what you have learned. |
| CARD | Read the three instructions again after reaching the lantern. |
| LOG / J | Read your last ten moves. Use LOG 2 for the previous ten. |
| BACK / RETRY | Undo a choice or return to the moment before a loss. |
| SAVE | Print a line starting with RESUME. Copy the **entire line**, even if it wraps. |
| RESUME E1-… | Paste your saved line at the title screen or during play. |
| TALLY | List this session's losses. TALLY 1, TALLY 2 and so on show ten at a time. |
| COLOR / PLAIN / COMPACT | Switch the display in place. |
| RESTART | YES begins again. Enter cancels. HELP and RESUME work here too. |
| HELP / CREDITS / QUIT | Show the manual, read the credits or close the game. |

There is **one ending**. Getting there takes 49–93 decisions. Each of the 100 named losses lets you retry. The tally survives a restart but resets when you close the program. QUIT prints a code for an unfinished walk after your first move. There are no automatic save files.

**First edition saves still work.** Choice numbers have moved. Use the printed menu on the current screen. The digits in your E1 code still follow the original order.

## Inside the field set

[Canary](engine/return.rows) checks which moves exist, translates the visible menu to stable save slots and applies every consequence. [Humboldt](ui/game.hn) handles input, the journal and the [terminal artwork](ui/art.hn). Python packs the editable source and runs tests.

With Git and 64-bit Python 3.11+ in the repository root, run `python tools/build.py`. The first build fetches pinned compiler sources into `.cache`, checks the module and writes both programs to `play/`. We built on Windows and exercised the Linux program in QEMU.

[Edition history](CHANGELOG.md) · [Visual and writing guide](brand/) · [Project catalog](CATALOG.md)

**Spoilers** · [Story source](story/) · [Reproducible playtests](tests/) · [Adversarial review and development record](acr/)
