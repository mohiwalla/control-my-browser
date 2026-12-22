#!/usr/bin/env bash
# Run on the Mac, after control-my-mac/install.sh --signed-in-chrome.
set -euo pipefail
dir="$(cd -- "$(dirname -- "$0")" && pwd)"
[[ -x "$HOME/.local/bin/cmm" ]] || { echo "Install control-my-mac first: https://github.com/mohiwalla/control-my-mac" >&2; exit 1; }
grep -q existing-profile "$HOME/Library/LaunchAgents/io.controlmymac.cuadriver.plist" 2>/dev/null || {
  echo "Run control-my-mac/install.sh --signed-in-chrome first, so Cua Driver may connect to your Chrome." >&2
  exit 1
}
install -m 755 "$dir/bin/cmb" "$HOME/.local/bin/cmb"
echo "Installed cmb"
