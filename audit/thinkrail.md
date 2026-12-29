# thinkrail

Upstream: https://github.com/JetBrains/thinkrail

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/JetBrains/thinkrail/releases/tag/v0.6.2
- Windows 安装说明: https://github.com/JetBrains/thinkrail#command-line
- 安装脚本: https://install.thinkrail.ai/install.ps1
- 资产直链:
  - https://github.com/JetBrains/thinkrail/releases/download/v0.6.2/thinkrail-windows-x64.exe

- Version: 0.6.2
- Assets:
  - `thinkrail-windows-x64.exe` (263444752 bytes) sha256 `d23a573b0eed13984e26786ee73c682776a42840dbb23da4a3e3d398d3c950bd` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `thinkrail.exe (bare exe, PE x64 verified)`
  - total_files: 1
- Verified bin: thinkrail.exe
- Verified extract_dir: none (bare exe)
- Official install: irm install.thinkrail.ai/install.ps1 | iex, or release exe; desktop is a separate asset.
- Install script notes: install.ps1 verifies SHA256, installs to %USERPROFILE%\.local\bin, edits user PATH (HKCU Environment); settings in ~/.thinkrail. Scoop shim replaces PATH edit.
- Conclusion: fixed. Wrapped into architecture.64bit; notes on installer/PATH and ~/.thinkrail, CLI vs desktop.
