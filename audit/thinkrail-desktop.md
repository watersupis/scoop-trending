# thinkrail-desktop

Upstream: https://github.com/JetBrains/thinkrail

## 2026-12-29 — deprecated

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/JetBrains/thinkrail/releases/tag/v0.6.2
- Windows 安装说明: https://github.com/JetBrains/thinkrail#desktop
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/JetBrains/thinkrail/releases/download/v0.6.2/thinkrail-desktop-windows-x64.zip

- Version: 0.6.2
- Assets:
  - `thinkrail-desktop-windows-x64.zip` (59103232 bytes) sha256 `aa0b4c0346e1153f3bca3f9212b0281d926143250c57140cd33e2fe7dd55b20e` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `ThinkRail-Setup.exe`
  - `.installer\ThinkRail-Setup.tar.zst (Electrobun payload: ThinkRail/bin/launcher.exe, ThinkRail/Resources/... )`
  - `.installer\ThinkRail-Setup.metadata.json`
  - total_files: 3
- Verified bin: none (installer only)
- Verified extract_dir: none
- Official install: Extract setup ZIP and run ThinkRail-Setup.exe (official Windows desktop install).
- Install script notes: Setup installs the Electrobun payload outside Scoop with its own updater/uninstaller (Resources/uninstall); bin shim to Setup.exe also breaks its relative .installer payload lookup.
- Conclusion: deprecated. Moved to deprecated: zip contains only the installer + tar.zst payload, no portable main exe to shim; CLI remains as thinkrail.
