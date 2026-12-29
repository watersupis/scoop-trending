# witr

Upstream: https://github.com/pranshuparmar/witr

## 2026-12-29 — ok

- Version: 0.5.0
- Assets:
  - `witr-windows-amd64.zip` (3301376 bytes) sha256 `58b7b627e6a3fb0e7626fd66c61b1a348af794aa119e503186d44a0b4cfeb9df` (hash_source: asset_digest)
  - `witr-windows-arm64.zip` (2966528 bytes) sha256 `4e579677f954dc97fa10d9b2b50043dd87ab1eaeda8aa3664794165bbb12857d` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `LICENSE`
  - `README.md`
  - `witr-licenses.txt`
  - `witr.exe`
  - total_files: 4
- Verified bin: witr.exe
- Verified extract_dir: none (zip root)
- Official install: irm install.ps1 | iex, winget, or release zip.
- Install script notes: install.ps1 verifies SHA256SUMS, extracts to %LOCALAPPDATA%\witr\bin, edits user PATH; Scoop shim replaces that. No credentials.
- Conclusion: ok. Verified zip listings/digests and install.ps1. No change.
