# tailwindcss

Upstream: https://github.com/tailwindlabs/tailwindcss

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/tailwindlabs/tailwindcss/releases/tag/v4.3.5
- Windows 安装说明: https://tailwindcss.com/docs/installation/tailwind-cli
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/tailwindlabs/tailwindcss/releases/download/v4.3.5/tailwindcss-windows-x64.exe

- Version: 4.3.5
- Assets:
  - `tailwindcss-windows-x64.exe` (111161344 bytes) sha256 `2803583268c53f4713e89943e211081fddb186c0a4a7d07b5c342c6ae853ec95` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `tailwindcss.exe (bare exe, PE x64 verified)`
  - total_files: 1
- Verified bin: tailwindcss.exe
- Verified extract_dir: none (bare exe)
- Official install: Standalone CLI exe from GitHub releases (only Windows x64 published); framework normally via npm.
- Install script notes: No install script; single-file CLI.
- Conclusion: fixed. Wrapped into architecture.64bit (only Windows asset is x64).
