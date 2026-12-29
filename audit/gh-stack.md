# gh-stack

Upstream: [github/gh-stack](https://github.com/github/gh-stack)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/github/gh-stack/releases/tag/v0.3.0
- Windows 安装说明: https://github.com/github/gh-stack#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/github/gh-stack/releases/download/v0.3.0/windows-386.exe
  - https://github.com/github/gh-stack/releases/download/v0.3.0/windows-amd64.exe
  - https://github.com/github/gh-stack/releases/download/v0.3.0/windows-arm64.exe


- Version: 0.3.0
- Assets:
  - `windows-386.exe` (32bit, 26206720 bytes, sha256 `2421864f27c3b6b59d6113d723bf674730490f7a6580865342db7b2921672256`, hash_source: asset_digest)
  - `windows-amd64.exe` (64bit, 27477504 bytes, sha256 `54b89068a1773d0e8d5a6a134aa152aedc3672f7f55888e50e448e6eeab9565f`, hash_source: asset_digest)
  - `windows-arm64.exe` (arm64, 25442816 bytes, sha256 `4eb495831abdb338e441e40b09fb8d652362b5fd2938d1b8503a7ecd08ce77a7`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=3):
  - `windows-386.exe`
  - `windows-amd64.exe (MZ header verified)`
  - `windows-arm64.exe`
- bin: `{"32bit": "gh-stack.exe", "64bit": "gh-stack.exe", "arm64": "gh-stack.exe"}`
- extract_dir: `{"32bit": null, "64bit": null, "arm64": null}`
- Official install: Official: gh extension install github/gh-stack (requires GitHub CLI v2.0+ and Git 2.36+).
- Install script notes: Release assets are bare per-platform binaries (windows-<arch>.exe). As a gh extension the binary must live in gh's extensions dir to run as `gh stack`; Scoop shim provides `gh-stack` directly. State in gh-stack/state.yml under gh state dir.
- Conclusion: **fixed** - Added suggest GitHub CLI + Git and notes on extension vs shim usage.
