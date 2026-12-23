# Inspect a noisy test run

Use the actual project command. These examples assume an npm test script. Prefer an existing runner log if available. Avoid logging secrets. Use a private temporary location and remove only your own capture after review.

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

