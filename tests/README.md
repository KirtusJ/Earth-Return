# Checking Earth Return

[Windows distribution and Windows playtests are suspended.](../SECURITY.md) Run in the repository root on Linux x86-64. The commands use Python's standard library and Git. Leave Python assertions enabled. Run `python tools/build.py` before the graph and module checks. For direct tests, keep the distributed files in `play/`. A build creates temporary files under `build/`. The two files in [routes](routes/) work directly with the packaged program.

| Command | Coverage |
| --- | --- |
| `python tests/release.py` | Verify the checksum file, both current artifact hashes and each input digest, then replay the [17 recorded interface tests](../acr/platforms.json) locally. Does not require a build. This test targets the exact distributed revision. |
| `python tests/consequences.py` | Check paired walks against hand-selected consequences. The first loop of wire, cut strap, lunch, promise, oilcloth, injury and four complete returns are covered. Does not require a build. |
| `python tests/agency.py` | Compare the ordered action graph against the first edition. Play the first, second and last choice policies from every cave entry in all three modes. |
| `python tests/retries.py` | Drive the executable from the prompts alone. Prefer the first, second or last number, then retry untried buttons. Count the cost of each blind walk. |
| `python tests/gear.py` | Test the four corrected arrival inventories against hand-written expectations, including fresh resumes and recovery. |
| `python tests/pages.py` | Test LOG and TALLY pages, rewind, loss order and deduplication using original E1 codes. |
| `python tests/explore.py` | Independently parse the three acts. Walk all reachable combinations of scene and facts. Save a witness for each in `build/cases.bin` and have [kernel.hn](kernel.hn) compare every transition to the linked Canary functions. |
| `python tests/terminal.py` | Includes the previous check. Drive the packaged program through stdin, compare the available text and choices in all three modes, then reach each loss text and the one ending by typing verbs from the truck. Test refusals, resuming, invalid input, undo and restart. |
| `python tests/terminal.py --all-states` | Add a longer sweep. Resume one legal history for every reachable state in plain mode, check the screen and gear, send an invalid command, and verify that SAVE still gives the same route. Runs up to four terminal sessions concurrently. |
| `python tests/edges.py` | After explore.py, send every legal printed number from one witness per state. Check the arrival, the E1 trail and BACK or RETRY where applicable. |
| `python tests/limits.py` | Use the current `cases.bin` after explore.py or terminal.py. Exercise the shortest and longest winning and losing histories by number. Check the journal, save in one process, restore in a new one and reject extra steps beyond the ending, bad checks and oversized codes. |
| `python tests/ledger.py` | Play every loss text twice in one sitting. Alternate numbers, verbs and pasted full labels. Win, start over and check the cumulative tally throughout. Use `--emit build/ledger.in` to export commands or `--check build/ledger.out` to validate plain redirected output from the same edition. |

## Counting and limits

A **scene** is an authored location or event. A **state** is a scene and the set of facts true on arrival. A **display case** combines the scene, its visible paragraphs, its LOOK text and its active choice records. A **loss text** is a named loss with its applicable paragraphs. The tally counts a loss once even if a later visit changes its text.

The forward graph excludes menus, retries, backtracking, arbitrary input strings and restored histories. It must have no cycles. The explorer counts histories by adding incoming counts at each state, then checks in reverse order that every live state can still reach the sole ending. Histories can share most of their text. A playthrough of every history is neither required for state coverage nor claimed.

The editor and the running program can agree about a wrong line of prose. The [field book](../acr/04-playtest.md) records examples found while reading complete walks and testing one changed decision at a time. The [release review](../acr/07-second-edition.md) gives the scope of the checks on each platform.
