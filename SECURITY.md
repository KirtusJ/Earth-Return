# Windows distribution suspended · 27 December 2026 UTC

**Do not run or restore either withdrawn download.** Microsoft Defender flagged the first edition ZIP and later the second edition Windows executable. Keep protection enabled, leave flagged files blocked and follow the recommended actions in [Windows Security](https://support.microsoft.com/en-us/windows/security/windows-security/protection-history-in-the-windows-security-app). Do not add an exclusion. Earlier release notes and scan results are historical. Old commits, caches and local checkouts may still contain these files.

| Withdrawn file | Defender detection | SHA-256 of the published artifact |
| --- | --- | --- |
| First edition `Earth-Return.zip` | `Trojan:Script/Wacatac.H!ml` | `c69a3433d16135a35630a2c430074a989f906cf495b52c565d2973415d0abca2` |
| Second edition `earth-return.exe` | `Trojan:Win32/Sabsik.FL.A!ml` | `c046dfb8c1bcb8e18d16a770ee471fd8f4290142661da0bb19b384f7008a7bb0` |

## What we know

- **00:55 UTC** · Defender flagged the ZIP on download, then flagged three local copies. The alerts identify the container. They do not name a member. All six members of the historical release match the individual files in its source revision. We could not independently hash the removed download.
- **04:12 UTC** · Defender flagged the second edition Windows program. Event 2050 records an automatic upload to Microsoft for analysis. The uploaded SHA-256 matches the published 543,744-byte EXE exactly. This is a different file from the first edition Windows program. The new detection supersedes our earlier clean local scan.
- Both sets of alerts report FastPath under intelligence version 1.467.186.0. Each began just after a cloud intelligence update. The logs do not establish which feature caused either decision or whether the decisions are related.

The initial investigation found both detection records inactive after successful actions on the reporting computer. Defender did not report execution for those detections. Other devices need their own checks. The Windows programs were unsigned. Reproducible builds establish provenance, and automatic submission establishes sample transfer. **Neither is a safety verdict. Both findings remain open.**

The Linux program and Canary module remain available. No clearance of those artifacts is implied. This notice takes precedence over earlier playtest instructions and publication receipts.

[Microsoft Defender event reference](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus) · [Microsoft Security Intelligence analysis portal](https://www.microsoft.com/en-us/wdsi/filesubmission)

When reporting a detection, include the filename, edition, detection name and security intelligence version. Keep local paths, usernames and raw diagnostic logs private.
