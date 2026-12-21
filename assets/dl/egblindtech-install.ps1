# ============================================================================
#  Egyptian Blind Technology - one-time installer for Windows
#  What this script does (read it before running; nothing is hidden):
#    1. Creates the folder  %LOCALAPPDATA%\EgyptianBlindTech
#    2. Writes a small launcher file  egblindtech.bat  inside it
#    3. Adds a Start Menu shortcut and a Desktop shortcut to that launcher
#    4. Adds the folder to your user PATH, so "egblindtech" works in any shell
#  It needs no administrator rights, changes nothing outside your own user
#  profile, and can be undone with  egblindtech-install.ps1 -Uninstall
#  Usage:  powershell -ExecutionPolicy Bypass -File egblindtech-install.ps1
# ============================================================================
param([switch]$Uninstall)

$ErrorActionPreference = "Stop"
$Site    = "https://ahmedmahmoud2005.pythonanywhere.com/ar/"
$Folder  = Join-Path $env:LOCALAPPDATA "EgyptianBlindTech"
$Launcher= Join-Path $Folder "egblindtech.bat"
$StartDir= Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs"
$StartLnk= Join-Path $StartDir "Egyptian Blind Technology.lnk"
$DeskLnk = Join-Path ([Environment]::GetFolderPath("Desktop")) "Egyptian Blind Technology.lnk"

function Remove-FromUserPath($dir) {
  $old = [Environment]::GetEnvironmentVariable("Path", "User")
  if (-not $old) { return }
  $parts = $old -split ";" | Where-Object { $_ -and ($_.TrimEnd('\') -ne $dir.TrimEnd('\')) }
  [Environment]::SetEnvironmentVariable("Path", ($parts -join ";"), "User")
}

if ($Uninstall) {
  Write-Host "Removing shortcuts and the PATH entry..."
  if (Test-Path $StartLnk) { Remove-Item $StartLnk -Force }
  if (Test-Path $DeskLnk)  { Remove-Item $DeskLnk -Force }
  Remove-FromUserPath $Folder
  if (Test-Path $Folder)   { Remove-Item $Folder -Recurse -Force }
  Write-Host "Done. Egyptian Blind Technology was removed from this account."
  return
}

Write-Host "1/4  Creating folder: $Folder"
New-Item -ItemType Directory -Force -Path $Folder | Out-Null

Write-Host "2/4  Writing the launcher: $Launcher"
$bat = @"
@echo off
start "" "$Site"
exit /b 0
"@
Set-Content -Path $Launcher -Value $bat -Encoding ASCII

Write-Host "3/4  Creating shortcuts (Start Menu and Desktop)"
$shell = New-Object -ComObject WScript.Shell
foreach ($lnkPath in @($StartLnk, $DeskLnk)) {
  $lnk = $shell.CreateShortcut($lnkPath)
  $lnk.TargetPath       = $Launcher
  $lnk.WorkingDirectory = $Folder
  $lnk.Description      = "Open the Egyptian Blind Technology site"
  $lnk.Save()
}

Write-Host "4/4  Adding the folder to your user PATH"
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if (-not $userPath) { $userPath = "" }
if (($userPath -split ";" | Where-Object { $_.TrimEnd('\') -eq $Folder.TrimEnd('\') }).Count -eq 0) {
  $newPath = if ($userPath.TrimEnd(";")) { $userPath.TrimEnd(";") + ";" + $Folder } else { $Folder }
  [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
}

Write-Host ""
Write-Host "Installed. Open a NEW terminal window and type:  egblindtech"
Write-Host "Or click the new shortcut on your Desktop / Start Menu."
Write-Host "To undo everything:  powershell -ExecutionPolicy Bypass -File egblindtech-install.ps1 -Uninstall"
