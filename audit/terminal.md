# terminal

Upstream: https://github.com/microsoft/terminal

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/microsoft/terminal/releases/tag/v1.25.3551.0
- Windows 安装说明: https://github.com/microsoft/terminal#installing-and-running-windows-terminal
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/microsoft/terminal/releases/download/v1.25.3551.0/Microsoft.WindowsTerminal_1.25.3551.0_x64.zip
  - https://github.com/microsoft/terminal/releases/download/v1.25.3551.0/Microsoft.WindowsTerminal_1.25.3551.0_x86.zip
  - https://github.com/microsoft/terminal/releases/download/v1.25.3551.0/Microsoft.WindowsTerminal_1.25.3551.0_arm64.zip

- Version: 1.25.3551.0
- Assets:
  - `Microsoft.WindowsTerminal_1.25.3551.0_x64.zip` (12129669 bytes) sha256 `46ec9ce3b2a5ab413bd16136302b8213fd56a2ea7d5f94a9f6a3866ff31ede52` (hash_source: download)
  - `Microsoft.WindowsTerminal_1.25.3551.0_x86.zip` (10972160 bytes) sha256 `7d25631af8766a94261179d79248ec340f2d9178ad40b8cfcae943fb44fe252e` (hash_source: asset_digest)
  - `Microsoft.WindowsTerminal_1.25.3551.0_arm64.zip` (12247934 bytes) sha256 `af287833369cff29707c47591c644e7f56375a9c5cef8ce0382fdb040b4d6025` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
  - `terminal-1.25.3551.0/WindowsTerminal.exe`
  - `terminal-1.25.3551.0/wt.exe`
  - `terminal-1.25.3551.0/OpenConsole.exe`
  - `terminal-1.25.3551.0/*.dll, fonts, defaults.json (63 total)`
  - total_files: 63
- Verified bin: WindowsTerminal.exe, wt.exe
- Verified extract_dir: terminal-1.25.3551.0
- Official install: Microsoft Store recommended; msixbundle or portable zip from GitHub releases. Requires Windows 10 19041+.
- Install script notes: Portable mode via .portable marker keeps settings beside exe; msix install registers package/context menu.
- Conclusion: fixed. Added missing 64bit x64; bin now WindowsTerminal.exe+wt.exe; shortcut, persist .portable/settings, portable-marker installer script, vcredist suggest, notes.
