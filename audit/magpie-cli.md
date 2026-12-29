# magpie-cli

Upstream: https://github.com/yetone/magpie

## 2026-12-29 — split from magpie (terminal build)

### 证据链接

- 审计版本 release: https://github.com/yetone/magpie/releases/tag/v0.1.7984
- Windows 安装说明: https://github.com/yetone/magpie#quick-start
- 安装脚本: https://usemagpie.ai/install.sh (Linux/macOS; --tui selects this build there)
- 资产直链:
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-cli-windows-amd64.exe
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-cli-windows-arm64.exe

- Version: 0.1.7984
- Assets (hashes match GitHub asset digest; 0.1.7946 CLI assets were download-verified in audit/magpie.md):
  - `magpie-cli-windows-amd64.exe` (64bit, 131504128 bytes, sha256 `1d3fb1678d85be192b95111ce94788131bb76f127e5901cc5d4c7a2b073815e6`, hash_source: asset_digest)
  - `magpie-cli-windows-arm64.exe` (arm64, 119323136 bytes, sha256 `e73d48a71c17f2084eec2e2ccb777420aca2de4fcfa531c8f3e63de8ce342163`, hash_source: asset_digest)
- File listing: bare PE executables, no archive contents
- bin: `magpie.exe`; extract_dir: none
- Official install: see audit/magpie.md. Terminal build = TUI + web UI + CLI, gateway 127.0.0.1:3425, settings ~/.config/magpie.
- Conclusion: **ok** — split out so `magpie` is the desktop app; do not co-install (same shim).

