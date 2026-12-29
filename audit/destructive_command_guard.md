# destructive_command_guard

Upstream: [Dicklesworthstone/destructive_command_guard](https://github.com/Dicklesworthstone/destructive_command_guard)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Dicklesworthstone/destructive_command_guard/releases/tag/v0.18.1
- Windows 安装说明: https://github.com/Dicklesworthstone/destructive_command_guard/blob/HEAD/docs/windows.md#verified-release-installation
- 安装脚本: https://github.com/Dicklesworthstone/destructive_command_guard/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/Dicklesworthstone/destructive_command_guard/releases/download/v0.18.1/dcg-aarch64-pc-windows-msvc.zip
  - https://github.com/Dicklesworthstone/destructive_command_guard/releases/download/v0.18.1/dcg-x86_64-pc-windows-msvc.zip


- Version: 0.18.1
- Assets:
  - `dcg-aarch64-pc-windows-msvc.zip` (arm64, 9767003 bytes, sha256 `9c0dfc8182b0ede3f73378c0d371cf0206a22c495e79d7673419ebe8ae8d849f`, hash_source: asset_digest)
  - `dcg-x86_64-pc-windows-msvc.zip` (64bit, 10288484 bytes, sha256 `f55445a48427574e6d57ea1bf325d943ebde565e425976579a786ff3ec4dd6a3`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=1):
  - `dcg.exe`
- bin: `{"arm64": "dcg.exe", "64bit": "dcg.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Official: install.ps1 (irm|iex) or release zip with dcg.exe.
- Install script notes: install.ps1 installs dcg.exe to ~/.local/bin, edits user PATH and by default merges PreToolUse hooks into detected agent configs (Claude Code/Codex/Cursor/Hermes; -NoConfigure skips). uninstall.ps1 removes hooks/binary. No hardcoded credentials found in either script.
- Conclusion: **fixed** - Added notes: Scoop installs binary only, hook configuration is not done automatically.
