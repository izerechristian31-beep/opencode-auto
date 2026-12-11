#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "$HOME/.local/bin"
install -m 755 "$SCRIPT_DIR/bin/opencode-auto" "$HOME/.local/bin/opencode-auto"
echo "Installed: $HOME/.local/bin/opencode-auto"
if ! command -v opencode-auto >/dev/null 2>&1; then
  echo 'Add to ~/.bashrc: export PATH="$HOME/.local/bin:$PATH"'
fi
"$HOME/.local/bin/opencode-auto" --refresh || true
