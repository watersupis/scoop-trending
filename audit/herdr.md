# herdr

Upstream: [herdrdev/herdr](https://github.com/herdrdev/herdr)

## 2026-12-29

- Version: 0.9.5
- Assets:
  - `herdr-windows-x86_64.zip` (-, 10037141 bytes, sha256 `d2c6c9c971c43a0bfdde8c692a9a1a7a45c3e4807cd01ae45662b4734fac1cbf`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=7):
  - `conpty/arm64/OpenConsole.exe`
  - `conpty/conpty.dll`
  - `conpty/herdr-conpty.json`
  - `conpty/x64/OpenConsole.exe`
  - `herdr.exe`
  - `THIRD-PARTY-NOTICES/Microsoft.Windows.Console.ConPTY-LICENSE.txt`
  - `THIRD-PARTY-NOTICES/Microsoft.Windows.Console.ConPTY-NOTICE.md`
- bin: `"herdr.exe"`
- extract_dir: `null`
- Official install: Official Windows: irm https://herdr.dev/install.ps1 | iex, or release zip herdr-windows-x86_64.zip.
- Install script notes: install.ps1 installs versioned releases under ~/.herdr, visible bin at %LOCALAPPDATA%\Programs\Herdr\bin, edits user PATH; zip contains herdr.exe + conpty/ (OpenConsole.exe, conpty.dll).
- Conclusion: **fixed** - Added notes; bin/listing/digest verified.
