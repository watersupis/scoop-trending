# OpenResearch

Upstream: https://github.com/alphaXiv/OpenResearch

## 2026-12-29 — fixed

- Version: 0.3.0
- Assets:
- `openresearch-cli-x86_64-pc-windows-msvc.zip` (49264875 bytes) sha256 `7c35d5cc491c025ecf3249adb022f757b7ef0496cc1c6502992542321dde6dfc` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `LICENSE`
- `orx.exe`
- `README.md`
- Verified bin: orx.exe
- Verified extract_dir: none (zip root)
- Official install: cargo-dist installer.ps1 or release zip for CLI; desktop Setup.exe separate.
- Install script notes: openresearch-cli-installer.ps1 (cargo-dist) downloads zip, installs to %LOCALAPPDATA%\openresearch-cli and edits user PATH registry key; Scoop shim replaces that. No hardcoded credentials.
- Conclusion: fixed. Verified zip/hash/bin by download; added notes (CLI vs desktop, telemetry opt-out).
