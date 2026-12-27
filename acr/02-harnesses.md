# Field book 02 · What can actually run?

Lab observations before the collaboration clock, 27 December 2026 UTC. This supplements [the grounding record](01-grounding.md).

## 00:05–00:09 · Native boundary

The pinned Windows Humboldt bootstrap SHA-256 is `05aeed9d3b72d90c73aeddfd677cf3e65db0643dcdb33613cab6ffabb36ac270`. Building the rows command via the two steps in Canary's tools/dev/build.sh, with the extra =windows archive argument in the second step, produced `81d773005b8f7eb72d7db0a27aa603079e61eef8f84b85c097353261db3aa646`.

A scratch Canary function added two numbers. Another read a checked byte from a buffer and accumulated it. The checker accepted them. Linking with canary humboldt, the run and serve commands returned 3 and 98 as expected. The first direct call from a replacement command failed. The working probe kept the standard Humboldt cell separation, using the command's embedded page slot for the checked program, sending an initial frame and keeping state between lines. It returned 4, 8, 12, 16 and terminated at the designated exit line, ignoring the extra piped line. This was a harness test with no story or game logic.

[Microsoft console modes](https://learn.microsoft.com/en-us/windows/console/setconsolemode) and the [terminal sequence examples](https://learn.microsoft.com/en-us/windows/console/console-virtual-terminal-sequences) point to a portability issue. Upstream Windows Humboldt changes the output code page but does not turn on VT processing. Give the player an escape-free mode. Do not use color as the only cue.

## 00:05–00:10 · Guest and collaborators

Rebuilt the pinned Tailorbird kernel and hall with the file order in their make scripts. Added tests/console/start and a local home endpoint on the model network to the test image manifest. Built via Humboldt on Windows. Digests below identify the experimental build only.

| Component | SHA-256 |
| --- | --- |
| Kernel | 048fe9b6470fa587f7b843494c1bd58f592589b835e347283ee30d1edad8a11a |
| Hall | 3fe4bf758d3fe7e51af6fc8439a8b70840cee568b2621796d2d036f572f41522 |
| Console image | 06bbcc994db2dcfca4e933de44158137e3b20a6581bd544b01e2e3e43b0a861b |

The first QEMU boot landed in the UEFI shell. Ended that instance and gave the virtio disk explicit boot priority. The next disposable guest on q35 with two virtual CPUs, 1 GiB and a snapshot reported console ready after 2656 ms of guest time. The local relay pauses the VM during a handoff and returns the resulting text over the streaming interface. There is no model bundled into this disk. Readiness alone is no evidence of collaboration.

Empress controls used the upstream tests/golden.py implementation, NumPy float64, greedy argmax up to EOS or 16 tokens. The apprentice digest begins 575ee69238f3. The reader digest begins 8f8bf2bc7c92. With a single line saying the lantern is red, the reader cited nonexistent E2 when asked the identical claim. It gave malformed replies for a blue lantern and a wet rope. Reject this model as a judge. Keep the red light prompt as a creative input.

## 00:10 · Consequences of a new source

[US Forest Service, Tongass karst](https://www.fs.usda.gov/media/199121#page=10) describes streams disappearing underground and emerging far away. [European Cave Rescue Association, communications catalogue](https://caverescue.eu/wp-content/uploads/2023/04/ECRA-Communications-Catalogue-1.50.pdf#page=7) lists earth-return telephones. The difference between an electrical path and a tactile guide matters.

In the private Lattice working graph, I pinned the first nine notes, revised the visibility input in light of the communications reference and checked that both the pacing test and its reviewer were flagged downstream. Rewrote the affected judgments and checked the updated dependency path with the new baseline locked. The same methods will be applied to story assumptions. No game text comes from Lattice.


## 00:11–00:12 · Try to break the harness

Ran both upstream Lattice backend QA suites through the Windows adapter and the workspace unit suite. All 13 backend tests and 7 workspace tests passed. That covers the imported subset, not the Linux release, the UI or the game. The native console probe survived 4,096 piped commands, an unterminated final line, empty input, and a line longer than 64 KiB. A separate Windows pseudo-terminal trial via pywinpty 3.1.2 and pyte 0.8.2 showed the expected prompt output, echoed input and exit code 0. The raw terminal can return a carriage return before newline. Normalize it before matching a command.

G1 is bounded to the checks in these two records. Active limitations include the absence of a D volume, an experimental model that failed controls, no external human playtester, and an untried live guest round trip. Check actual collaboration and product behavior at G5. No preflight probe counts as a playthrough.
