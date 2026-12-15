# opencode-auto

Automatic coding-model failover, multi-proxy **side sources** (**OmniRoute**, **LiteLLM**, **FreeLLMAPI**, and direct free-tier providers), laptop dependency bootstrapper, and encrypted single-pass credential vault for **OpenCode**.

## Failover Chain
When a provider hits out-of-credits, OpenCode's daily free message limit (`"You've used today's free messages"` / `"Upgrade to OpenCode Go"`), or `402` / `429` rate limits, `opencode-auto` puts the exhausted model (or pool) on cooldown and rotates cleanly across:
1. Built-in OpenCode free coding models (`opencode/deepseek-v4.1-flash-free`, `opencode/flint-v1.1-free`, `opencode/mimo-v2.6-flash-free`, `opencode/big-pickle`, etc.)
2. Google Gemini / Gemma (`google/gemma-4-31b-it`, `google/gemma-4-26b-a4b-it`)
3. Live OpenRouter `:free` coding models (via `ori opencode` or `OPENROUTER_API_KEY`)
4. **Side Sources** (activated automatically when running or saved in the vault):
   - **OmniRoute** (`http://127.0.0.1:20128/v1`)
   - **FreeLLMAPI** (`http://127.0.0.1:3001/v1`, via Docker where supported)
   - **LiteLLM Proxy** (`http://127.0.0.1:4000/v1`, auto-generated `litellm_config.yaml` pooling all saved keys)
   - **Freebuff Endpoint** (`http://127.0.0.1:8090/v1`, self-hosted OpenAI-compatible gateway over your Freebuff credits; needs `freebuff login` once — gateway auto-detects `~/.config/manicode/credentials.json`)
   - **Direct free-tier APIs** (Groq, Cerebras, NVIDIA NIM, Hugging Face, Mistral, GitHub Models)

## Install & Bootstrap Laptop Dependencies
```bash
git clone https://github.com/izerechristian31-beep/opencode-auto.git
cd opencode-auto
./install.sh --bootstrap
```
- `--scan` checks your laptop for `opencode`, `ori`, `node`/`npm`, `uv`, `docker`, `omniroute`, `litellm`, and `freellmapi`.
- `--bootstrap` automatically installs missing tools your system supports (`omniroute` via local `npm`, `litellm[proxy]` via `uv`, `freellmapi` repo + `.env`, and `ori` binary).

## One-Pass Credential Vault (Sign In Once)
```bash
opencode-auto --login
```
This imports existing logins (`ori`, `GOOGLE_API_KEY`/`GEMINI_API_KEY`, `gh`) and lets you save free provider keys once in an owner-only encrypted local vault (`~/.config/opencode/vault.json` + `~/.config/opencode/vault.key`), automatically syncing `litellm_config.yaml` and FreeLLMAPI `.env` so you never have to re-sign in.

*(Note: You still generate your own free API keys once from each provider's dashboard; `opencode-auto` stores them together and syncs all proxies/providers automatically.)*

## Daily Usage
```bash
opencode-auto --start-proxies            # Optional: start OmniRoute / LiteLLM / FreeLLMAPI
opencode-auto --refresh                  # Refresh live OpenRouter & side-source models
opencode-auto --list                     # Inspect failover chain, proxies & cooldowns
opencode-auto --tui                      # Launch OpenCode TUI with auto-rotation
opencode-auto "fix the bug in app.py"    # Run prompt with automatic failover
```

## Aider (`aider-auto`)
Install Aider with `opencode-auto --bootstrap` (runs the official `https://aider.chat/install.sh` installer when `aider` is missing; `--scan` reports `aider`/`aider-auto` status), or manually: `curl -LsSf https://aider.chat/install.sh | sh`.
`aider-auto` mirrors the same failover for [Aider](https://aider.chat): Freebuff credits (via the local gateway) → OpenRouter `:free` (if `OPENROUTER_API_KEY` is in env/vault) → Gemini/Gemma → local LiteLLM/OmniRoute/FreeLLMAPI when running. On credit/quota/429 errors it cools the model down and retries the next; the last working model is written to `~/.aider.conf.yml` so plain `aider` starts there.
```bash
aider-auto --list        # Inspect aider chain, providers & cooldowns
aider-auto --next        # Cooldown current model, switch to next
aider-auto --sync        # Write conf to top healthy model
aider-auto --reset       # Clear aider cooldowns
aider-auto --prompt "add tests" file.py   # Non-interactive run with failover
aider-auto file.py       # Interactive Aider on top healthy model
```
