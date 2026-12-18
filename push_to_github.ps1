param(
    [Parameter(Mandatory = $true)]
    [string]$RepoUrl
)

$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

if (-not (Test-Path ".git")) {
    git init
    git branch -M main
}

git add .
git status

$hasCommit = $false
try {
    git rev-parse HEAD *> $null
    $hasCommit = $true
} catch {
    $hasCommit = $false
}

if (-not $hasCommit) {
    git commit -m "Add CS3414 Web Application Development Lab experiments (Ex 01 - Ex 09)"
} else {
    git commit -m "Update CS3414 lab experiments" 2>$null
}

$remotes = git remote
if ($remotes -contains "origin") {
    git remote set-url origin $RepoUrl
} else {
    git remote add origin $RepoUrl
}

git push -u origin main
Write-Host "Successfully pushed to $RepoUrl" -ForegroundColor Green
