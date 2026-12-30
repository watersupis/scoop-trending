# Moltskin-Browser

Upstream: https://github.com/yushui2022/Moltskin-Browser

## 2026-12-30

### 证据链接

- 审计版本 release: https://github.com/yushui2022/Moltskin-Browser/releases/tag/v1.0.20
- Windows 安装说明: https://github.com/yushui2022/Moltskin-Browser#downloads-v1020 （README Downloads 表，Windows x64 便携 zip 与 Inno Setup 安装器）；另见 https://github.com/yushui2022/Moltskin-Browser/blob/main/WINDOWS_AGENT_GUIDE.md
- 安装脚本: 仓库无 install.ps1（根目录与 scripts/ 已查）；便携包内含 Setup.bat / Start Moltskin.bat（见下）
- 资产直链:
  - https://github.com/yushui2022/Moltskin-Browser/releases/download/v1.0.20/Moltskin-1.0.20-Windows-x64.zip

- Version: 1.0.20
- Conclusion: fixed
- Assets:
  - `Moltskin-1.0.20-Windows-x64.zip` (64bit, 261894100 bytes, sha256 `a43405ad9c2eca335e754a7c423ee7e39a6ba75704e6769f6b769b2fb57d358f`, hash_source=downloaded, 实测与 manifest 及 release 页 SHA-256 一致)
- File listing (top level / bin layer, 5965 entries total, zip 条目用反斜杠分隔):
  - `Moltskin-1.0.20-Windows-x64/Moltskin.exe` (202240 bytes, PE32+ GUI x86-64 主启动器)
  - `Moltskin-1.0.20-Windows-x64/Browser/chrome.exe`
  - `Moltskin-1.0.20-Windows-x64/python/pythonw.exe`
  - `Moltskin-1.0.20-Windows-x64/Setup.bat`, `Start Moltskin.bat`, `Start Moltskin.vbs`, `skills/`, `LICENSE`, `NOTICE`, `README.md`, `VERSION`
- Verified bin: `"Moltskin.exe"`
- Verified extract_dir: `"Moltskin-1.0.20-Windows-x64"`（顶层目录含版本号）
- Official install: Windows x64 便携 zip（解压至无空格英文目录运行 Moltskin.exe）或 Inno Setup 安装器 exe；便携包自带 Chromium 内核与 Python 3.12，无需另装运行时。
- Install script notes: 仓库无 install.ps1。包内 Setup.bat 仅在缺内置 python 时建 .venv 并 pip install -r requirements.txt（便携包已带 python/，正常不走此路）；Start Moltskin.bat / Moltskin.exe 设 MOLTSKIN_CHROMIUM_BINARY=Browser\chrome.exe、MOLTSKIN_DATA_DIR=<程序目录>\data 后启动 pythonw chromium\open_panel.py。Moltskin.exe 字符串核对一致（另对 Browser 目录做 icacls 授权）。无硬编码凭据、无远程下载执行。
- Changes: 生成器 manifest 无 bin、无 extract_dir、url 未标架构（装出来没有 shim、顶层版本目录未剥）。改为 architecture.64bit + extract_dir，bin Moltskin.exe，shortcuts Moltskin，persist data（对应 MOLTSKIN_DATA_DIR），notes 说明便携包与 ASCII 路径建议；autoupdate 同步写 extract_dir 模板 `Moltskin-$version-Windows-x64`。hash 未改，实测一致。
