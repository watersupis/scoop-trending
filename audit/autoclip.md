# autoclip

Upstream: https://github.com/zhouxiaoka/autoclip

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/zhouxiaoka/autoclip/releases/tag/v1.8.4
- Windows 安装说明: https://github.com/zhouxiaoka/autoclip#1-desktop-app
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/zhouxiaoka/autoclip/releases/download/v1.8.4/AutoClip.Desktop_1.8.4_x64-setup.exe


- Version: 1.8.4
- Assets:
- `AutoClip.Desktop_1.8.4_x64-setup.exe` (228118413 bytes) sha256 `b3ab8516643a9d60401a437e7e4039b3b8e74b5d522f3edd7892a9e46ce11125` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `NSIS setup extracted via #/dl.7z; pre_install removes $PLUGINSDIR and uninstall.exe; bin autoclip-desktop.exe (verified in recent deep audit, not re-downloaded)`
- Verified bin: autoclip-desktop.exe
- Verified extract_dir: none (NSIS extraction)
- Official install: Tauri desktop NSIS installer from releases; Scoop extracts it portably.
- Install script notes: NSIS installer; manifest pre_install cleans installer leftovers, shortcuts set.
- Conclusion: ok. Quick recheck after recent fix: hash matches asset digest, NSIS dl.7z pattern and bin/shortcuts correct. No change, no re-download.
