# zstd

Upstream: https://github.com/facebook/zstd

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/facebook/zstd/releases/tag/v1.6.0
- Windows 安装说明: https://github.com/facebook/zstd#visual-studio-windows
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/facebook/zstd/releases/download/v1.6.0/zstd-v1.6.0-win64.zip
  - https://github.com/facebook/zstd/releases/download/v1.6.0/zstd-v1.6.0-win32.zip

- Version: 1.6.0
- Assets:
  - `zstd-v1.6.0-win64.zip` (1560495 bytes) sha256 `d1b4337932739f4dca65c9e98517d1dc6724d6f378dfff2ebb0ead81b9e6d4f2` (hash_source: asset_digest)
  - `zstd-v1.6.0-win32.zip` (1570013 bytes) sha256 `22f3f40945660f832a427bdcb2e5113d681e4a342adf2196d31c81570248f537` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `zstd-v1.6.0-win64/zstd.exe`
- Verified bin: zstd.exe
- Verified extract_dir: zstd-v$version-win64 / -win32
- Official install: Official Windows zip releases (win64/win32).
- Install script notes: No install script; portable CLI.
- Conclusion: ok. Quick recheck: digests match, extract_dir/bin correct. No change.
