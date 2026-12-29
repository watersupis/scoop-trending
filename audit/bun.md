# bun

Upstream: https://github.com/oven-sh/bun

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/oven-sh/bun/releases/tag/bun-v1.5.0
- Windows 安装说明: https://github.com/oven-sh/bun#install
- 安装脚本: https://bun.sh/install.ps1
- 资产直链:
  - https://github.com/oven-sh/bun/releases/download/bun-v1.5.0/bun-windows-x64.zip
  - https://github.com/oven-sh/bun/releases/download/bun-v1.5.0/bun-windows-aarch64.zip


- Version: 1.5.0
- Assets:
- `bun-windows-x64.zip` (81664439 bytes) sha256 `a0d14cdac6a3b97cb232fa0786fd371f2634241067e3e6b7f0ed73dcb3054511` (hash_source: asset_digest)
- `bun-windows-aarch64.zip` (77585480 bytes) sha256 `57487677cf4310a3770b6eab8758611cb267a40b50df5f13eefd0bcdff2e42c5` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `bun-windows-x64/bun.exe (standard archive layout; profile/baseline variants replaced)`
- Verified bin: bun.exe
- Verified extract_dir: bun-windows-x64 / bun-windows-aarch64
- Official install: powershell -c "irm bun.com/install.ps1|iex" or release zip; Scoop uses the standard release zip.
- Install script notes: Official install.ps1 installs to ~/.bun/bin and edits user PATH; Scoop shim replaces PATH edit. Profile builds are profiling variants, baseline is for CPUs without AVX2.
- Conclusion: fixed. Replaced x64-baseline-profile/arm64-profile assets (bin bun-profile.exe, ~310MB) with standard bun-windows-x64/aarch64 zips, bin bun.exe, extract_dir in manifest+autoupdate, notes.
