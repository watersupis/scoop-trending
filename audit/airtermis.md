# airtermis

Upstream: https://github.com/watersupis/AirTermis

## 2026-12-31 — renamed OxTermis → AirTermis

### 证据链接

- 新仓库: https://github.com/watersupis/AirTermis
- 审计版本 release: https://github.com/watersupis/AirTermis/releases/tag/v1.0.0
- Windows 安装说明: 上游无 Windows 安装说明 (README has Build & Run from Source: https://github.com/watersupis/AirTermis#build--run-from-source ; Download link points to releases)
- 安装脚本: 无安装脚本; packaging workflow https://github.com/watersupis/AirTermis/blob/HEAD/.github/workflows/windows-release.yml
- 资产直链:
  - https://github.com/watersupis/AirTermis/releases/download/v1.0.0/oxtermis-1.0.0-win-x64.zip

- Version: 1.0.0（未变）
- 上游仓库由 watersupis/OxTermis 改名为 watersupis/AirTermis（用户定名，2026-12-31）；release 资产文件名未变，仍为 `oxtermis-1.0.0-win-x64.zip`（31644554 bytes，sha256 `37f874110c1a790f3f6f795d2b83337f44a5dbf17f7f05280c7b0bbd98271c6b`，与改名前一致，据 GitHub asset digest 核对，未重新下载），包内仍为 `oxtermis.exe`、`oxtermis-sftp.exe`、`oxtermis-mcp.exe`，bin 不变。
- Changes: bucket/oxtermis.json 改名为 bucket/airtermis.json；homepage/checkver/autoupdate/资产 URL 改新仓库地址；shortcuts 改 AirTermis + AirTermis SFTP；notes 说明改名、资产/bin 仍为 oxtermis*、配置仍 ~/.oxtermis。audit/oxtermis.md 改名为 audit/airtermis.md，历史记录保留在下方。
- Conclusion: **ok** — 改名同步完成。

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

