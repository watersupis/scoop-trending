# VeraCrypt-portable

Upstream: https://github.com/veracrypt/VeraCrypt

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/veracrypt/VeraCrypt/releases/tag/VeraCrypt_1.26.31
- Windows 安装说明: https://veracrypt.io/en/Downloads.html
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/veracrypt/VeraCrypt/releases/download/VeraCrypt_1.26.31/VeraCrypt.Portable.1.26.31.exe


- Version: 1.26.31
- Assets:
- `VeraCrypt.Portable.1.26.31.exe` (44240112 bytes) sha256 `05712c10d0e27b88a2e16ae62b807a77afd2d11c48847fccb2e51d004bd4252b` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `single portable exe asset VeraCrypt.Portable.1.26.31.exe`
- Verified bin: VeraCrypt-portable.exe
- Verified extract_dir: none
- Official install: Setup exe/MSI for installed use, Portable exe for no-install use; Scoop uses Portable.
- Install script notes: No install script; portable exe self-extracts/runs, driver loading requires admin and signed .sys.
- Conclusion: fixed. Added shortcut and admin/driver notes. Hash matches asset digest; checkver/autoupdate templates verified against VeraCrypt_<version> tag scheme.
