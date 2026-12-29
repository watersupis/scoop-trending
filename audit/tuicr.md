# tuicr

Upstream: https://github.com/agavra/tuicr

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/agavra/tuicr/releases/tag/v0.31.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: https://tuicr.dev/install.sh
- 资产直链:
  - https://github.com/agavra/tuicr/releases/download/v0.31.0/tuicr-0.31.0-x86_64-pc-windows-msvc.zip

- Version: 0.31.0
- Assets:
  - `tuicr-0.31.0-x86_64-pc-windows-msvc.zip` (7341056 bytes) sha256 `45ab770607b9e28ef384bbd9a8a26f7125540554733b47812b88fc8e971cd8b2` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `tuicr.exe`
  - total_files: 1
- Verified bin: tuicr.exe
- Verified extract_dir: none (zip root)
- Official install: curl tuicr.dev/install.sh, brew, pacman, cargo; Windows x86_64 zip in releases.
- Install script notes: Config in config.toml; no registry/PATH writes by binary.
- Conclusion: fixed. Wrapped into architecture.64bit; added config/install notes.
