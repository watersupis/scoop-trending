# cmux

Upstream: [manaflow-ai/cmux](https://github.com/manaflow-ai/cmux)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/manaflow-ai/cmux/releases/tag/v0.65.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/manaflow-ai/cmux/releases/download/v0.65.0/gettext-0.24.tar.gz


- Version: 0.65.0
- Assets:
  - `gettext-0.24.tar.gz` (-, 27367136 bytes, sha256 `c918503d593d70daf4844d175a13d816afacb667c06fba1ec9dcd5002c1518b7`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=10):
  - `cmux-macos.dmg`
  - `cmuxd-remote-darwin-amd64`
  - `cmuxd-remote-darwin-arm64`
  - `cmuxd-remote-linux-amd64`
  - `cmuxd-remote-linux-arm64`
  - `gettext-0.24.tar.gz (vendored source, old asset)`
- bin: `null`
- extract_dir: `null`
- Official install: macOS only: DMG download or brew install --cask cmux. No Windows build exists.
- Install script notes: No Windows installer; release assets are cmux-macos.dmg, darwin/linux cmuxd-remote helpers and a vendored gettext-0.24.tar.gz source bundle. Old bin pointed at a gettext test exe inside that source tarball.
- Conclusion: **deprecated** - Moved to deprecated/: macOS-only app, no Windows binary.
