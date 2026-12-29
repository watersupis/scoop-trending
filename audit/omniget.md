# omniget

上游仓库：https://github.com/tonhowtf/omniget

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/tonhowtf/omniget/releases/tag/v1.0.5
- Windows 安装说明: https://github.com/tonhowtf/omniget#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/tonhowtf/omniget/releases/download/v1.0.5/omniget-cli-1.0.5-x86_64-pc-windows-msvc.zip

- version: 1.0.5
- 资产：
  - `omniget-cli-1.0.5-x86_64-pc-windows-msvc.zip` size=25386432 sha256=`6bf7ca94d3b64729b86cced005daf67f7f1758a17fc3d7d241dd99de548a84ce` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `omniget-cli-1.0.5-x86_64-pc-windows-msvc.zip` total_files=4
    - `omniget-cli.exe`
    - `omniget-mcp.exe`
    - `omniget-gateway.exe`
    - `omniget-worker.exe`
- 验证 bin: `[["omniget-cli.exe", "omniget-mcp.exe", "omniget-gateway.exe", "omniget-worker.exe"]]`
- extract_dir: `[]`
- 官方安装方式：Desktop app via .exe/.msi installer or portable zip; separate CLI archive (this package) extracted and run as omniget-cli.exe.
- 安装脚本行为：No install script for the CLI zip; desktop installer is Tauri NSIS/MSI. CLI zip contains only omniget-cli/mcp/gateway/worker exes, no yt-dlp/ffmpeg bundled.
- 结论：fixed。Description corrected from desktop app to CLI (desktop is omniget-portable); bin now also shims omniget-mcp/gateway/worker which were in the zip but unshimmed; suggest yt-dlp+ffmpeg; notes added.
