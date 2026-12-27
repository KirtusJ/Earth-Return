# Field book 07 · The inch between two hands

**Spoilers through the ending.** [Intake and control](06-review-intake.md) · [Reproduction instructions](../tests/) · [Current artifacts](../play/SHA256SUMS)

27 December 2026 UTC. Five minutes of grounding began at 01:09:05. The second collaboration opened at 01:14:05 with a 01:29:05 cutoff. Focused review continued from G1 in entry 06. The commissioned publication target is main. Keep the original ZIP withdrawn.

## Construction and challenge

The [cover](../brand/) sets a test for the prose. Can the player feel the pull on that wire in their own hands? Timber gave the chief three short orders and made the old man's request for a ride specific. He knows about the passenger door. The answer comes back in the worst possible place. The lantern now hangs in the sag of the wire, right over the split. Relay carried the wire, a point of red glass and the narrowing slot into the terminal. We repeated the original Empress apprentice light study and got the same red lanterns. All required information survives in plain text.

Karst traded an image of the hill grinding its teeth for the last visible daylight narrowing to the width of the wire. The smell of coffee still tempts you off the path. Each pause in the draught now costs an inch of headroom. Both equipment routes give a readable warning. In Deep, we checked the positions of the hose, face and spare lamp. The player can see the groove without LOOK. The extra detail tells them what fits.

For Nell, the [fifth Taylor brief](taylor/05-brief.txt) asked for a line of family talk and an independent objection. Relay answered the home request through Tailorbird OS. The [guest readback](taylor/05-trial.txt) and [reply](taylor/second.reply.txt) preserve that distinction. Nell asks you to let go for a second. The lamp shows through between your palms. It gives her a test she can conduct herself. We kept the ordinary last sentence and the two heels of bread. No second ending.

We reopened the private Lattice baseline, marked changed arrivals and their dependencies, then checked connectivity both ways against the rebuilt state data. No Lattice output is part of the game. Content review and game tests remain separate. Agreement about the graph alone missed the four late inventory changes in the first edition.

## G5 · Checking and judgment

A random shuffle would change the buttons on a retry. Reordering source rows would quietly corrupt old E1 trails. Instead [the display order](../story/order.txt) is fixed per scene. Canary resolves an eligible displayed button to its original eligible slot. Commands, replay and undo then share the same transition. An independent traversal hashed the rooted graph in original action order, including scene IDs, terminal kinds, verbs and destination indices. Both editions produced `1e6f47b2d30979e0ba24d31933910eaec7721806f743cb02f967721939b636d0`. This measures action identity through each prefix. Text and gear can change.

| Distinct menus | First survives | Second survives | Last survives |
| --- | ---: | ---: | ---: |
| Forest | 39/51 | 40/51 | 39/51 |
| Cave | 28/44 | 27/44 | 28/44 |
| Deep | 37/62 | 40/62 | 37/62 |

Immediate survival gives each distinct menu one vote. It says little about later consequences. [Fixed policies](../tests/agency.py) choosing first, second where available, or last crossed **zero of 28** cave entrances in each mode without retry. At the reviewer's checkpoint the second press of 1 leads to The staff room. Three deliberately different routes across all 28 entrances, three modes and two input methods yielded 504 successful crossings with unchanged arrival codes. The supplied tower walk still finished with an empty tally in all three modes.

**Blind retries still work.** [The prompt-only test](../tests/retries.py) tries unused buttons after a loss, forgetting failed keys after each success. The first measurement tried button one immediately after a failed two. The reviewer actually advanced to three where available and wrapped round to one last. We corrected the test, reproduced all three old totals and used the same priorities on the public download. Each pair below gives retained moves and losses, identical in all three display modes.

| Priority with RETRY | First edition | Second edition |
| --- | ---: | ---: |
| First, ascending | 64 / 11 | 64 / 18 |
| Second, ascending then wrap | 61 / 26 | 66 / 23 |
| Last, descending | 72 / 44 | 74 / 35 |

The spread between extremes narrowed from 33 losses to 17. We keep recovery immediate. Someone willing to enumerate buttons can always finish.

- Applied the reviewed arrival changes for cutters, bread, fingertip and lamp. Hand-written expectations checked 126 inventories and 63 fresh restores. Separate paired walks and 4-, 49-, 89- and 93-move boundary tests passed.
- HELP and RESUME now cancel the restart question and dispatch once. LOG and TALLY gained pages. An interim invalid TALLY request invented page 99. We corrected the parser and retested malformed requests, the complete list and page boundaries.
- The [Windows sweep](terminal-check.txt) checked 165,271 frames and one witness per 160,134 reachable states. All 378 display cases passed in each mode. All 66,752 states without a way to the ending are already losses. The [numbered sweep](edge-check.txt) exercised 195,761 transitions, 118,849 BACK operations, 68,272 recoveries and 8,640 arrivals at the ending.
- [Platform receipt](platforms.json) covers 145 first edition E1 checkpoints, with reordered menus on 43 visits. Windows and disconnected x86-64 Linux in QEMU matched across 17 redirected tests and 3,476,335 output bytes per platform. Both incident transcripts passed 4,086 commands, all 133 loss texts twice, 136 tally checks and all 100 names retained. Windows ConPTY checks covered 672 prompts across two walks. Compact mode can scroll at 48 by 24.

## G6 · Release finding

**Pass for the revised game within the tested scope. Distribution alert open.** The [catalog](../CATALOG.md), [edition notes](../CHANGELOG.md), [field manual](../play/README.txt), source, tests and individual native builds belong together. The archive described in entry 05 is historical. Read [the incident record](../SECURITY.md) for the antivirus evidence and limits. No vendor verdict or code signature. No claim to have exercised every possible history, measured unfamiliar players' reactions or established universal terminal compatibility.

### Readback from main

Published [4e2b755](https://github.com/KirtusJ/Lattice-in-the-Forest/commit/4e2b755409aeeb750942715f96ec613849f63b76) at 01:26 UTC. A fresh shallow clone and the remote ref agreed. The Linux executable had mode 100755. The clone passed the 17 recorded tests, rebuilt both programs and the module from the pinned dependencies without a tracked difference, then passed the tests again.

The two public program links and the module returned HTTP 200. All three SHA-256 values agreed with the clone and manifest. Defender reported no threats in those individual downloads. The Windows file was unsigned. The downloaded Windows program reproduced all 17 recorded outputs with exact input hashes. A further local status read showed all four previous Defender actions succeeded, with no active detection or execution reported for the original threat. The [incident notice](../SECURITY.md) still applies.

The final record and test changes correct the tie-breaking convention above and check the manifest and input digests directly. They leave the published programs, art and manuscript unchanged. The private baseline was locked against these public artifacts.
