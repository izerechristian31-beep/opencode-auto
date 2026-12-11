# opencode-auto

Automatic coding-model failover and OpenRouter free-model switcher for **OpenCode**.

When OpenCode runs out of credits, hits its daily free message limit (`"You've used today's free messages"` / `"Upgrade to OpenCode Go"`), or encounters `402` / `429` rate limits, `opencode-auto` automatically puts the exhausted model (or shared pool) on cooldown and switches to the next healthy coding model across:
1. Built-in OpenCode free coding models (`opencode/deepseek-v4.1-flash-free`, `opencode/flint-v1.1-free`, `opencode/mimo-v2.6-flash-free`, `opencode/big-pickle`, etc.)
2. Google Gemini/Gemma models (`google/gemma-4-31b-it`, `google/gemma-4-26b-a4b-it`)
3. Live OpenRouter `:free` coding models (`openrouter/recursive/flint-v1.1:free`, `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free`, `openrouter/google/gemma-4-31b-it:free`, `openrouter/openrouter/free`, etc.) routed automatically via `ori opencode`.

## Requirements
- Python 3.10+
- `opencode` installed (`~/.opencode/bin/opencode`)
- Optional (for `:free` OpenRouter models): `ori` installed and signed in with `ori login` (or `OPENROUTER_API_KEY` exported)

## Install
```bash
./install.sh
```

## How to Use
- **Run a coding prompt with automatic failover:**
  ```bash
  opencode-auto "fix the bug in app.py"
  ```
- **Launch interactive OpenCode TUI with automatic model rotation:**
  ```bash
  opencode-auto --tui
  ```
- **Check active model, failover chain, and cooldown timers:**
  ```bash
  opencode-auto --list
  ```
- **Refresh live free coding models from OpenRouter API + `opencode models`:**
  ```bash
  opencode-auto --refresh
  ```
- **Manually skip to the next healthy coding model:**
  ```bash
  opencode-auto --next
  ```
- **Reset all cooldown timers:**
  ```bash
  opencode-auto --reset
  ```

## How It Works
- Fetches free models from `https://openrouter.ai/api/v1/models` (`prompt == 0` and `completion == 0`), filters out non-coding media models, and ranks coding-capable models first.
- Syncs the active healthy model to both `~/.config/opencode/opencode.json` and `~/.opencode/opencode.json`, and calls `opencode reload` so the background service stays in sync.
- Routes `openrouter/*` models through `ori opencode --model <id>` automatically when Ori credentials are present.
- Stores the cached model list in `~/.config/opencode/auto-models.json` and cooldown timers in `~/.local/state/opencode/auto-cooldowns.json`.
