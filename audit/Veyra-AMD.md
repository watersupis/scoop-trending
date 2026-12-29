# Veyra-AMD

Upstream: https://github.com/Likely7/Veyra-NRVideo

## 2026-12-29 — split

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Likely7/Veyra-NRVideo/releases/tag/v2.2.7
- Windows 安装说明: https://github.com/Likely7/Veyra-NRVideo#install-and-upgrade
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Likely7/Veyra-NRVideo/releases/download/v2.2.7/Veyra-2.2.7-AMD-win64-portable.zip


- Conclusion: fixed (split by GPU vendor, user decision 2026-12-29)
- Changes: `bucket/Veyra-NRVideo-portable.json` (AMD build only) renamed/split into `bucket/Veyra-AMD.json` (this file, same asset/hash/bin) and `bucket/Veyra-Nvidia.json`; original manifest removed. Notes cross-reference each other.
- Version: 2.2.7
- Assets: `Veyra-2.2.7-AMD-win64-portable.zip` (986586061 bytes, sha256 `e6f00217348964583a304571446edc3c4dd4ab8a9b3469088e859e3c899c7fe8`, hash_source=asset_digest, unchanged)
- Verified bin: `Veyra.exe`, extract_dir `Veyra-2.2.7-AMD-win64-portable`
- Commits: 63d1651 (manifest), 985b0fa (remove original)

## 2026-12-29 — fixed

- Version: 2.2.7
- Assets:
- `Veyra-2.2.7-AMD-win64-portable.zip` (986586061 bytes) sha256 `e6f00217348964583a304571446edc3c4dd4ab8a9b3469088e859e3c899c7fe8` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `Veyra-2.2.7-AMD-win64-portable/Veyra.exe`
- `Veyra-2.2.7-AMD-win64-portable/app/`
- `Veyra-2.2.7-AMD-win64-portable/START-HERE.txt`
- `Veyra-2.2.7-AMD-win64-portable/Veyra.exe`
- `Veyra-2.2.7-AMD-win64-portable/app`
- `Veyra-2.2.7-AMD-win64-portable/current-version.txt`
- `Veyra-2.2.7-AMD-win64-portable/portable-package.txt`
- `Veyra-2.2.7-AMD-win64-portable/portable-update-trust.json`
- `... (2572 total, listing via zip central directory range request; >500MB so hash via asset digest)`
- Verified bin: Veyra.exe
- Verified extract_dir: Veyra-2.2.7-AMD-win64-portable
- Official install: Portable zip per GPU vendor (AMD/NVIDIA) or setup exe; extract and run Veyra.exe.
- Install script notes: Release notes: keep GameSub folder and runtime_local/user-data + luts across upgrades; in-app updater exists.
- Conclusion: fixed. Added missing extract_dir/bin/shortcuts, persist runtime_local+GameSub, autoupdate extract_dir, AMD-only notes. Hash matches asset digest.
