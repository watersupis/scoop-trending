# rusty-teams

上游仓库：https://github.com/danieldaeschle/rusty-teams

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/danieldaeschle/rusty-teams/releases/tag/v0.12.0
- Windows 安装说明: https://github.com/danieldaeschle/rusty-teams#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/danieldaeschle/rusty-teams/releases/download/v0.12.0/rusty-teams-0.12.0-windows-amd64.exe
  - https://github.com/danieldaeschle/rusty-teams/releases/download/v0.12.0/rusty-teams-0.12.0-windows-arm64.exe

- version: 0.12.0
- 资产：
  - `rusty-teams-0.12.0-windows-amd64.exe` size=201775616 sha256=`e20d1cc6bac6d3ba6e0efcb5be85e4acba5305fa756ac5c1843f835628cb34a5` hash_source=asset_digest
  - `rusty-teams-0.12.0-windows-arm64.exe` size=165754880 sha256=`62cdee2c33a316a55c517c2cfeb242cc39ec6ce978c00a067747ed032a914fab` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `rusty-teams-0.12.0-windows-amd64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
  - `rusty-teams-0.12.0-windows-arm64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
- 验证 bin: `["rusty-teams.exe", "rusty-teams.exe"]`
- extract_dir: `[]`
- 官方安装方式：Download the Windows exe from GitHub Releases and run (native Teams chat client).
- 安装脚本行为：Single portable exe per arch; no installer/registry/PATH. Signs in to Microsoft Teams account in-app.
- 结论：fixed。Shortcut added; notes. Hashes via asset digest (single-exe assets, 201MB/165MB).
