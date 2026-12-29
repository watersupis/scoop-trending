# optimizerDuck

上游仓库：https://github.com/itsfatduck/optimizerDuck

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/itsfatduck/optimizerDuck/releases/tag/v2.30.0
- Windows 安装说明: https://github.com/itsfatduck/optimizerDuck#quick-start
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/itsfatduck/optimizerDuck/releases/download/v2.30.0/optimizerDuck-Windows-x64-2.30.0.exe
  - https://github.com/itsfatduck/optimizerDuck/releases/download/v2.30.0/optimizerDuck-Windows-arm64-2.30.0.exe

- version: 2.30.0
- 资产：
  - `optimizerDuck-Windows-x64-2.30.0.exe` size=74842149 sha256=`5051fcd9d0c96f9712726692ed3f2aead8f5366393cdf6e41164a537a5b08fc4` hash_source=asset_digest
  - `optimizerDuck-Windows-arm64-2.30.0.exe` size=70317263 sha256=`de43e2bd2cbd7c079a0b55df36b064ca2f9a75549985eec8237d17abc8e09c9f` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `optimizerDuck-Windows-x64-2.30.0.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
  - `optimizerDuck-Windows-arm64-2.30.0.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
- 验证 bin: `["optimizerDuck.exe", "optimizerDuck.exe"]`
- extract_dir: `[]`
- 官方安装方式：Download the exe from GitHub Releases and run directly, no installation; x64 and arm64 builds.
- 安装脚本行为：Single portable exe (self-contained .NET); applying optimizations writes registry/system settings and needs administrator rights; upstream advises a restore point first. No installer/PATH/shortcut.
- 结论：fixed。Added missing arm64 architecture; shortcut; notes on admin rights and restore point. Hashes via asset digest (single-exe assets).
