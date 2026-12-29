# coder

Upstream: [coder/coder](https://github.com/coder/coder)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/coder/coder/releases/tag/v2.39.9
- Windows 安装说明: https://github.com/coder/coder#quickstart
- 安装脚本: https://github.com/coder/coder/blob/HEAD/install.sh
- 资产直链:
  - https://github.com/coder/coder/releases/download/v2.39.9/coder_2.39.9_windows_amd64.zip
  - https://github.com/coder/coder/releases/download/v2.39.9/coder_2.39.9_windows_arm64.zip


- Version: 2.39.9
- Assets:
  - `coder_2.39.9_windows_amd64.zip` (64bit, 172196553 bytes, sha256 `3b2098fc483c4798916e239f90563d96137365801326a5fb054e14a815040d4c`, hash_source: asset_digest)
  - `coder_2.39.9_windows_arm64.zip` (arm64, 165185313 bytes, sha256 `f647f5b7d5ec4f92d425d82f94812c4818b0c7f6dcc62968d4802f9ed2aaf55c`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=4):
  - `LICENSE`
  - `LICENSE.enterprise`
  - `README.md`
  - `coder.exe`
- bin: `{"64bit": "coder.exe", "arm64": "coder.exe"}`
- extract_dir: `{"64bit": null, "arm64": null}`
- Official install: Official Windows: binary zip or installer exe from GitHub Releases (install.sh is Linux/macOS only).
- Install script notes: install.sh (Linux/macOS) downloads release binary; Windows zip contains coder.exe + LICENSE/README only. Server needs PostgreSQL 13+ for production, built-in DB for evaluation.
- Conclusion: **fixed** - Added missing 64bit (windows_amd64) architecture - only arm64 was present; added notes.
