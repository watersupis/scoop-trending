# Strata-lite

Upstream: https://github.com/Niko1221/Strata

## 2026-12-29 — deprecated

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Windows 安装说明: https://github.com/Niko1221/Strata#install
- 安装脚本: https://github.com/Niko1221/Strata/releases/download/v0.2.28/install.ps1
- 资产直链:
  - https://github.com/Niko1221/Strata/releases/download/v0.2.28/strata-q4-lite-0.1.75.1-windows-x86_64-cuda-cuda12.tar.gz


- Version: 0.2.28
- Assets:
- `strata-q4-lite-0.1.75.1-windows-x86_64-cuda-cuda12.tar.gz` (1029183555 bytes) sha256 `59d8fa87abcdbda4cdd0793e05d4606ef7c95460de31346fe251672d38e7ed32` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `not downloaded (>500MB engine component tarball)`
- Verified bin: none
- Verified extract_dir: none
- Official install: Desktop app (winget/installer) or Terminal install.ps1; engine fetched per GPU on first model choice.
- Install script notes: install.ps1 unpacks Terminal to %LOCALAPPDATA%\Strata\terminal, adds bin to user PATH, no admin; engine/model downloaded later by strata launch.
- Conclusion: deprecated. Moved to deprecated/ as duplicate engine component of Strata; no standalone bin, broken autoupdate.
