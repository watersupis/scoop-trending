# wifit3

Upstream: https://github.com/derv82/wifit3

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/derv82/wifit3/releases/tag/v0.9.0
- Windows 安装说明: https://github.com/derv82/wifit3#installation--running
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/derv82/wifit3/releases/download/v0.9.0/wifit3-windows-x64.exe

- Version: 0.9.0
- Assets:
  - `wifit3-windows-x64.exe` (38671950 bytes) sha256 `5b7b0f78f19a6e3d0a9abc32c3d4dab6d8a265eb31bdf7bb34b8f5a2a2648b19` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `wifit3.exe (bare exe, PE x64 verified)`
  - total_files: 1
- Verified bin: wifit3.exe
- Verified extract_dir: none (bare exe)
- Official install: Download wifit3-windows-x64.exe from releases and run (recommended).
- Install script notes: Installs WinUSB driver binding for supported USB adapter with UAC elevation; in-app Uninstall restores OS driver + PnP rescan.
- Conclusion: fixed. Wrapped 64bit; notes (supported USB adapter, WinUSB driver, uninstall).
