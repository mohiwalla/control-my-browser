#!/usr/bin/env bash
# Run on the Mac. Installs cmb and its skill, on top of control-my-mac in the folder next to this one.
set -euo pipefail
dir="$(cd -- "$(dirname -- "$0")" && pwd)"
base="$dir/../control-my-mac"
[[ -x "$base/install.sh" ]] || { echo "Put control-my-mac next to this folder first: https://github.com/mohiwalla/control-my-mac" >&2; exit 1; }
[[ -x "$base/skill/install.sh" ]] || { echo "Update control-my-mac first: git -C '$base' pull" >&2; exit 1; }
"$base/install.sh" --signed-in-chrome
install -m 755 "$dir/bin/cmb" "$HOME/.local/bin/cmb"
"$base/skill/install.sh" "$dir/skill"
echo "Installed cmb"
