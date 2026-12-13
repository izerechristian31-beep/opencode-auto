#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "$HOME/.local/bin"
install -m 755 "$SCRIPT_DIR/bin/opencode-auto" "$HOME/.local/bin/opencode-auto"
echo "Installed: $HOME/.local/bin/opencode-auto"
install -m 755 "$SCRIPT_DIR/bin/aider-auto" "$HOME/.local/bin/aider-auto"
echo "Installed: $HOME/.local/bin/aider-auto"
if ! command -v opencode-auto >/dev/null 2>&1; then
  echo 'Add to ~/.bashrc: export PATH="$HOME/.local/bin:$PATH"'
fi

"$HOME/.local/bin/opencode-auto" --scan || true
if [ "${1:-}" = "--bootstrap" ]; then
  "$HOME/.local/bin/opencode-auto" --bootstrap
else
  echo "Tip: run 'opencode-auto --bootstrap' to install missing side-source proxies (OmniRoute, LiteLLM, FreeLLMAPI)."
  echo "Tip: run 'opencode-auto --login' once to store all free provider API keys in your encrypted local vault."
fi
"$HOME/.local/bin/opencode-auto" --refresh || true
