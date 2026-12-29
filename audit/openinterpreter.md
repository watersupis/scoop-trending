# openinterpreter

上游仓库：https://github.com/openinterpreter/openinterpreter

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/openinterpreter/openinterpreter/releases/tag/rust-v0.0.71
- Windows 安装说明: https://github.com/openinterpreter/openinterpreter#installation
- 安装脚本: https://www.openinterpreter.com/install.ps1
- 资产直链:
  - https://github.com/openinterpreter/openinterpreter/releases/download/rust-v0.0.71/open-interpreter-package-aarch64-pc-windows-msvc.tar.gz
  - https://github.com/openinterpreter/openinterpreter/releases/download/rust-v0.0.71/open-interpreter-package-x86_64-pc-windows-msvc.tar.gz

- version: 0.0.71
- 资产：
  - `open-interpreter-package-aarch64-pc-windows-msvc.tar.gz` size=241641612 sha256=`95482bbc8f78cc1594721b9fadc792a92dcc6efc2ef521da11e8a9cd10dc65de` hash_source=asset_digest
  - `open-interpreter-package-x86_64-pc-windows-msvc.tar.gz` size=262429719 sha256=`c0abefdaa4ab59672b7e2d2a768f526e428976c1b5ed9f8b558ab17f2e809114` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `open-interpreter-package-aarch64-pc-windows-msvc.tar.gz` total_files=1
    - `(tar.gz not fully downloaded; hash via asset digest)`
  - `open-interpreter-package-x86_64-pc-windows-msvc.tar.gz` total_files=10
    - `bin`
    - `bin/codex-code-mode-host.exe`
    - `bin/i.exe`
    - `bin/interpreter.exe`
    - `codex-package.json`
    - `codex-path`
    - `codex-path/rg.exe`
    - `codex-resources`
    - `codex-resources/codex-command-runner.exe`
    - `codex-resources/codex-windows-sandbox-setup.exe`
- 验证 bin: `[["bin/i.exe", "bin/interpreter.exe"], ["bin/i.exe", "bin/interpreter.exe"]]`
- extract_dir: `[]`
- 官方安装方式：irm https://www.openinterpreter.com/install.ps1 | iex on Windows; then run i / interpreter. Current release is a standalone Rust binary (codex-derived), no Python needed.
- 安装脚本行为：install.ps1 downloads the release package tar.gz, verifies SHA256 digest, installs to %LOCALAPPDATA%\Programs\Open Interpreter\bin, prepends user PATH, config in ~/.openinterpreter. No admin, no registry beyond PATH.
- 结论：fixed。bin alias interpreter added next to i.exe; notes: standalone Rust build, Python not required, config dir. 64bit package downloaded and listed; arm64 hash via asset digest.
