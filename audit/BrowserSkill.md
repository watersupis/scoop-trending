# BrowserSkill

Upstream: https://github.com/Tencent/BrowserSkill

## 2026-12-29

- Version: 0.7.1
- Conclusion: fixed
- Assets:
  - `bsk-v0.7.1-x86_64-pc-windows-msvc.zip` (default, 10831518 bytes, sha256 `d03b674b8051bf9fb20419030600d53dbf1efa46ea4bdbf2291e44b6c53ec7a2`, hash_source=download)
- File listing (top level / bin layer):
  - `bsk.exe`
- Verified bin: `"bsk.exe"`
- Verified extract_dir: `null`
- Official install: irm install.ps1 | iex (Windows) or curl install.sh, plus browser extension (Chrome/Edge stores, Firefox build) and 'bsk install-skill' for the agent harness.
- Install script notes: install.ps1 read in full: downloads bsk zip from GitHub Releases, verifies sha256 against version.json, extracts bsk.exe to ~/.local/bin (BSK_INSTALL_DIR), stops a running daemon first, prepends install dir to user PATH and ~/.bashrc, no registry/service/admin. Daemon state in ~/.bsk.
- Changes: Zip downloaded: single bsk.exe at root, sha256 matches, bin correct. Added notes: extension + install-skill + bsk doctor required, daemon state ~/.bsk, installer PATH behavior replaced by shim.
- Commit: {"commit": "7e1887c13f2ef517f4ec216b7b7d69f71e9daab5"}
