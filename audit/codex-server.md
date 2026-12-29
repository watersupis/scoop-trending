# codex-server

Upstream: [openai/codex](https://github.com/openai/codex)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/openai/codex/releases/tag/rust-v0.180.0
- Windows 安装说明: https://github.com/openai/codex#installing-and-running-codex-cli
- 安装脚本: https://chatgpt.com/codex/install.ps1
- 资产直链:
  - https://github.com/openai/codex/releases/download/rust-v0.180.0/codex-app-server-aarch64-pc-windows-msvc.exe
  - https://github.com/openai/codex/releases/download/rust-v0.180.0/codex-app-server-x86_64-pc-windows-msvc.exe


- Version: 0.180.0
- Assets:
  - `codex-app-server-aarch64-pc-windows-msvc.exe` (arm64, 264177968 bytes, sha256 `c8ebca18b32f83a8afb0ab0de73c2eee78387127c84059291bc8e134557f2a22`, hash_source: asset_digest)
  - `codex-app-server-x86_64-pc-windows-msvc.exe` (64bit, 314024240 bytes, sha256 `18a9ac0a102050885511ed79ddf52617c18343a04a10887230f542ab410a4ccc`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=2):
  - `codex-app-server-aarch64-pc-windows-msvc.exe (bare PE)`
  - `codex-app-server-x86_64-pc-windows-msvc.exe (bare PE)`
- bin: `{"arm64": "codex-server.exe", "64bit": "codex-server.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Same release as Codex CLI; codex-app-server-<arch>-pc-windows-msvc.exe is the app-server binary for editor/agent integrations.
- Install script notes: Official install.ps1 package also includes bin\codex-exec-server.exe; config under ~/.codex (CODEX_HOME).
- Conclusion: **fixed** - Added notes; both arch assets/digests verified correct.
