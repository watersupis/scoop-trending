# Lighthouse

Upstream: https://github.com/HarbourMasters/Lighthouse

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/HarbourMasters/Lighthouse/releases/tag/1.0.1
- Windows 安装说明: https://github.com/HarbourMasters/Lighthouse#quick-start
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/HarbourMasters/Lighthouse/releases/download/1.0.1/Lighthouse-Split-Rock-Bravo-Win64.zip

- Version: 1.0.1
- Conclusion: fixed
- Assets:
  - `Lighthouse-Split-Rock-Bravo-Win64.zip` (default, 33926167 bytes, sha256 `f9ff1f6a001f2994f170ec0e532ac2dae97ff2a8d4c5d41752b9983b16e6f0c0`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=15):
  - `config.yml`
  - `debug/Lighthouse.pdb`
  - `gamecontrollerdb.txt`
  - `Lighthouse.exe`
  - `lighthouse.o2r`
  - `readme.txt`
- Verified bin: `"Lighthouse.exe"`
- Verified extract_dir: `null`
- Official install: Download Win64 zip from Releases, extract, run lighthouse.exe and select your own Banjo-Kazooie ROM (.z64) to generate bk.o2r.
- Install script notes: No install script (run-clang-format.* are dev tools). Zip (15 files): Lighthouse.exe, lighthouse.o2r, config.yml, gamecontrollerdb.txt, assets/yaml/..., debug/Lighthouse.pdb, readme.txt. Saves/settings/mods/bk.o2r live beside the exe on Windows (SHIP_HOME overrides).
- Changes: Empty description filled. bin Lighthouse.exe verified in zip. Added shortcut, persist bk.o2r/lighthouse.cfg.json/mods, notes (own ROM required). checkver/autoupdate fixed: asset codename changes per release (Split-Rock-Bravo -> Montauk-Charlie in 1.2.2) - now captured as $matchCodename.
- Commit: {"commit": "53c70ea0282d998269e182910dad07b559df20b7"}
