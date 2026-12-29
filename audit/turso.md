# turso

Upstream: https://github.com/tursodatabase/turso

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/tursodatabase/turso/releases/tag/v0.8.4
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: https://github.com/tursodatabase/turso/releases/download/v0.8.4/turso_cli-installer.ps1
- 资产直链:
  - https://github.com/tursodatabase/turso/releases/download/v0.8.4/turso_cli-x86_64-pc-windows-msvc.zip
  - https://github.com/tursodatabase/turso/releases/download/v0.8.4/turso_cli-aarch64-pc-windows-msvc.zip

- Version: 0.8.4
- Assets:
  - `turso_cli-x86_64-pc-windows-msvc.zip` (8096412 bytes) sha256 `23790a5266e318f78ec859f940e96330936e94a0d19dc6b2ecc9777b05bdcbe9` (hash_source: asset_digest)
  - `turso_cli-aarch64-pc-windows-msvc.zip` (7589298 bytes) sha256 `45b0fa1cb7ad4cf236f3b3186072413603a81cfcc70f764501c9f8cc2e1ec532` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `tursodb.exe`
  - total_files: 1
- Verified bin: tursodb.exe
- Verified extract_dir: none (zip root)
- Official install: cargo-dist install.ps1 or release zip.
- Install script notes: install.ps1 installs to ~/.cargo/bin and edits user PATH; Scoop shim replaces that (already in notes).
- Conclusion: ok. Quick recheck: digests match, bin/arch correct. No change.
