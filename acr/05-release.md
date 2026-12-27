# Field book 05 · Release review

**Spoilers, including the ending.** Focused review of the four claims in [01](01-grounding.md). Retain the opening scope and authority. All times UTC on 27 December 2026. Evidence from [harness tests](02-harnesses.md), [first construction](03-construction.md) and [intermediate builds](04-playtest.md) is dated to those activities. Recheck the shipping candidate separately.

## 00:39–00:46 · Corrections

* At the return siphon a player carrying no useful tool or spare light could face two choices without knowing what either woman held. Both hands and the belt are now in the body. LOOK adds a difference in how the material gives under pressure.
* At the window the last fold of white tape is now visible before giving Holt room, even if the player never learned a splice. Holding on is still a terrible temptation. The decoy choice now declares that you lean over the lip. A thread caught in an old wound produces the wrist version of the death.
* The crew compared routes that differed by one early decision. An old gear line still listed the reel when the player had cut its strap. It now lists the helmet and cutters. The note about slack now says what you did, since the wire you meet later may be pulling regardless.
* The first yard of slack could be taken up without an acknowledgement. At 00:43:50–00:45:11 we took this back through Taylor. [Brief](taylor/04-brief.txt), [home response](taylor/yard.reply.txt), [guest display and read-back](taylor/04-trial.txt). The new line puts the same loose yard on the far side of a tree. A worker could be mistaken about its length. Leave time for doubt. Only the player who let out that yard and used the rag sees it. Request SHA-256 e334934813b3e6176b1e7b906346f19f7cc9a9d3d6a949d7576d9f77ab3935cf. Reply 11f3bd29af6a37ef34f66914046d434a724d91c6e6846bfc93975e8868c71abd.
* Issued OFF in the disposable guest after reading the fourth note back. QEMU and its wrapper exited with status 0. The two monitoring threads reported exceptions during teardown after all four read-backs. The guest had no direct access to physical disks. The local relay ended with the guest.

## Release artifacts

These checks apply to the following [programs and checked module](../play/SHA256SUMS). The set of legal moves and their destinations stayed the same after 3df7bcd. One label changed to make the risk explicit. The new conditional sentence does change the compiled guard table. The new build was checked again.

| Artifact | SHA-256 |
| --- | --- |
| Windows x64 | 49607829884f68daf79a4961e1eb52af2b06ff79ec6510a9a4ea6ff199ba2e42 |
| Linux x86-64 | cd13eddd3ef3e73768761f2a4e1f643314bbb3c9f9c7c5459f496c7092be327a |
| Canary | f71a3c6aa0305140b3a236932422c39f26bba9cd22298dba3d54cbc26f6de08a |

### Evidence for checking

1. **Terminal.** A real process reads lines from stdin and responds to the terminal. [Recorded walks](../tests/routes/) exercise both a 71-decision first pass and a shorter route after seven losses. On Windows, the two walks also ran through ConPTY in plain, color and compact modes. The terminal can show every essential cue with no escapes. The tallest plain scene used 25 rows including spacing, color 24, compact 32. Long journals, save codes and a full incident list may scroll.
2. **Language boundary.** [return.rows](../engine/return.rows) and the generated immutable tables are the rules. The pinned checker accepted all seven functions and reported termination for each. [terminal.hn](../tools/terminal.hn) runs a Humboldt cell with access to the linked functions. [game.hn](../ui/game.hn) retains the history, screen preferences and incident list. It asks Canary to evaluate every route. The Python packer produces data at build time. A separate Python parser and a [Humboldt comparison program](../tests/kernel.hn) checked the module against all reachable states and transitions. This establishes agreement on this book. Termination by itself would not establish story correctness.
3. **Branches.** 227 authored scenes include 126 live scenes, 100 distinct losses and one successful terminal. All 333 action rows and all paragraphs occur. 39 facts give 160,134 reachable states and 195,761 permitted transitions. The independent walk found no identical immediate successors from the same state, cycles, or live states with no way to win. Losses occur after 4–89 forward choices. Winning takes 49–93. The [limit tests](../tests/limits.py) played all four extremes in all three modes and imported each save into a new process. The 133 possible loss texts include context changes within 100 incidents. All 100 titles are distinct. Their unconditional body paragraphs also distinguish all 100. No claim of a unique paragraph for every sequence of earlier moves.
4. **Construction.** Four live Taylor requests used the same loopback process described in 03, with Relay as the home model. Empress contributed the red light, with the reliability limit in 02. The private Lattice book flagged ten affected joins after the late edits, then two more after the slack line. We checked those changes against their arrivals. On the expanded graph, a second Lattice reachability and reverse-propagation pass found exactly 66,752 losing states with no path to the ending. Every other state can reach it. Multiple combinations of facts arrive at the same ending. No Lattice workspace, graph dump or guest image ships.

### Editorial finding

The strongest delayed consequence belongs to the rag. It can preserve a wrist, affect the reserve choice and give the player a way to pass the barb later. Taking the sandwich makes the paper available under the hill. Promising a ride changes what the dispatcher and the passenger say without becoming a required password. The choice at the forms can change who takes the pencil first. Both readings leave the last step to Nell.

Some decisions converge quickly. For example, easing the wire again can leave the same equipment and tension regardless of the first yard. The opening already distinguishes those histories. We judge the slow shift from routine work to physical impossibility, the tightening spaces and the return to the forms to answer the creative brief. Fear and satisfaction remain judgments. These playtests involved AI collaborators and automated checks. There was no independent human audience test.

## 00:46–00:50 · G5 checking and judgment

The [long Windows sweep](terminal-check.txt) completed with exit 0. In 508 processes the harness supplied 652,807 input lines and compared 165,271 frames, including a visit to each of the 160,134 logical states. Some input lines deliberately followed QUIT to check that the program stopped. State coverage used one valid history per state in plain mode. The 378 distinct combinations of prose, details and legal choices were checked separately in every display mode. Each live state had a working continuation. No assertion about testing every possible input or every possible history follows from this.

The [platform record](platforms.json) contains the output digests and sizes from 17 paired redirected runs. Windows and a Debian x86-64 kernel in disconnected QEMU matched across 3,463,539 bytes per platform. This includes two full [player tapes](../tests/routes/) in all three modes and one 4,086-command incident run. All 133 loss texts were visited twice, with 136 checks of TALLY. All 100 incidents survived a win and restart. The Windows instance and recovered Linux transcript both passed [the ledger checker](../tests/ledger.py). A separate Linux serial session echoed all 19 commands, accepted a Windows save and reached the same ending. The serial harness was corrected to wait for the complete prompt before this run.

The lead read back the submitted source, routes, home replies, results and digests, matched both sets of platform observations to the summary and repeated the [fixed revision checks](../tests/release.py). The [paired walks](../tests/consequences.py) also reached the same ending after changing the promise, the lunch or the wrist injury. These checks support claims 1–4 within the opening scope. The artistic judgment remains subjective. Linux execution was tested in a VM. Clean builds were performed on Windows.

## G6 findings and release

The user commissioned a working native horror game and publication on main in this repository. The game runs in its own terminal interface, offline, with one successful ending. [44e857a](https://github.com/KirtusJ/Lattice-in-the-Forest/commit/44e857afdbf999e759f09100d9a81f022191de9c) delivered the exact game above. A fresh clone ran the seven-loss route before building. The default build fetched the pins, regenerated all three binaries without a diff, and passed the terminal, limit and ledger checks. Both direct download links returned matching binaries.

The final delivery adds the records, portable checks, player notes and a [ZIP](../play/Earth-Return.zip) containing the same two native programs, module, notices, hashes and controls. Its SHA-256 is c69a3433d16135a35630a2c430074a989f906cf495b52c565d2973415d0abca2. Verified all six entries and the Linux executable bit. Ran both color tapes from the extracted folder and compared them to the recorded outputs. The program created no files there. Source, test evidence and the playable edition are admitted for publication under the original commission.

Limits for players include manual save codes, an in-session tally and scrolling in small windows. The story is a work of fiction. No claim of safe diving practice, formal content rating, protocol certification or human response is made.

### Publication receipt · 00:51 UTC

Pushed the portable distribution to the commissioned main branch at [4386d3b](https://github.com/KirtusJ/Lattice-in-the-Forest/commit/4386d3b64c01d264b1f97b7e427d2c4876c7e702). The remote ref and a separate new clone both returned 4386d3b64c01d264b1f97b7e427d2c4876c7e702. In that clone, the release comparison reproduced all 17 recorded cases and 3,463,539 bytes, the four paired returns passed and rebuilding the ZIP left the checkout clean.

The [player download](https://github.com/KirtusJ/Lattice-in-the-Forest/raw/refs/heads/main/play/Earth-Return.zip) returned HTTP 200 and 427,471 bytes matching the digest above. Both recorded walks reached the ending in all three modes using the Windows program extracted from that download. All six output digests matched the platform record. Reading the submitted notes and direct test evidence closes the assigned work. The private Lattice baseline was locked against the checked distribution. This receipt changes the review record only.
