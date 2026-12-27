# Editing the three acts

**Spoilers.** [Timber](timber.txt), [Karst](karst.txt) and [Deep](deep.txt) are read in that order. [Kit](kit.txt) supplies the conditional lines for GEAR. Use printable ASCII. One paragraph or record per line. Blank lines and lines starting with `#` are ignored.

```text
@bank|The bank|12
A handrail vanishes under the water.
*The rag catches on a burr.
?lamp|The lamp throws a narrow stripe across the pool.
*?lamp,!wet|The glass is still dry.
>cross|Take the rail|landing|+wet
>shine|Lower the lamp|window|-lamp|lamp
>wait|Wait for the ripple to pass|stairs||!lamp
```

This fragment illustrates the notation. It is outside the playable story.

- A header gives an ID, title and metres below the surface. Zero shows SURFACE. Add `|loss` or `|end` for a terminal. Only one scene can end the story successfully.
- Plain lines appear on arrival. A leading star gives a LOOK detail. A question mark and conditions limit a line to particular visits.
- A choice has a verb, visible label, destination, optional changes and optional conditions. All comma-separated conditions must hold before the move. A bare name requires a fact. An exclamation mark forbids it. Plus sets a fact and minus clears it. Only visible choices get numbers.
- A kit line has conditions, a vertical bar and the text to show. The lantern CARD comes from the three instructions in `t_lamp`.
- [order.txt](order.txt) can change the printed order. Each sequence lists all physical choice rows in the scene, numbered from one before applying conditions. A sequence of `312` shows row three first when eligible. Consecutive printed numbers skip hidden rows.
- E1 stores the ordinal among eligible choices in **source order**. Canary maps printed positions back to those stable slots. Keep existing rows in place. Recheck [the action graph](../tests/agency.py) before publishing.

After editing, rebuild and run the [checks](../tests/). Check both sides of each changed arrival with and without LOOK. A later line can contradict an earlier choice even when the state machine is correct.
