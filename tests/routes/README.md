# Two recorded walks

**Spoilers.** These command files replay two playtests from the title screen through the ending. Each line holds one ASCII command. Both runs finish with `SAVE`, `TALLY` and `QUIT`.

From the repository root on Windows in PowerShell, run

```powershell
Get-Content tests/routes/careful.txt | .\play\earth-return.exe --plain
```

On Linux, run

```sh
chmod +x play/earth-return
./play/earth-return --plain < tests/routes/careful.txt
```

Substitute `quick.txt` for the second walk. Redirect the output to a file to read at your own pace.

| Tape | What to check |
| --- | --- |
| [careful.txt](careful.txt) | 71 decisions, 65 looks, no losses. Take the high path, read the slate and carry the reserve bottle. Check that inspecting a scene leaves its choices intact. |
| [quick.txt](quick.txt) | 58 decisions remain after seven losses and seven retries. Go by the creek, take the lamp and dive without the reserve. The first `rise` belongs to the other path. Expect one rejected command, then a successful `crawl` from the same spot. |

Both walks should show `THE END` once and print a usable resume code. The first tally should read `No losses recorded.` The second should list seven different incidents. Each process should close with `Line closed.` and exit successfully.
