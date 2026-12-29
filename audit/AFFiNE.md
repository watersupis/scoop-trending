# AFFiNE

Upstream: https://github.com/toeverything/AFFiNE

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/toeverything/AFFiNE/releases/tag/v0.27.5
- Windows 安装说明: https://affine.pro/download
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/toeverything/AFFiNE/releases/download/v0.27.5/affine-0.27.5-stable-windows-arm64.exe
  - https://github.com/toeverything/AFFiNE/releases/download/v0.27.5/affine-0.27.5-stable-windows-x64.exe

- Version: 0.27.5
- Conclusion: fixed
- Assets:
  - `affine-0.27.5-stable-windows-arm64.exe` (arm64, 232806296 bytes, sha256 `2ef4e9818109c9b32f54a107ed7449b039db40c95a41ed4bbb966752a76f38a6`, hash_source=asset_digest)
  - `affine-0.27.5-stable-windows-x64.exe` (64bit, 236170648 bytes, sha256 `0088f1d5598f397e610d46c82b742c01388dd26bf734267fed78c3a410ab7b9f`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `Squirrel installer exe; embedded AFFiNE-<version>-full.nupkg -> lib/net45/AFFiNE.exe (per Scoop Extras affine.json, same version/hash)`
- Verified bin: `"AFFiNE.exe"`
- Verified extract_dir: `null`
- Official install: Desktop installers from GitHub Releases: Squirrel (.exe) or NSIS (.nsis.exe); also web/self-host.
- Install script notes: No install.ps1 in repo. Squirrel installer installs per-user to %LOCALAPPDATA%\AFFiNE with Update.exe, shortcuts and registry uninstall entry; NSIS offers per-user/all-users. Scoop instead extracts the Squirrel package's embedded AFFiNE-*-full.nupkg (lib/net45) portably - same approach as Scoop Extras affine.json at the same version/hash.
- Changes: bin previously pointed at the Squirrel installer exe itself (running the shim would run the installer). Changed url fragment to #/dl.7z, added pre_install expanding the embedded nupkg, bin AFFiNE.exe, shortcut, notes (data in %APPDATA%\AFFiNE), completed truncated description. Hashes unchanged and match GitHub asset digests.
- Commit: {"commit": "c67d7629190cd58556fcaaefca8b402888d35cc1"}
