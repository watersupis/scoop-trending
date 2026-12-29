# restic

上游仓库：https://github.com/restic/restic

## 2026-12-29 审核

- version: 0.20.0
- 资产：
  - `restic_0.20.0_windows_amd64.zip` size=13944434 sha256=`bba9061c3dce081701ab353ec8cb73a78be73b71a538aad560f2d1067602b7fe` hash_source=download
  - `restic_0.20.0_windows_386.zip` size=13531064 sha256=`ab849c4e351af2a2d9b96722668f8779ba6b38e7ef29cfa5c67d14d9b2cdcc2d` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `restic_0.20.0_windows_amd64.zip` total_files=1
    - `restic_0.20.0_windows_amd64.exe`
  - `restic_0.20.0_windows_386.zip` total_files=1
    - `restic_0.20.0_windows_386.exe`
- 验证 bin: `[[["restic_0.20.0_windows_amd64.exe", "restic"]], [["restic_0.20.0_windows_386.exe", "restic"]]]`
- extract_dir: `[]`
- 官方安装方式：Portable zip with single version-named exe; docs at restic.readthedocs.io.
- 安装脚本行为：No installer/PATH/registry; repository data lives where the user points restic.
- 结论：ok。None. Quick recheck: both arch zips downloaded, exe names and hashes match, autoupdate bin templating correct.
