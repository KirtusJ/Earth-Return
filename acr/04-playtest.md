# Field book 04 · What broke in play

27 December 2026, 00:20–00:39 UTC. Spoilers throughout. This is a working record. Final evidence and scope follow in the release review.

## Putting the book together

At the first three-way join the game ran from the last truck to the forms, with 199 scenes and 88 named losses. [First playable revision](https://github.com/KirtusJ/Lattice-in-the-Forest/commit/282198a). Read the branch joins and ran it as a native player. In private Lattice memory, each scene has a version and the adjacent joins depend on it. A changed scene reopens the relevant joins. The second check uses the full graph of reachable combinations of location and facts. This matters when an exit at the scene level may be unavailable to a particular player.

The forest crew put the tower back on the route as an optional detour. Karst added a crawl past the register and a different way to arrive at the last air space. The final act gained two detours. One follows the needle on the field set, the other asks the player to turn out the light. Prior actions now change particular losses as well as the ways to survive. We checked the red card again after adding the new branches.

At 00:29:54–00:30:38 Taylor took [a challenge to the proposed ending](taylor/03-brief.txt). Relay supplied [the home reply](taylor/inch.reply.txt). [Guest trial and read-back](taylor/03-trial.txt). Raw request SHA-256 af1f8d98df4e630acdcf56119a567cedaebb6ce1bd1a714004a8fc1b1954d653, reply 50954219d0cec5d78278a096cc23b44bd45217724cfb98a10f30b526917db464. The objection stood. We had left Nell being carried. The extra sound after the player lets go is evidence the forest could never supply. Both routes to the carbon copies still end on the same page.

## Faults and counterexamples

* A player could offer the hands the cutters, then use them again. The return crossing now tests both a broken tool and a missing one. GEAR distinguishes the lamp, belt, cylinder and phone as the load changes.
* We treated reprinting a screen and spending a turn as separate operations. The release tests check both the original screen and the replay code after overlays, invalid commands and an aborted restart.
* The terminal test initially split prompts at the end of a help example. It also indexed the restart confirmation incorrectly. Both were test errors. Require the full prompt and compare the screens bracketing the declined restart.
* The 100-loss candidate, Windows 099e23f97252 and Linux afe20e554d08, reached 160,134 logical states, 195,761 transitions and 376 display cases. The Windows test matched all 376 in each display mode. Karst drove a single session through 132 versions of those 100 losses and checked the session ledger after retries and a restart. Relay replayed the same 4,036 commands under a Linux kernel in QEMU. Their two stdout records matched over 2,934,270 bytes, SHA-256 5767729a01396c0411ce5d07cb258657ce12e36345a823964e58edec15c548f2. These data identify this intermediate edition only.
* Two readers played through without consulting LOOK. Both identified the belt at the double and the tape at the truck window as missing cues, particularly after breaking the cutters or acquiring a scar. One also found an unannounced lean over a precipice. The other took a branch that put the thread in the wrist and got a death written for a finger. Reopen those joins before acceptance.

The readers are the AI collaborators named in [the construction record](03-construction.md). Neither automated coverage nor their judgment measures a human player's fear.
