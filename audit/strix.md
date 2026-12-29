# strix

上游仓库：https://github.com/usestrix/strix

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/usestrix/strix/releases/tag/v1.8.1
- Windows 安装说明: https://github.com/usestrix/strix#installation--first-scan
- 安装脚本: https://strix.ai/install
- 资产直链:
  - https://github.com/usestrix/strix/releases/download/v1.8.1/strix-1.8.1-windows-x86_64.zip

- version: 1.8.1
- 资产：
  - `strix-1.8.1-windows-x86_64.zip` size=142545665 sha256=`31bc1e10863d31a3bf469b6eff49ce80bc1bda9250d95d7582ce3cffddf929d0` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `strix-1.8.1-windows-x86_64.zip` total_files=1
    - `strix-1.8.1-windows-x86_64.exe`
- 验证 bin: `["strix-1.8.1-windows-x86_64.exe"]`
- extract_dir: `[]`
- 官方安装方式：curl -sSL https://strix.ai/install | bash, or pipx/uv/pip install strix-agent; requires Docker running and an LLM API key.
- 安装脚本行为：Installer sets up the Python package; Windows zip contains a single strix-<ver>-windows-x86_64.exe. Runs scans in Docker containers.
- 结论：fixed。bin was stale strix-1.0.4-windows-x86_64.exe (version 1.8.1) - fixed and autoupdate now templates bin; suggest docker; notes on Docker + LLM key prerequisites. Listing via zip central directory, hash via asset digest.
