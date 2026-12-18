<#
.SYNOPSIS
PowerShell runner for standalone skill repository aut-markdown-pandoc-doc-converter.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/aut-markdown-pandoc-doc-converter'
)

$ErrorActionPreference = 'Stop'
$SkillId = '242'
$SkillSlug = 'aut-markdown-pandoc-doc-converter'
$RepoUrl = 'https://github.com/vbc-official/aut-markdown-pandoc-doc-converter.git'

$RequiredInputs = @(
    @{ Field = 'Source & Target Formats'; Detail = 'Input format (`markdown`, `gfm`, `docx`, `html`) and output format(s) (`docx`, `pdf`, `html5`, `epub`).' },
    @{ Field = 'Styling & Templates'; Detail = 'Reference `.docx` path, CSS stylesheet for HTML, or PDF engine (`xelatex`, `lualatex`, `typst`, `weasyprint`).' },
    @{ Field = 'Assets & Citations'; Detail = 'Image directories (`--resource-path`), `.bib`/CSL bibliography files, and diagram handling (Mermaid/SVG).' },
    @{ Field = 'Batch or CI Requirements'; Detail = 'Single multi-chapter merge vs. 1-to-1 folder conversion and required output naming.' }
)
$Checklist = @(
    'Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template.',
    'Optional Lua filter for custom callouts/page-breaks.',
    'Batch build script or Makefile target with `--extract-media` / `--resource-path` configured.',
    'Verified output PDF/DOCX/Markdown with intact images, tables, and TOC.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc'
            Category = 'Workflow Automation & Scripting'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
