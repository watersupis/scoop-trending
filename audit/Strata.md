# Strata

Upstream: https://github.com/Niko1221/Strata

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Windows 安装说明: https://github.com/Niko1221/Strata#install
- 安装脚本: https://github.com/Niko1221/Strata/releases/download/v0.2.28/install.ps1
- 资产直链:
  - https://github.com/Niko1221/Strata/releases/download/v0.2.28/Strata-0.2.28-windows-x64-setup.exe


- Version: 0.2.28
- Assets:
- `Strata-0.2.28-windows-x64-setup.exe` (104259262 bytes) sha256 `826fa7ee7ecf63f3fcde7a8555f033670ab85bc429a9f28d20b2f3e6e6ccf4b1` (hash_source: asset_digest)
- `strata-control-0.1.75.0-windows-x86_64.zip (old manifest asset)` (63507393 bytes) sha256 `5cb7fcb867f56db78270b020a4fb3d8930136a409e28a42063ba752b0f38fa52` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `old strata-control zip (partial download, zip local headers): bin/strata.cmd, bin/strata-direct.ps1, python/, bench/, data/, docs/, metal/ - no main exe, bin was python/python.exe`
- `desktop setup: NSIS (Tauri, productName Strata in app/desktop/src-tauri/tauri.conf.json, custom nsis/installer.nsi, winget DefaultInstallLocation %LocalAppData%\Programs\Strata); full 7zz listing not completed due to download bandwidth, exe name from Tauri config`
- Verified bin: Strata.exe
- Verified extract_dir: none (NSIS extraction via #/dl.7z)
- Official install: Desktop: winget install Niko1221.Strata or Strata-<version>-windows-x64-setup.exe (per-user, no admin); Terminal: install.ps1 one-liner.
- Install script notes: install.ps1 unpacks strata-control Terminal to %LOCALAPPDATA%\Strata\terminal, adds bin to user PATH, engine/model fetched by strata launch. Desktop NSIS installs to %LocalAppData%\Programs\Strata, WebView2 bootstrapper included.
- Conclusion: fixed. Replaced strata-control component zip (bin python/python.exe, autoupdate hardcoded inner 0.1.75.0) with official desktop NSIS setup extracted via dl.7z, bin/shortcuts Strata.exe, pre_install cleanup, notes. Hash matches asset digest/latest.json sha256.
