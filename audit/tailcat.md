# tailcat

Upstream: https://github.com/tailscale/tailcat

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/tailscale/tailcat/releases/tag/v0.8.0
- Windows 安装说明: https://github.com/tailscale/tailcat/blob/HEAD/INSTALL.md#scoop-windows
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/tailscale/tailcat/releases/download/v0.8.0/tailcat_0.8.0_windows_amd64.zip
  - https://github.com/tailscale/tailcat/releases/download/v0.8.0/tailcat_0.8.0_windows_arm64.zip

- Version: 0.8.0
- Assets:
  - `tailcat_0.8.0_windows_amd64.zip` (7781298 bytes) sha256 `55d8c33f474fb2ecac31bc433ab9d713844e2bf80605737b1de9448ada747243` (hash_source: download)
  - `tailcat_0.8.0_windows_arm64.zip` (6983702 bytes) sha256 `1bb88a250ba02a12b4d07cdd372cb8465991ef7dc85f2af1b5b3f649956344eb` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
  - `LICENSE`
  - `README.md`
  - `tailcat.exe`
  - total_files: 3
- Verified bin: tailcat.exe
- Verified extract_dir: none (zip root)
- Official install: Prebuilt Windows zip (amd64/arm64) per INSTALL.md; also Scoop main bucket.
- Install script notes: No install script; static binary, no registry/PATH/service writes.
- Conclusion: ok. Downloaded both zips, sha256 and bin verified. No change.
