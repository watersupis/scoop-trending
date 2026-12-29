# MoneyPrinterTurbo-portable

Upstream: https://github.com/harry0703/MoneyPrinterTurbo

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/harry0703/MoneyPrinterTurbo/releases/tag/v1.3.14
- Windows 安装说明: https://github.com/harry0703/MoneyPrinterTurbo#下载桌面版
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/harry0703/MoneyPrinterTurbo/releases/download/v1.3.14/MoneyPrinterTurbo-Desktop-windows-x64.zip

- Version: 1.3.14
- Conclusion: fixed
- Assets:
  - `MoneyPrinterTurbo-Desktop-windows-x64.zip` (default, 455725534 bytes, sha256 `fc98883fbf5f9e03021ff1b17cd64a0e2ced018cb029f83a4b1a165c2fe5ed1a`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=25294):
  - `MoneyPrinterTurbo/`
  - `MoneyPrinterTurbo/MoneyPrinterTurbo.exe`
  - `MoneyPrinterTurbo/backend.py`
  - `MoneyPrinterTurbo/vcruntime140.dll (+ other VC runtime dlls)`
- Verified bin: `"MoneyPrinterTurbo.exe"`
- Verified extract_dir: `"MoneyPrinterTurbo"`
- Official install: Desktop edition zip from Releases (unzip, run MoneyPrinterTurbo.exe); also pip package 'mpt', uv source deploy, Docker, Colab.
- Install script notes: webui.bat (source/portable launcher) picks .venv or lib/python python, else uv/streamlit, binds 127.0.0.1:8501+. Desktop zip listed via central directory (25294 files): MoneyPrinterTurbo/{MoneyPrinterTurbo.exe, backend.py, VC runtime dlls, ...}. Config/generated files default to %LOCALAPPDATA%\MoneyPrinterTurbo (MPT_HOME overrides).
- Changes: Old manifest pinned 1.2.9 MoneyPrinterTurbo-Portable-Windows-1.2.9.7z (979MB, no bin) - that asset line was discontinued; current release ships MoneyPrinterTurbo-Desktop-windows-x64.zip. Bumped to 1.3.14 desktop zip, extract_dir MoneyPrinterTurbo, bin+shortcut MoneyPrinterTurbo.exe, notes (API keys, data dir). Hash from GitHub asset digest; contents via central directory.
- Commit: {"commit": "b549d06794996f603168f5ede68bb2c51cffc493"}
