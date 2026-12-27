# Links this repo into ~/.claude. Safe to run again (e.g. after moving the repo).
# An existing real (unlinked) skill folder is moved to ~/.claude/backups first.
$ErrorActionPreference = 'Stop'
$claude = Join-Path $env:USERPROFILE '.claude'
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
New-Item -ItemType Directory -Force "$claude\skills", "$claude\agents", "$claude\backups" | Out-Null

# Skill folder: junction (needs no admin rights)
$link = "$claude\skills\cruel-feedback"
$item = Get-Item $link -Force -ErrorAction SilentlyContinue
if ($item) {
    if ($item.LinkType) { $item.Delete() }  # removes the link only, never its target
    else { Move-Item $link "$claude\backups\cruel-feedback-$stamp" }
}
New-Item -ItemType Junction -Path $link -Target "$PSScriptRoot\skills\cruel-feedback" | Out-Null

# Agent file: copied, because file symlinks need admin rights or developer mode
$agent = "$claude\agents\cruel-reviewer.md"
if (Test-Path $agent) { Copy-Item $agent "$claude\backups\cruel-reviewer-$stamp.md" }
Copy-Item "$PSScriptRoot\agents\cruel-reviewer.md" $agent -Force

Write-Host 'Installed. Restart Claude Code so the cruel-reviewer agent is reloaded.'
