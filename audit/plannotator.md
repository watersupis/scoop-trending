# plannotator

上游仓库：https://github.com/backnotprop/plannotator

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/backnotprop/plannotator/releases/tag/v0.29.60
- Windows 安装说明: https://github.com/backnotprop/plannotator#install
- 安装脚本: https://plannotator.ai/install.ps1
- 资产直链:
  - https://github.com/backnotprop/plannotator/releases/download/v0.29.60/plannotator-win32-x64.exe
  - https://github.com/backnotprop/plannotator/releases/download/v0.29.60/plannotator-win32-arm64.exe

- version: 0.29.60
- 资产：
  - `plannotator-win32-x64.exe` size=225235456 sha256=`d3c582fa68f40eeb80be38ea55ec5f3267e5e2c899836d0de2346a6113584e0b` hash_source=asset_digest
  - `plannotator-win32-arm64.exe` size=210180096 sha256=`426d90c7a50a1e13406ce8bb1db5d6794ef8f88d6a48bfb8e74b37c972d1474d` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `plannotator-win32-x64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
  - `plannotator-win32-arm64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
- 验证 bin: `["plannotator.exe", "plannotator.exe"]`
- extract_dir: `[]`
- 官方安装方式：irm https://plannotator.ai/install.ps1 | iex installs plannotator binary plus agent hooks/skills/slash commands; --minimal installs binary only.
- 安装脚本行为：install.ps1 installs to %LOCALAPPDATA%\plannotator, edits PATH, writes config under ~/.plannotator and per-agent hook/skill files, may contact GitHub/npm. Release also has plannotator-paste-* helper exes; the main program is plannotator-win32-*.exe.
- 结论：fixed。Old manifest shipped only the paste helper as plannotator.exe. Switched to the real plannotator-win32-x64/arm64.exe assets with correct hashes (asset digest); notes that Scoop does not run the hook/skill setup.
