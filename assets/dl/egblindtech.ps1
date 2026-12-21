# ============================================================
#  Egyptian Blind Technology - open the site from PowerShell
#  Usage:  powershell -ExecutionPolicy Bypass -File .\egblindtech.ps1
#  (ExecutionPolicy Bypass is needed once, because Windows blocks
#   downloaded scripts by default.)
# ============================================================
$url = "https://ahmedmahmoud2005.pythonanywhere.com/ar/"
Start-Process $url
