# oxtermis

Upstream: https://github.com/watersupis/OxTermis

## 2026-12-29 — added (user's own project, user-requested)

### 证据链接

- 审计版本 release: https://github.com/watersupis/OxTermis/releases/tag/v1.0.0
- Windows 安装说明: 上游无 Windows 安装说明 (README has Build & Run from Source: https://github.com/watersupis/OxTermis#build--run-from-source ; Download link points to releases)
- 安装脚本: 无安装脚本; packaging workflow https://github.com/watersupis/OxTermis/blob/HEAD/.github/workflows/windows-release.yml
- 资产直链:
  - https://github.com/watersupis/OxTermis/releases/download/v1.0.0/oxtermis-1.0.0-win-x64.zip

- Version: 1.0.0
- Assets (downloaded, sha256 matches GitHub asset digest):
  - `oxtermis-1.0.0-win-x64.zip` (64bit, 31644554 bytes, sha256 `37f874110c1a790f3f6f795d2b83337f44a5dbf17f7f05280c7b0bbd98271c6b`, hash_source: download)
- File listing (total_files=3): `oxtermis.exe`, `oxtermis-sftp.exe`, `oxtermis-mcp.exe`
- bin: all three; extract_dir: none; shortcuts OxTermis + OxTermis SFTP
- Official install: download win-x64 zip from releases and unzip (workflow: cargo build --release --bins, zip the three exes). Config/data ~/.oxtermis shared by all three. No installer, no registry/PATH writes, no hardcoded credentials in packaging workflow.
- Conclusion: **ok** — added bucket/oxtermis.json, 64bit only (no Windows arm64 upstream).

