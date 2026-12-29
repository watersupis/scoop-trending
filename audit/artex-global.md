# artex-global

Upstream: https://github.com/jiwoochris/artex-global

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/jiwoochris/artex-global/releases/tag/v0.3.15-global.1
- Windows 安装说明: https://github.com/jiwoochris/artex-global#other-installation-methods
- 安装脚本: https://github.com/jiwoochris/artex-global/blob/HEAD/install.sh
- 资产直链:
  - https://github.com/jiwoochris/artex-global/releases/download/v0.3.15-global.1/artex-0.3.15-global.1-windows-amd64.zip


- Version: 0.3.15-global.1
- Assets:
- `artex-0.3.15-global.1-windows-amd64.zip` (14463283 bytes) sha256 `fe5673a600b063d0024221b21fe2c1ca0b332b030becc4785ed635272bfdbde3` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `artex-0.3.15-global.1-windows-amd64/artex.exe`
- `artex-0.3.15-global.1-windows-amd64/start.bat`
- `artex-0.3.15-global.1-windows-amd64/config.example.json`
- `artex-0.3.15-global.1-windows-amd64/skills/`
- Verified bin: artex.exe
- Verified extract_dir: artex-0.3.15-global.1-windows-amd64
- Official install: Docker Compose (ghcr.io image + PostgreSQL) recommended; precompiled release zip also published.
- Install script notes: install.sh is Linux/macOS Docker-or-compile chooser (can curl get.docker.com); start.bat is a Windows supervisor loop, no registry/PATH/shortcut writes.
- Conclusion: fixed. Verified zip/hash/bin/extract_dir by download; added notes on Docker/Postgres, start.bat supervisor and API key requirement.
