# opencv

上游仓库：https://github.com/opencv/opencv
## 2026-12-29 — arm64 added

- Version: 5.1.0
- 新增资产: `opencv-5.1.0-windows-arm64.exe` size=17876773 sha256=`171f06fbb234da354811088651bfc350b11081d581c03512aee53d6ff0935eff` hash_source=download (matches GitHub asset digest)
- 解包文件列表（arm64, 345 files, 75 folders）:
  - `ARM64/vc17/bin/opencv_version.exe` (+ interactive-calibration / model_diagnostics / camera_enumerate, opencv_world510.dll)
  - `ARM64/vc17/lib/opencv_world510.lib`, `ARM64/vc17/lib/OpenCVConfig.cmake`
  - `include/opencv2/`, `OpenCVConfig.cmake` (package root), `etc/licenses/`
- 与 64bit 差异: arm64 包无 `opencv/` 外层、无 `build/` 层，布局为 `ARM64/vc17/{bin,lib}` + 根目录 include；故 arm64 无 extract_dir，bin=`ARM64/vc17/bin/*.exe`（四工具齐全），env_add_path=`ARM64\vc17\bin`，OPENCV_DIR=`$dir`（根目录有 OpenCVConfig.cmake）；64bit 保持 extract_dir=opencv、OPENCV_DIR=`$dir\build`。env_set/env_add_path/bin/extract_dir 全部下沉到 architecture 内。
- 结论: fixed。arm64 架构已加，autoupdate 双架构模板。
- 证据链接:
  - Release: https://github.com/opencv/opencv/releases/tag/5.1.0
  - Windows 安装说明: https://docs.opencv.org/5.0/tutorials/introduction/windows_install/windows_install.html
  - 安装脚本: 无（7z 自解压包）
  - 资产直链: https://github.com/opencv/opencv/releases/download/5.1.0/opencv-5.1.0-windows.exe ; https://github.com/opencv/opencv/releases/download/5.1.0/opencv-5.1.0-windows-arm64.exe

## 2026-12-29 审核

- version: 5.1.0
- 资产：
  - `opencv-5.1.0-windows.exe` size=200814183 sha256=`7f3365154dcc3543eb75855e9dd1e144e94c7f666be16ed2e563faa5d93b0b7b` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `opencv-5.1.0-windows.exe` total_files=9407
    - `opencv/`
    - `opencv/build/`
    - `opencv/build/include/opencv2/`
    - `opencv/build/x64/vc16/bin/opencv_version.exe`
    - `opencv/build/x64/vc16/bin/opencv_interactive-calibration.exe`
    - `opencv/build/x64/vc16/bin/opencv_model_diagnostics.exe`
    - `opencv/build/x64/vc16/bin/opencv_camera_enumerate.exe`
    - `opencv/build/x64/vc16/lib/opencv_world510.lib`
- 验证 bin: `[["build/x64/vc16/bin/opencv_version.exe", "build/x64/vc16/bin/opencv_interactive-calibration.exe", "build/x64/vc16/bin/opencv_model_diagnostics.exe", "build/x64/vc16/bin/opencv_camera_enumerate.exe"]]`
- extract_dir: `["opencv"]`
- 官方安装方式：Windows prebuilt self-extracting archive (opencv-<ver>-windows.exe) unpacking an opencv/build tree (headers, libs, DLLs, tools); Python users use pip opencv-python.
- 安装脚本行为：7z SFX: extracts opencv/build/{include,x64/vc16/{bin,lib}}; no registry/PATH/service. Tools in build/x64/vc16/bin: opencv_version, opencv_interactive-calibration, opencv_model_diagnostics, opencv_camera_enumerate. No opencv.exe exists.
- 结论：fixed。Old bin opencv.exe did not exist. Now: url fragment #/opencv.7z for extraction, extract_dir=opencv, env_set OPENCV_DIR=$dir\build, env_add_path build\x64\vc16\bin, bin shims the four real tools, notes explain it is a library. Downloaded 200MB, sha256 matches, 9407 entries listed with 7zz.
