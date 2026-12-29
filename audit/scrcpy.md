# scrcpy

上游仓库：https://github.com/Genymobile/scrcpy

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Genymobile/scrcpy/releases/tag/v5.2
- Windows 安装说明: https://github.com/Genymobile/scrcpy/blob/HEAD/doc/windows.md
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Genymobile/scrcpy/releases/download/v5.2/scrcpy-win32-v5.2.zip
  - https://github.com/Genymobile/scrcpy/releases/download/v5.2/scrcpy-win64-v5.2.zip
  - https://github.com/Genymobile/scrcpy/releases/download/v5.2/scrcpy-winarm64-v5.2.zip

- version: 5.2
- 资产：
  - `scrcpy-win32-v5.2.zip` size=10445375 sha256=`4b2b02cf94ff2d8357bd68def2316c613c68ec0229612bbce76253c246129a56` hash_source=download
  - `scrcpy-win64-v5.2.zip` size=11573683 sha256=`f5f70ed1f7fa09577f1b6d79743623bfd52f325c5e4d3c37eec6771d8234e0fa` hash_source=download
  - `scrcpy-winarm64-v5.2.zip` size=10030034 sha256=`c29af4472dc33d1258188de00f576f8237b654a14e32593b04552bfa3b6c97d4` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `scrcpy-win32-v5.2.zip` total_files=17
    - `scrcpy-win32-v5.2/`
    - `scrcpy-win32-v5.2/disconnected.png`
    - `scrcpy-win32-v5.2/LICENSE.txt`
    - `scrcpy-win32-v5.2/open_a_terminal_here.bat`
    - `scrcpy-win32-v5.2/scrcpy.png`
    - `scrcpy-win32-v5.2/AdbWinApi.dll`
    - `scrcpy-win32-v5.2/scrcpy-noconsole.vbs`
    - `scrcpy-win32-v5.2/libusb-1.0.dll`
    - `scrcpy-win32-v5.2/avcodec-63.dll`
    - `scrcpy-win32-v5.2/avutil-61.dll`
    - `scrcpy-win32-v5.2/avformat-63.dll`
    - `scrcpy-win32-v5.2/scrcpy.exe`
    - `scrcpy-win32-v5.2/SDL3.dll`
    - `scrcpy-win32-v5.2/swresample-7.dll`
    - `scrcpy-win32-v5.2/AdbWinUsbApi.dll`
    - `scrcpy-win32-v5.2/scrcpy-server`
    - `scrcpy-win32-v5.2/adb.exe`
  - `scrcpy-win64-v5.2.zip` total_files=17
    - `scrcpy-win64-v5.2/`
    - `scrcpy-win64-v5.2/disconnected.png`
    - `scrcpy-win64-v5.2/LICENSE.txt`
    - `scrcpy-win64-v5.2/open_a_terminal_here.bat`
    - `scrcpy-win64-v5.2/scrcpy.png`
    - `scrcpy-win64-v5.2/AdbWinApi.dll`
    - `scrcpy-win64-v5.2/scrcpy-noconsole.vbs`
    - `scrcpy-win64-v5.2/libusb-1.0.dll`
    - `scrcpy-win64-v5.2/avcodec-63.dll`
    - `scrcpy-win64-v5.2/avutil-61.dll`
    - `scrcpy-win64-v5.2/avformat-63.dll`
    - `scrcpy-win64-v5.2/scrcpy.exe`
    - `scrcpy-win64-v5.2/SDL3.dll`
    - `scrcpy-win64-v5.2/swresample-7.dll`
    - `scrcpy-win64-v5.2/AdbWinUsbApi.dll`
    - `scrcpy-win64-v5.2/scrcpy-server`
    - `scrcpy-win64-v5.2/adb.exe`
  - `scrcpy-winarm64-v5.2.zip` total_files=17
    - `scrcpy-winarm64-v5.2/`
    - `scrcpy-winarm64-v5.2/disconnected.png`
    - `scrcpy-winarm64-v5.2/LICENSE.txt`
    - `scrcpy-winarm64-v5.2/open_a_terminal_here.bat`
    - `scrcpy-winarm64-v5.2/scrcpy.png`
    - `scrcpy-winarm64-v5.2/AdbWinApi.dll`
    - `scrcpy-winarm64-v5.2/scrcpy-noconsole.vbs`
    - `scrcpy-winarm64-v5.2/libusb-1.0.dll`
    - `scrcpy-winarm64-v5.2/avcodec-63.dll`
    - `scrcpy-winarm64-v5.2/avutil-61.dll`
    - `scrcpy-winarm64-v5.2/avformat-63.dll`
    - `scrcpy-winarm64-v5.2/scrcpy.exe`
    - `scrcpy-winarm64-v5.2/SDL3.dll`
    - `scrcpy-winarm64-v5.2/swresample-7.dll`
    - `scrcpy-winarm64-v5.2/AdbWinUsbApi.dll`
    - `scrcpy-winarm64-v5.2/scrcpy-server`
    - `scrcpy-winarm64-v5.2/adb.exe`
- 验证 bin: `["scrcpy.exe", "scrcpy.exe", "scrcpy.exe"]`
- extract_dir: `["scrcpy-win32-v5.2", "scrcpy-win64-v5.2", "scrcpy-winarm64-v5.2"]`
- 官方安装方式：Official release zip: extract and run scrcpy.exe; winget/choco/scoop also available. Device needs USB debugging enabled.
- 安装脚本行为：Zip contains scrcpy.exe plus bundled adb.exe, DLLs and open_a_terminal_here.bat (17 files). No installer/registry. adb is bundled, so no separate adb dependency.
- 结论：fixed。Notes added: bundled adb (no depends needed), USB debugging prerequisite. All three arch zips downloaded, extract_dir/bin/hashes verified.
