# Field book 06 · A second reading

27 December 2026 UTC. The new brief allows five minutes of grounding from 01:09:05, then fifteen minutes from the first collaboration. The target is [98b4550](https://github.com/KirtusJ/Lattice-in-the-Forest/tree/98b4550973f5ff546fd092e56d5acb8f0ba0e345), verified on main at intake. The supplied independent review archive has SHA-256 c2938d0bf7d4d202191879a16d95915d57ade88f0698f9205348eda3002a2388. Its findings, proposed patch, scripts and routes were evidence for review. We did not run the attached scripts or republish the archive.

## G1 · Claims and scope

Use the same focused review and core digest as [01](01-grounding.md), rechecked locally. The user's new commission is to audit the alert, test the review, polish the existing work, develop a consistent visual identity, and publish the work and record on main. Preserve old E1 saves, single ending, physical clues, terminal-only play and the language boundary. Exercise actual numeric input, delayed consequences, gear on arrival and recovery, command handling, and readable layouts. Seek counterexamples to any claim that order changes preserve saves. No audience response, official classification or certification is assumed.

## Defender evidence

See [the incident record](../SECURITY.md). Events 1116 and 1117 identified the original downloaded ZIP. Defender also flagged the project copy during local inspection. The active alert in the second screenshot agrees with the time of that inspection. Standard remediation removed or quarantined all four recorded items, including two extra copies from our previous checks. On read-back, all four reported successful actions and the threat reported inactive with no execution. [Microsoft's command reference](https://learn.microsoft.com/en-us/windows/security/threat-protection/microsoft-defender-antivirus/command-line-arguments-microsoft-defender-antivirus) informed the targeted scans. Protection remained on. No exclusions, restorations, samples sent to third parties or reassembly of the flagged ZIP.

The old binaries each matched their original hash after a separate build with the pinned toolchain. Defender custom scans of these outputs and the individual originals reported no threats. The application uses stdin, stdout and checked function calls. The launcher fixes the program image, and the game cell's permitted host calls are to its linked functions. No system command dispatch from player input was found. This limited inspection does not audit the entire compiler or operating system. The ZIP has been withdrawn from main, including the old bundler. Earlier descriptions of the download in [05](05-release.md) are historical.

## What reproduced before the new work

An independent Windows run on that rebuilt baseline reproduced the first-choice shortcut at all 28 distinct locker arrivals in plain, color and compact. Sixteen took 17 moves and twelve took 18. Below, each distinct multiple-choice menu gets a single vote. Survival measures only the immediate choice.

| Act | Menus | First survives | Last survives |
| --- | ---: | ---: | ---: |
| Forest | 51 | 36 | 42 |
| Cave | 44 | 42 | 11 |
| Deep | 62 | 52 | 24 |

The four supplied save codes showed late gear updates in every mode. HELP and RESUME both disappeared at the restart prompt. The supplied tower route reached the ending without a loss in all modes. The proposed patch applied cleanly in a dry run. Its changes to the four arrival moments warrant a separate semantic check, because testing the kit against the same flag definition misses an error in the flag itself.

### The 260-byte difference

We measured the level-nine DEFLATE lengths of three individual rebuilt files in memory, without creating an archive. The original build used Python 3.15.3 with zlib-ng reporting 1.3.1.zlib-ng. The reviewer recorded Python 3.13.5 with zlib 1.3.1. A second local implementation, zlib 1.3.2, exactly reproduced the reviewer's three different lengths. See [Python's zlib reference](https://docs.python.org/3/library/zlib.html) and [ZIP documentation](https://docs.python.org/3/library/zipfile.html).

| File | Original | Second implementation | Difference |
| --- | ---: | ---: | ---: |
| Linux | 210,431 | 210,185 | 246 |
| Windows | 211,674 | 211,665 | 9 |
| Canary | 2,817 | 2,812 | 5 |

This accounts for the entire size discrepancy with identical input files. It does not classify the Defender finding. Use per-file digests and reproducible builds for the new edition.
