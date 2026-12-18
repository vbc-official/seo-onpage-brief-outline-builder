<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-onpage-brief-outline-builder.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-onpage-brief-outline-builder'
)

$ErrorActionPreference = 'Stop'
$SkillId = '306'
$SkillSlug = 'seo-onpage-brief-outline-builder'
$RepoUrl = 'https://github.com/vbc-official/seo-onpage-brief-outline-builder.git'

$RequiredInputs = @(
    @{ Field = 'Target Keyword & Secondary Terms'; Detail = 'Primary keyword cluster, monthly demand, and closely related semantic modifiers.' },
    @{ Field = 'SERP Competitor Snapshot'; Detail = 'Top 5-10 ranking URLs, their content formats, heading structures, and obvious content gaps.' },
    @{ Field = 'Product & SME Angle'; Detail = 'Unique proprietary data, product workflows, or expert viewpoints that differentiate the piece.' },
    @{ Field = 'URL & Funnel Metadata'; Detail = 'Planned URL slug, funnel stage (TOFU/MOFU/BOFU), and primary conversion CTA.' }
)
$Checklist = @(
    'Complete SEO Content Brief document with intent, persona, slug, title tag, meta description, and unique angle.',
    'Detailed H1/H2/H3 outline with section-level talking points and target formatting (tables, lists, callouts).',
    'Internal linking and authoritative external citation plan.',
    'Writer acceptance checklist covering accuracy, scannability, and CTA alignment.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building Research-Backed SEO Content Briefs and Heading Outlines'
            Category = 'SEO, Content & Copywriting'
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
