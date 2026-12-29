# Octop-portable

Upstream: https://github.com/TencentCloud/Octop

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/TencentCloud/Octop/releases/tag/v1.0.3
- Windows 安装说明: https://github.com/TencentCloud/Octop#1-install
- 安装脚本: https://download.octop.cloud/octop/scripts/install.ps1
- 资产直链:
  - https://github.com/TencentCloud/Octop/releases/download/v1.0.3/Octop-portable-windows-amd64-1.0.3.zip
  - https://github.com/TencentCloud/Octop/releases/download/v1.0.3/Octop-portable-windows-arm64-1.0.3.zip

- Version: 1.0.3
- Conclusion: deprecated
- Assets:
  - `Octop-portable-windows-amd64-1.0.3.zip` (64bit, 255873753 bytes, sha256 `aa9a2c35c579ec5b652db836e3cc3221a7c0636905a967f397c0397d91eb808a`, hash_source=asset_digest)
  - `Octop-portable-windows-arm64-1.0.3.zip` (arm64, 238590086 bytes, sha256 `934c7c74b58c3efd5d3220a026c7d5356a5892943b0dc851a493f7d39ecd8dc2`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=42823):
  - `Octop-windows-amd64/`
  - `Octop-windows-amd64/packages/`
  - `Octop-windows-amd64/runtime/`
  - `Octop-windows-amd64/tools/`
  - `Octop-windows-amd64/launch.py`
  - `Octop-windows-amd64/README.txt`
  - `Octop-windows-amd64/start.bat`
  - `Octop-windows-amd64/start.sh`
  - `Octop-windows-amd64/VERSION.txt`
- Verified bin: `"packages/bin/octop.exe"`
- Verified extract_dir: `["Octop-windows-amd64", "Octop-windows-arm64"]`
- Official install: Same portable zip as Octop (see Octop).
- Install script notes: Identical assets to Octop manifest (same URLs/hashes); bin pointed at packages/bin/octop.exe inside the bundled pip packages instead of the official start.bat.
- Changes: Moved to deprecated as a duplicate of Octop (the kept, deep-audited manifest with start.bat entry + persisted data). Notes say install Octop instead.
- Commit: {"deprecated_put": "88619df0a6642a7e5c10af2333b4dc4ac395b4ba", "bucket_delete": "9a4e3954791fa61001f2baa246b52fcf47e6a7de"}
