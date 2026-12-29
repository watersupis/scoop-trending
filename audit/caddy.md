# caddy

Upstream: https://github.com/caddyserver/caddy

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/caddyserver/caddy/releases/tag/v2.11.9
- Windows 安装说明: https://github.com/caddyserver/caddy#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/caddyserver/caddy/releases/download/v2.11.9/caddy_2.11.9_windows_amd64.zip
  - https://github.com/caddyserver/caddy/releases/download/v2.11.9/caddy_2.11.9_windows_arm64.zip


- Version: 2.11.9
- Assets:
- `caddy_2.11.9_windows_amd64.zip` (18384117 bytes) sha256 `ad93112d335ee687100c4c9f11bced16ca590377976b7fe7883882b9e797e472` (hash_source: download)
- `caddy_2.11.9_windows_arm64.zip` (16424551 bytes) sha256 `bdf5fa34e7f3646ee04f59634d66cbcbfa39516f08108d8661ff3ceb3913a0c7` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `LICENSE`
- `README.md`
- `caddy.exe`
- Verified bin: caddy.exe
- Verified extract_dir: none (zip root)
- Official install: Download release zip and put caddy.exe in PATH (README).
- Install script notes: No installer script; single static exe.
- Conclusion: fixed. Added missing 64bit (windows_amd64) architecture; previously arm64-only so x64 users got no/wrong build. Both hashes verified by download.
