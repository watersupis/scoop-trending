# universal-android-debloater-next-generation

Upstream: https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation

## 2026-12-29 — fixed

- Version: 1.3.1
- Assets:
  - `uad-ng-windows.exe` (20219904 bytes) sha256 `fd0a0cf3fa9b3b1c3b0bac8f93c4a6f79b7e53b2860fc6bb1dfc5a75cd3afb67` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `universal-android-debloater-next-generation.exe (bare exe, PE x64 verified)`
  - total_files: 1
- Verified bin: universal-android-debloater-next-generation.exe
- Verified extract_dir: none (bare exe)
- Official install: Download uad-ng-windows.exe from releases; install ADB first (wiki Getting-started).
- Install script notes: Requires ADB on PATH + USB debugging + OEM USB driver; fetches package list and update checks from GitHub on launch; no Java needed.
- Conclusion: fixed. Wrapped 64bit; suggest extras/adb; shortcut; notes (ADB/driver/USB debugging).
