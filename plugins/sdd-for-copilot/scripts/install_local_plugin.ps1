<#
.SYNOPSIS
    Instala o plugin AgentSpec sdd-for-copilot no GitHub Copilot CLI a partir deste repositório.

.DESCRIPTION
    1. Valida o plugin com scripts/validate_plugin_manifest.py.
    2. Verifica se python e copilot estão no PATH.
    3. Executa `copilot plugin install <raiz absoluta do plugin>`.
    4. Executa `copilot plugin list` e confirma a presença do plugin.

    A instalação por caminho local é marcada como descontinuada pelo Copilot CLI e
    não funciona quando há allowlist de marketplace. Nesses casos, registre o
    marketplace e instale a partir dele.
    Não usa Junctions nem symlinks.

.PARAMETER SkipValidation
    Pula a validação do manifesto antes da instalação.

.PARAMETER VerifyLive
    Falha se o nome do plugin não aparecer na saída de `copilot plugin list`.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\install_local_plugin.ps1
    powershell -ExecutionPolicy Bypass -File .\scripts\install_local_plugin.ps1 -VerifyLive
#>
[CmdletBinding()]
param(
    [switch]$SkipValidation,
    [switch]$VerifyLive
)

$ErrorActionPreference = 'Stop'

$PluginRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Manifest = Get-Content -LiteralPath (Join-Path $PluginRoot 'plugin.json') -Raw | ConvertFrom-Json
$PluginName = $Manifest.name

Write-Host '=== Instalador do plugin AgentSpec para GitHub Copilot CLI ===' -ForegroundColor Cyan
Write-Host "Plugin: $PluginName"
Write-Host "Raiz  : $PluginRoot"

Write-Host "`n[1/4] Verificando dependências no PATH..." -ForegroundColor Yellow
foreach ($tool in @('python', 'copilot')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "'$tool' não encontrado no PATH. Instale-o e tente novamente."
    }
}

if (-not $SkipValidation) {
    Write-Host "`n[2/4] Validando o manifesto e os componentes..." -ForegroundColor Yellow
    python (Join-Path $PluginRoot 'scripts\validate_plugin_manifest.py')
    if ($LASTEXITCODE -ne 0) {
        throw "Validação falhou (código de saída $LASTEXITCODE). Instalação abortada."
    }
} else {
    Write-Host "`n[2/4] Validação ignorada (-SkipValidation)." -ForegroundColor DarkGray
}

Write-Host "`n[3/4] Instalando com 'copilot plugin install'..." -ForegroundColor Yellow
Write-Warning 'Instalação por caminho local é descontinuada no Copilot CLI e pode ser recusada por allowlist de marketplace.'
copilot plugin install $PluginRoot
if ($LASTEXITCODE -ne 0) {
    throw "'copilot plugin install' falhou (código $LASTEXITCODE). Se o plugin já estiver instalado, rode 'copilot plugin uninstall $PluginName' e tente de novo."
}

Write-Host "`n[4/4] Conferindo com 'copilot plugin list'..." -ForegroundColor Yellow
$listing = (copilot plugin list 2>&1 | Out-String)
if ($LASTEXITCODE -ne 0) {
    throw "'copilot plugin list' falhou (código $LASTEXITCODE)."
}
Write-Host $listing

if ($VerifyLive) {
    if ($listing -notmatch [regex]::Escape($PluginName)) {
        throw "O plugin '$PluginName' não aparece em 'copilot plugin list'."
    }
    Write-Host "[LIVE PASS] '$PluginName' encontrado em 'copilot plugin list'." -ForegroundColor Green
}

Write-Host "`nConcluído. Inicie uma nova sessão do Copilot CLI para carregar os hooks e componentes." -ForegroundColor Green
