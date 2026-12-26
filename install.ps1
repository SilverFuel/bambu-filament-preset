<#
.SYNOPSIS
Install the bambu-filament-preset skill on Windows for Claude, ChatGPT/Codex, and Gemini.

.EXAMPLE
irm https://raw.githubusercontent.com/SilverFuel/bambu-filament-preset/main/install.ps1 | iex

.EXAMPLE
.\install.ps1 -All
.\install.ps1 -Claude -Gemini
.\install.ps1 -Bundle
#>
[CmdletBinding()]
param(
    [switch]$All,
    [switch]$Claude,
    [switch]$Codex,
    [switch]$ChatGPT,
    [switch]$Gemini,
    [switch]$Antigravity,
    [switch]$Agents,
    [switch]$Bundle,
    [switch]$Help
)

$ErrorActionPreference = "Stop"
$Repo = "SilverFuel/bambu-filament-preset"
$SkillName = "bambu-filament-preset"

if ($Help) {
    Write-Host @"
Install the bambu-filament-preset skill on Windows for Claude, ChatGPT/Codex, and Gemini.

Usage:
  .\install.ps1 [options]

Options:
  -All          Install for Claude Code, Codex, Gemini CLI, and Antigravity
  -Claude       Install for Claude Code (~/.claude/skills)
  -Codex        Install for OpenAI Codex CLI / App (~/.codex/skills)
  -ChatGPT      Alias for -Codex
  -Gemini       Install for Gemini CLI (~/.gemini/skills)
  -Antigravity  Install for Google Antigravity (~/.gemini/config/skills)
  -Agents       Install to shared ~/.agents/skills directory
  -Bundle       Create bambu-filament-preset.zip for Claude Desktop / claude.ai upload
  -Help         Show this help message

If no target flags are passed, installs to any detected local agent config directories
(~/.claude, ~/.codex, ~/.gemini, ~/.gemini/config) or defaults to -All.
"@
    exit 0
}

$Targets = [System.Collections.Generic.List[string]]::new()
if ($All) {
    foreach ($t in @("claude", "codex", "gemini", "antigravity")) { $Targets.Add($t) }
}
if ($Claude) { $Targets.Add("claude") }
if ($Codex -or $ChatGPT) { $Targets.Add("codex") }
if ($Gemini) { $Targets.Add("gemini") }
if ($Antigravity) { $Targets.Add("antigravity") }
if ($Agents) { $Targets.Add("agents") }

if ($Targets.Count -eq 0 -and -not $Bundle) {
    if (Test-Path (Join-Path $HOME ".claude")) { $Targets.Add("claude") }
    if (Test-Path (Join-Path $HOME ".codex")) { $Targets.Add("codex") }
    if (Test-Path (Join-Path $HOME ".gemini\config")) { $Targets.Add("antigravity") }
    if (Test-Path (Join-Path $HOME ".gemini")) { $Targets.Add("gemini") }
    if ($Targets.Count -eq 0) {
        foreach ($t in @("claude", "codex", "gemini", "antigravity")) { $Targets.Add($t) }
    }
}

$TmpDir = $null
$SrcDir = $null

try {
    if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "SKILL.md"))) {
        $SrcDir = $PSScriptRoot
    } else {
        $TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("bambu-skill-" + [System.Guid]::NewGuid().ToString("N"))
        New-Item -ItemType Directory -Path $TmpDir -Force | Out-Null
        $ZipPath = Join-Path $TmpDir "repo.zip"
        Write-Host "Downloading $Repo..."
        Invoke-WebRequest -Uri "https://github.com/$Repo/archive/refs/heads/main.zip" -OutFile $ZipPath
        Expand-Archive -Path $ZipPath -DestinationPath $TmpDir -Force
        $SrcDir = Join-Path $TmpDir "$SkillName-main"
    }

    function Copy-SkillFiles {
        param([string]$Dest)
        $RefDir = Join-Path $Dest "references"
        $ScrDir = Join-Path $Dest "scripts"
        New-Item -ItemType Directory -Path $RefDir, $ScrDir -Force | Out-Null
        Copy-Item -Path (Join-Path $SrcDir "SKILL.md") -Destination (Join-Path $Dest "SKILL.md") -Force
        Copy-Item -Path (Join-Path $SrcDir "references\*.md") -Destination $RefDir -Force
        Copy-Item -Path (Join-Path $SrcDir "references\*.json") -Destination $RefDir -Force
        Copy-Item -Path (Join-Path $SrcDir "scripts\*.py") -Destination $ScrDir -Force
    }

    $Seen = @{}
    foreach ($Target in $Targets) {
        if ($Seen.ContainsKey($Target)) { continue }
        $Seen[$Target] = $true

        switch ($Target) {
            "claude" {
                $Dest = Join-Path $HOME ".claude\skills\$SkillName"
                $Label = "Claude Code"
            }
            "codex" {
                $Dest = Join-Path $HOME ".codex\skills\$SkillName"
                $Label = "OpenAI Codex (ChatGPT)"
            }
            "gemini" {
                $Dest = Join-Path $HOME ".gemini\skills\$SkillName"
                $Label = "Gemini CLI"
            }
            "antigravity" {
                $Dest = Join-Path $HOME ".gemini\config\skills\$SkillName"
                $Label = "Google Antigravity"
            }
            "agents" {
                $Dest = Join-Path $HOME ".agents\skills\$SkillName"
                $Label = "Shared ~/.agents/skills"
            }
        }

        Copy-SkillFiles -Dest $Dest
        Write-Host "Installed for $Label -> $Dest"
    }

    if ($Bundle) {
        $BundleStage = Join-Path ([System.IO.Path]::GetTempPath()) ("bambu-bundle-" + [System.Guid]::NewGuid().ToString("N"))
        try {
            Copy-SkillFiles -Dest (Join-Path $BundleStage $SkillName)
            $OutZip = Join-Path (Get-Location) "$SkillName.zip"
            if (Test-Path $OutZip) { Remove-Item -Path $OutZip -Force }
            Compress-Archive -Path (Join-Path $BundleStage $SkillName) -DestinationPath $OutZip -Force
            Write-Host "Created upload bundle -> $OutZip"
            Write-Host "  Upload in Claude Desktop / claude.ai: Settings -> Capabilities -> Skills -> Upload skill"
        } finally {
            if (Test-Path $BundleStage) { Remove-Item -Path $BundleStage -Recurse -Force }
        }
    }
} finally {
    if ($TmpDir -and (Test-Path $TmpDir)) {
        Remove-Item -Path $TmpDir -Recurse -Force
    }
}
