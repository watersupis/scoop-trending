# dbx-portable

Upstream: [t8y2/dbx](https://github.com/t8y2/dbx)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/t8y2/dbx/releases/tag/v0.6.85
- Windows 安装说明: https://github.com/t8y2/dbx#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/t8y2/dbx/releases/download/v0.6.85/DBX_0.6.85_arm64-portable.zip
  - https://github.com/t8y2/dbx/releases/download/v0.6.85/DBX_0.6.85_x64-portable.zip


- Version: 0.6.85
- Assets:
  - `DBX_0.6.85_arm64-portable.zip` (arm64, 46550860 bytes, sha256 `ad312edaa887f3786da7d081e701bac2fb65ce59b38daccbcc3315b398ee1d36`, hash_source: asset_digest)
  - `DBX_0.6.85_x64-portable.zip` (64bit, 48743209 bytes, sha256 `285c01c8eb677f39c472d399237bceff5485f6f2a87773dc428e6a71dcfb0d2d`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=6):
  - `DBX.exe`
  - `LICENSE`
  - `NOTICE`
  - `portable-update.json`
  - `portable.dbx`
  - `README.md`
- bin: `{"arm64": "DBX.exe", "64bit": "DBX.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Official Windows: setup exe, portable zip, winget t8y2.dbx, or upstream Scoop bucket (t8y2/scoop-bucket).
- Install script notes: Portable zip: DBX.exe + portable.dbx marker + portable-update.json; portable mode keeps data with the app.
- Conclusion: **fixed** - Added DBX shortcut and notes; persist portable.dbx marker so portable mode survives updates.
