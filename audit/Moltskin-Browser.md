# Moltskin-Browser

Upstream: https://github.com/yushui2022/Moltskin-Browser

## 2026-12-30 — bin/shortcut 改回官方入口 Moltskin.exe

### 证据链接

- 审计版本 release: https://github.com/yushui2022/Moltskin-Browser/releases/tag/v1.0.20
- Windows 安装说明: https://github.com/yushui2022/Moltskin-Browser#downloads-v1020 （README Downloads 表：便携 zip 解压至无空格英文路径运行 Moltskin.exe）
- 安装/启动脚本: https://github.com/yushui2022/Moltskin-Browser/blob/main/chromium/windows_bundle.py ；备用入口包内 Start Moltskin.bat
- 资产直链:
  - https://github.com/yushui2022/Moltskin-Browser/releases/download/v1.0.20/Moltskin-1.0.20-Windows-x64.zip

- Version: 1.0.20（未变，据缓存核对未重新下载）
- Conclusion: fixed
- 背景: 用户复测 Moltskin.exe 现可直接运行，此前打不开疑似首次启动慢/需先初始化；决定以官方说明为准。
- Changes: bin/shortcut 由 Start Moltskin.bat 改回 Moltskin.exe（别名 Moltskin）；notes 写明官方入口、首次启动较慢、bat 为备用入口，daemon 常驻与 pre_uninstall 说明保留；persist data 不变。红线扫描白名单移除 moltskin-browser（bin 已非脚本）。

## 2026-12-30 — pre_uninstall 清常驻 daemon

### 证据链接

- 审计版本 release: https://github.com/yushui2022/Moltskin-Browser/releases/tag/v1.0.20
- Windows 安装说明: https://github.com/yushui2022/Moltskin-Browser#downloads-v1020
- 安装/启动脚本: https://github.com/yushui2022/Moltskin-Browser/blob/main/chromium/windows_bundle.py ；面板入口 chromium/open_panel.py
- 资产直链:
  - https://github.com/yushui2022/Moltskin-Browser/releases/download/v1.0.20/Moltskin-1.0.20-Windows-x64.zip

- Version: 1.0.20（未变，据缓存核对未重新下载）
- Conclusion: fixed
- 问题: 面板 daemon（pythonw）关窗口后常驻，占着 python/chrome 文件，scoop update --force / uninstall 易因文件锁定失败；用户实测关闭后仍有 python 进程。
- Changes: manifest 加 `pre_uninstall`，仅结束 ExecutablePath 位于 Moltskin-Browser 应用目录下的进程（不碰其他 python）；notes 在复审版（daemon 常驻 + profile 代理）基础上补 pre_uninstall 说明，未覆盖复审改动。bin/shortcut/persist/架构不变。本地红线扫描 0 命中。manifest commit 8f133a5。

## 2026-12-30 — Windows 运行说明复审

### 证据链接

- 审计版本 release: https://github.com/yushui2022/Moltskin-Browser/releases/tag/v1.0.20
- Windows 安装说明: https://github.com/yushui2022/Moltskin-Browser#downloads-v1020 （README Downloads 表：便携 zip 解压至无空格英文路径运行 Moltskin.exe，或 Inno Setup 安装器）；中文版 https://github.com/yushui2022/Moltskin-Browser/blob/main/docs/i18n/README.zh-CN.md ；WINDOWS_AGENT_GUIDE.md 是给编译 agent 的移植/打包指南，非用户安装说明
- 安装/启动脚本: https://github.com/yushui2022/Moltskin-Browser/blob/main/chromium/windows_bundle.py （setup_bat/start_bat/start_vbs 生成器，与包内 bat 逐字一致）；面板入口 chromium/open_panel.py
- 资产直链:
  - https://github.com/yushui2022/Moltskin-Browser/releases/download/v1.0.20/Moltskin-1.0.20-Windows-x64.zip

- Version: 1.0.20（未变，据缓存核对未重新下载）
- Conclusion: fixed（notes 补全）
- 官方说明要点: 便携 zip 自带 Chromium + Python，解压至 ASCII 无空格路径；数据目录 MOLTSKIN_DATA_DIR=<程序目录>\data（manifest persist data 对齐）；代理按 profile 在面板内绑定固定节点，manifest 无需表达；面板是 127.0.0.1 本地 daemon，关窗口后 pythonw 常驻，需面板内退出或结束进程。
- 不一致点: README 写运行 Moltskin.exe，但用户实测单独运行打不开、必须走 Start Moltskin.bat；打包脚本 start_bat 亦为官方生成入口。manifest bin/shortcut 指向 bat 正确，保留。
- Changes: notes 补 daemon 常驻与 profile 代理说明；bin/persist/架构不变。红线扫描白名单已有 moltskin-browser。

## 2026-12-30 — 启动方式修复（用户实测）

### 证据链接

- 审计版本 release: https://github.com/yushui2022/Moltskin-Browser/releases/tag/v1.0.20
- Windows 安装说明: https://github.com/yushui2022/Moltskin-Browser#downloads-v1020
- 安装脚本: 仓库无 install.ps1；便携包内 `Start Moltskin.bat`（用户提供全文核对）
- 资产直链:
  - https://github.com/yushui2022/Moltskin-Browser/releases/download/v1.0.20/Moltskin-1.0.20-Windows-x64.zip

- Version: 1.0.20（未变，hash 未变，据上条记录核对，未重新下载）
- Conclusion: fixed
- 问题: 用户实测 scoop 安装后直接运行 Moltskin.exe / 快捷方式打不开，必须先执行包内 `Start Moltskin.bat`。bat 内容：cd 到程序目录；有 `python\pythonw.exe` 时设 `MOLTSKIN_CHROMIUM_BINARY=<目录>\Browser\chrome.exe`、`MOLTSKIN_DATA_DIR=<目录>\data`，`start pythonw chromium\open_panel.py --show-errors`；无内置 python 时先 call Setup.bat 建 .venv 再跑同一脚本。便携包带 python/，走第一条路。
- Changes: bin 改 `[["Start Moltskin.bat", "Moltskin"]]`，shortcuts 改指向同一 bat；persist data 不变（bat 的 MOLTSKIN_DATA_DIR 正指向 $dir\data，junction 保留数据）；notes 写明 Moltskin.exe 单独运行无效。官方入口即启动 bat（同 Octop/ComfyUI 先例），bin/scan-manifests.py 白名单加 moltskin-browser 并注明原因。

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
