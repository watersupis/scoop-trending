# opencv

上游仓库：https://github.com/opencv/opencv

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/opencv/opencv/releases/tag/5.1.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/opencv/opencv/releases/download/5.1.0/opencv-5.1.0-windows.exe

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
