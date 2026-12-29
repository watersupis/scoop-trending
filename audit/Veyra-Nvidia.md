# Veyra-Nvidia

Upstream: https://github.com/Likely7/Veyra-NRVideo

## 2026-12-29 — split

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Likely7/Veyra-NRVideo/releases/tag/v2.2.7
- Windows 安装说明: https://github.com/Likely7/Veyra-NRVideo#install-and-upgrade
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Likely7/Veyra-NRVideo/releases/download/v2.2.7/Veyra-2.2.7-NVIDIA-win64-portable.zip


- Conclusion: fixed (new Nvidia variant, split by GPU vendor, user decision 2026-12-29)
- Changes: New `bucket/Veyra-Nvidia.json` from the split of `bucket/Veyra-NRVideo-portable.json` (AMD-only); AMD side is `bucket/Veyra-AMD.json`. Notes cross-reference each other.
- Version: 2.2.7
- Assets: `Veyra-2.2.7-NVIDIA-win64-portable.zip` (800833092 bytes, sha256 `88e885d700775a23e3b74984df49e75db18b2a964aea2383e43f7fdef76a5246`, hash_source=asset_digest; >500MB not downloaded)
- File listing (zip central directory via Range request, 1941 total):
  - `Veyra-2.2.7-NVIDIA-win64-portable/Veyra.exe`
  - `Veyra-2.2.7-NVIDIA-win64-portable/app/` (veyra_update_worker.exe, dlls, assets)
  - `Veyra-2.2.7-NVIDIA-win64-portable/portable-package.txt`, `current-version.txt`, `portable-update-trust.json`
- Verified bin: `Veyra.exe`, extract_dir `Veyra-2.2.7-NVIDIA-win64-portable`
- Official install: Portable zip per GPU vendor (AMD/NVIDIA) or setup exe; extract and run Veyra.exe.
- Autoupdate: `Veyra-$version-NVIDIA-win64-portable.zip` + extract_dir template
- Commit: 78be909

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
