# dbx-portable

Upstream: [t8y2/dbx](https://github.com/t8y2/dbx)
## 2026-12-29 — 0.6.86 re-audit (user-requested add; already in bucket as dbx-portable)

### 证据链接

- 审计版本 release: https://github.com/t8y2/dbx/releases/tag/v0.6.86
- Windows 安装说明: https://github.com/t8y2/dbx#install
- 安装脚本: https://github.com/t8y2/dbx/blob/HEAD/src-tauri/windows/nsis/installer.nsi (setup exe only; portable zip has no installer)
- 资产直链:
  - https://github.com/t8y2/dbx/releases/download/v0.6.86/DBX_0.6.86_x64-portable.zip
  - https://github.com/t8y2/dbx/releases/download/v0.6.86/DBX_0.6.86_arm64-portable.zip

- Version: 0.6.86
- Assets (both downloaded, sha256 matches GitHub asset digest):
  - `DBX_0.6.86_x64-portable.zip` (64bit, 49406920 bytes, sha256 `2aecf75487f0c3d6af9d34019d6a545719f883edab8de66f61c31ab178a7efa9`, hash_source: download)
  - `DBX_0.6.86_arm64-portable.zip` (arm64, 47213439 bytes, sha256 `04cf6896aa0f5a72bbd953a7fa82c0a8bf006c3d87df2f61477585754599fe1e`, hash_source: download)
- File listing (total_files=6, both arches): `DBX.exe`, `LICENSE`, `NOTICE`, `portable-update.json`, `portable.dbx`, `README.md`
- bin: `DBX.exe`; extract_dir: none
- Official install: Releases page / setup exe / portable zip / winget `t8y2.dbx` / upstream Scoop bucket `t8y2/scoop-bucket` (its manifest runs the NSIS setup with /S /D=$dir). README: Windows portable data in `data` directory next to DBX.exe.
- Install script notes: tauri.conf.json NSIS currentUser, file associations sql/db/sqlite/duckdb, dbx:// deep link — installer-only, not reproduced; portable zip needs none. No hardcoded credentials found.
- Conclusion: **fixed** — already in bucket as dbx-portable (deprecated/dbx is the installer variant, notes added pointing here); persist now `data` + `portable.dbx`, description cleaned.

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
