#!/bin/sh
# ============================================================
#  Egyptian Blind Technology - open the site from a Linux shell
#  Usage:  sh egblindtech.sh      (or: chmod +x egblindtech.sh && ./egblindtech.sh)
#  Works on bash, zsh, dash and most other shells.
# ============================================================
URL="https://ahmedmahmoud2005.pythonanywhere.com/ar/"
if command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$URL"
elif command -v open >/dev/null 2>&1; then
  open "$URL"
else
  python3 -m webbrowser "$URL"
fi
