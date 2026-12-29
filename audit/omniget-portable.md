# omniget-portable

上游仓库：https://github.com/tonhowtf/omniget

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/tonhowtf/omniget/releases/tag/v1.0.5
- Windows 安装说明: https://github.com/tonhowtf/omniget#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/tonhowtf/omniget/releases/download/v1.0.5/omniget_1.0.5_x64-portable.zip

- version: 1.0.5
- 资产：
  - `omniget_1.0.5_x64-portable.zip` size=90211507 sha256=`bea913b6ed87192f47ba4f40ddae696c1d24304697ce9d35f10654da5e67f95a` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `omniget_1.0.5_x64-portable.zip` total_files=1
    - `omniget.exe`
- 验证 bin: `["omniget.exe"]`
- extract_dir: `[]`
- 官方安装方式：Windows: .exe/.msi installer or portable zip; portable mode via portable.txt next to exe keeping data in ./data.
- 安装脚本行为：Tauri installer (NSIS setup.exe / MSI) installs per-user with shortcuts; portable zip is a single omniget.exe. Asset renamed at 1.0.5: omniget_0.9.2_x64-portable.exe -> omniget_1.0.5_x64-portable.zip, so old autoupdate template would 404.
- 结论：fixed。Updated 0.9.2 -> 1.0.5 portable.zip (downloaded, sha256 verified, contains omniget.exe); bin omniget.exe + shortcut; post_install creates portable.txt and persist=data so settings/cookies/tools survive updates; autoupdate template fixed to -portable.zip. Not a duplicate of omniget: that is the CLI, this is the desktop GUI.
