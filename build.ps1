$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /target:winexe /resource:index.html,dashboard /out:SOC-Log-Analyzer.exe Launcher.cs
if ($LASTEXITCODE) { throw "Compilation failed" }
Get-FileHash SOC-Log-Analyzer.exe
