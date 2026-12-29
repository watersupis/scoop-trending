# ARTEX

Upstream: https://github.com/BaaRai/ARTEX

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/BaaRai/ARTEX/releases/tag/v0.7.2
- Windows 安装说明: https://github.com/BaaRai/ARTEX#installation
- 安装脚本: https://github.com/BaaRai/ARTEX/blob/HEAD/install.sh
- 资产直链:
  - https://github.com/BaaRai/ARTEX/releases/download/v0.7.2/artex-0.7.2-windows-amd64.zip

- Version: 0.7.2
- Conclusion: fixed
- Assets:
  - `artex-0.7.2-windows-amd64.zip` (default, 19712185 bytes, sha256 `96fcc91162468d4a1c6d53594b11dc5d17817d100e5e08bd04f6b765652dc1ef`, hash_source=download)
- File listing (top level / bin layer, truncated, total_files=64):
  - `artex-0.7.2-windows-amd64/`
  - `artex-0.7.2-windows-amd64/artex.exe`
  - `artex-0.7.2-windows-amd64/wordlists/`
  - `artex-0.7.2-windows-amd64/skills/`
  - `artex-0.7.2-windows-amd64/README.md`
  - `artex-0.7.2-windows-amd64/start.bat`
  - `artex-0.7.2-windows-amd64/config.example.json`
- Verified bin: `"artex.exe"`
- Verified extract_dir: `"artex-0.7.2-windows-amd64"`
- Official install: Supported setup is Docker Compose (ARTEX + PostgreSQL); release zip is the standalone prebuilt binary (README Option 3).
- Install script notes: install.sh (Linux/Git-Bash) detects/installs Docker, writes .env, builds panel/runner/sandbox images and starts the stack, or local-builds with Go/Node. Zip contains artex.exe, start.bat supervisor (restart-on-crash with backoff, cd to its own dir), skills/, wordlists/, config.example.json. No registry/PATH/service writes in the zip path.
- Changes: extract_dir/bin/hash verified correct (downloaded, sha256 matches). Added notes (PostgreSQL required, copy config.example.json to config.json or ARTEX_PG_* env, console 127.0.0.1:8787, LLM key), suggest postgresql, persist data/keys.
- Commit: {"commit": "7f5ca7b701b8bb491a7d9c2db99c299337608ed2"}
