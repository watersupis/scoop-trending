# ruff

上游仓库：https://github.com/astral-sh/ruff

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/astral-sh/ruff/releases/tag/0.17.8
- Windows 安装说明: https://github.com/astral-sh/ruff#installation
- 安装脚本: https://astral.sh/ruff/install.ps1
- 资产直链:
  - https://github.com/astral-sh/ruff/releases/download/0.17.8/ruff-x86_64-pc-windows-msvc.zip
  - https://github.com/astral-sh/ruff/releases/download/0.17.8/ruff-aarch64-pc-windows-msvc.zip
  - https://github.com/astral-sh/ruff/releases/download/0.17.8/ruff-i686-pc-windows-msvc.zip

- version: 0.17.8
- 资产：
  - `ruff-x86_64-pc-windows-msvc.zip` size=10436119 sha256=`ed862f3aa59beac013c20006dc283b2b8db9ffe2eae04d2fbe36e2ada9c2bed0` hash_source=download
  - `ruff-aarch64-pc-windows-msvc.zip` size=9918919 sha256=`fddc23e264ebc264a3cb9bd756de5790aebf207537a21c29b135e8895dedf6b3` hash_source=download
  - `ruff-i686-pc-windows-msvc.zip` size=9974690 sha256=`2683c47a63884575880caa724caa4f7392f50bdcb9f27bfac17f773ff2772649` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `ruff-x86_64-pc-windows-msvc.zip` total_files=1
    - `ruff.exe`
  - `ruff-aarch64-pc-windows-msvc.zip` total_files=1
    - `ruff.exe`
  - `ruff-i686-pc-windows-msvc.zip` total_files=1
    - `ruff.exe`
- 验证 bin: `["ruff.exe", "ruff.exe", "ruff.exe"]`
- extract_dir: `[]`
- 官方安装方式：uv/pip/pipx install ruff, or irm https://astral.sh/ruff/install.ps1 | iex; standalone release zips per arch.
- 安装脚本行为：install.ps1 (cargo-dist) installs to ~/.local/bin and edits PATH. Release zips contain a single ruff.exe.
- 结论：fixed。Added missing 64bit (ruff-x86_64-pc-windows-msvc.zip) - manifest previously had only arm64+32bit, so x64 Windows got the 32bit build. All three zips downloaded, hashes verified.
