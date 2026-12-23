# Inspect a noisy test run

Use the actual project command. These examples assume an npm test script. Prefer an existing runner log if available. Avoid logging secrets. Use a private temporary location and remove only your own capture after review.

## Select the cheapest useful read

For a known small result, read directly. For a large capture run the optional helper relative to this skill. Summary mode passes through up to three short lines within 240 characters and the selected line limit. Larger inputs group repeated diagnostics, prioritize failures over ordinary warnings, and omit redundant tail lines.

- Start with a failing symbol or an exact message using `--find`. Use `--start` for pagination.
- For multiple clues use `--rank checkout timeout --limit 5`. Each distinct case-insensitive literal counts once per line. Earlier lines win ties. This is a preview, so inspect the reported match count. For exhaustive work use individual literal queries and follow every continuation.
- Use `--lines FIRST LAST` for unfiltered context. A clipped line may hide a match, a stack frame, or an exception. Read neighboring ranges together. Avoid rerunning an expensive command just to recover output.

## PowerShell

```powershell
$log = New-TemporaryFile
npm test *> $log.FullName
$testStatus = $LASTEXITCODE
"Test exit code $testStatus | Log $($log.FullName)"
Get-Content -LiteralPath $log.FullName -Tail 15
Select-String -LiteralPath $log.FullName -Pattern 'error|fail|warning' -Context 2,3 | Select-Object -First 8
```

## Bash

```bash
log=$(mktemp) || exit 1
status=0
npm test >"$log" 2>&1 || status=$?
printf 'Test exit code %s | Log %s\n' "$status" "$log"
tail -n 15 "$log"
grep -inE -m 8 -C 2 'error|fail|warning' "$log"
```

These are initial excerpts. Search the same log for other failures and trace details before concluding. If a runner failed to launch, report that separately. When wrapping the command in a script, return the saved test status after inspection. In a new shell, use the actual temporary path since variables may no longer exist.

