# supermemory-server

Upstream: https://github.com/supermemoryai/supermemory

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/supermemoryai/supermemory/releases/tag/server-v0.0.8
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: https://supermemory.ai/install
- 资产直链:
  - https://github.com/supermemoryai/supermemory/releases/download/server-v0.0.8/supermemory-server-windows-x64.exe

- Version: 0.0.8
- Assets:
  - `supermemory-server-windows-x64.exe` (291315712 bytes) sha256 `d8fb2ac0d52eeb230ad15dc8bf70dbc2ae481f0f8cfaeec70d97f7955ce71c47` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `supermemory-server.exe (bare exe, PE x64 verified by Range header read)`
  - total_files: 1
- Verified bin: supermemory-server.exe
- Verified extract_dir: none (bare exe)
- Official install: curl install script / npx supermemory local / Docker; Windows x64 exe in server-* releases.
- Install script notes: First boot creates ~/.supermemory, prints API key, serves localhost:6767; no registry/PATH writes by binary itself.
- Conclusion: fixed. Wrapped url/hash into architecture.64bit; added notes (data dir, port, API key).
