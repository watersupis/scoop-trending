# CodeWhale-portable

Upstream: https://github.com/codewhale-hq/Codewhale

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/codewhale-hq/Codewhale/releases/tag/v0.10.5
- Windows 安装说明: https://github.com/codewhale-hq/Codewhale#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/codewhale-hq/Codewhale/releases/download/v0.10.5/codewhale-windows-x64-portable.zip
  - https://github.com/codewhale-hq/Codewhale/releases/download/v0.10.5/codewhale-windows-arm64-portable.zip

- Version: 0.10.5
- Conclusion: fixed
- Assets:
  - `codewhale-windows-x64-portable.zip` (64bit, 152465911 bytes, sha256 `f54a5d88ec3cedbe91131aaf1106db2b0f1e3b547859349cd0dcb87a7449b2ec`, hash_source=asset_digest)
  - `codewhale-windows-arm64-portable.zip` (arm64, 142081024 bytes, sha256 `54c78b0c8f613bcff69295d41ac4253ecd83fff33ad927dfead5b4425c509942`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=9):
  - `codewhale-windows-x64-portable/`
  - `codewhale-windows-x64-portable/codewhale-notices/`
  - `codewhale-windows-x64-portable/codew.exe`
  - `codewhale-windows-x64-portable/codewhale.exe`
  - `codewhale-windows-x64-portable/codewhale.bat`
- Verified bin: `["codewhale.exe", "codew.exe"]`
- Verified extract_dir: `["codewhale-windows-arm64-portable", "codewhale-windows-x64-portable"]`
- Official install: Manual platform archives from Releases (portable zip with codewhale.exe + codew.exe + notices), winget/npm/cargo alternatives.
- Install script notes: Portable zip listed via central directory: codewhale-windows-x64-portable/{codewhale.exe,codew.exe,codewhale.bat,codewhale-notices/}. No installer writes; config in ~/.codewhale.
- Changes: Repo move updated (homepage/checkver/autoupdate). Added arm64 portable architecture, bin now includes codew.exe as well as codewhale.exe, notes. Kept alongside CodeWhale: single TUI exe vs official portable archive with both command names - judged distinct enough to keep both.
- Commit: {"commit": "fb2e6628da899907e5c460a4e435616c038c5565"}
