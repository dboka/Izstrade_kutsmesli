$ErrorActionPreference = 'Stop'
$taskName = 'Izstrade Kutsmesli Hourly Frost Publication'
$runnerPath = Join-Path $PSScriptRoot 'run_publish_hourly.ps1'
$action = New-ScheduledTaskAction -Execute 'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe' -Argument ('-NoProfile -NonInteractive -WindowStyle Hidden -File "' + $runnerPath + '"') -WorkingDirectory (Split-Path -Parent $PSScriptRoot)
$nextRun = (Get-Date).Date.AddHours((Get-Date).Hour).AddMinutes(20)
if ($nextRun -le (Get-Date)) { $nextRun = $nextRun.AddHours(1) }
$trigger = New-ScheduledTaskTrigger -Once -At $nextRun -RepetitionInterval (New-TimeSpan -Hours 1)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -Hidden -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 40)
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Description 'Compute hourly CLIDATA frost, push derived products to Izstrade_kutsmesli thermal-feed and request GitHub Pages deployment. Forecast and satellite acquisition remains four times daily in Actions.' -Force | Out-Null
Get-ScheduledTaskInfo -TaskName $taskName | Select-Object NextRunTime, LastTaskResult
