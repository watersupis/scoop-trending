# swc

Upstream: https://github.com/swc-project/swc

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/swc-project/swc/releases/tag/v1.16.32
- Windows 安装说明: https://swc.rs/docs/installation/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/swc-project/swc/releases/download/v1.16.32/swc-win32-x64-msvc.exe
  - https://github.com/swc-project/swc/releases/download/v1.16.32/swc-win32-ia32-msvc.exe
  - https://github.com/swc-project/swc/releases/download/v1.16.32/swc-win32-arm64-msvc.exe

- Version: 1.16.32
- Assets:
  - `swc-win32-x64-msvc.exe` (25130496 bytes) sha256 `3afb51a0ca5a60646f74aba73c6aff7b26e4d1c802a616987d4407449293bfe3` (hash_source: asset_digest)
  - `swc-win32-ia32-msvc.exe` (15905792 bytes) sha256 `9dc03451a714e955cdd6b2b87d62bca9ccbb6fa343d11044c829d0e48ad5370e` (hash_source: asset_digest)
  - `swc-win32-arm64-msvc.exe` (17593856 bytes) sha256 `2049355db94a76da914dd30f6a1da03a25083bea761a7695e7cc657480a9876b` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `swc.exe (bare exe per arch, PE machine x64/x86/arm64 verified)`
  - total_files: 1
- Verified bin: swc.exe
- Verified extract_dir: none (bare exe)
- Official install: npm @swc/core for JS library; standalone swc CLI exe in GitHub releases.
- Install script notes: No install script for CLI exe; .node addons in same release are library components, not the CLI.
- Conclusion: fixed. Added missing 64bit (x64) architecture + autoupdate; added notes distinguishing CLI from @swc/core npm library.
