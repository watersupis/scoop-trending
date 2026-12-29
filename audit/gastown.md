# gastown

Upstream: [gastownhall/gastown](https://github.com/gastownhall/gastown)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/gastownhall/gastown/releases/tag/v1.2.1
- Windows 安装说明: https://github.com/gastownhall/gastown#install-gt-on-windows
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/gastownhall/gastown/releases/download/v1.2.1/gastown_1.2.1_windows_amd64.zip


- Version: 1.2.1
- Assets:
  - `gastown_1.2.1_windows_amd64.zip` (-, 14039707 bytes, sha256 `da0b24860f227f31405c67540af539fee5d06b9fda93b674b7b87ff2a0bcd4d6`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=3):
  - `LICENSE`
  - `README.md`
  - `gt.exe`
- bin: `"gt.exe"`
- extract_dir: `null`
- Official install: Official Windows path: go install gt + bd, with Dolt installed separately; macOS brew, or Docker. Release zip with gt.exe used here.
- Install script notes: No Windows installer. Native prerequisites: Git 2.20+, Beads (bd) 0.57+, Dolt, tmux 3.0+ for gt up, an agent CLI (Claude Code default), sqlite3.
- Conclusion: **fixed** - Added suggest Git and notes listing prerequisites.
