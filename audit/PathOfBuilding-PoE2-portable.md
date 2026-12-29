# PathOfBuilding-PoE2-portable

Upstream: https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2

## 2026-12-29 — fixed
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/tag/v0.28.0
- Windows 安装说明: https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2#download
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/download/v0.28.0/PathOfBuildingCommunity-PoE2-Portable.zip

- Version: 0.28.0
- Assets:
- `PathOfBuildingCommunity-PoE2-Portable.zip` (495745946 bytes) sha256 `c16c5187a75c4ebab14875ec69bd3e67941423b14cc9077f838d424d90a71d60` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `Path of Building-PoE2.exe`
- `Update.exe`
- `Assets/`
- `Classes/`
- `Data/`
- `Modules/`
- `TreeData/`
- `lua/`
- `*.dll (listing from zip local headers of partial download; full 496MB not downloaded, hash via asset digest)`
- Verified bin: Path of Building-PoE2.exe
- Verified extract_dir: none (zip root)
- Official install: Install wizard (Setup.exe) or portable zip from releases; Scoop uses portable zip.
- Install script notes: No install script in portable zip; app self-updates via Update.exe, builds stored in Builds/ beside exe.
- Conclusion: fixed. Filled empty description, added shortcuts, persist Builds, updater notes. Bin verified in zip listing, hash matches asset digest.
