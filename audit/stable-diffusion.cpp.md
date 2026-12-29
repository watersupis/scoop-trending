# stable-diffusion.cpp

上游仓库：https://github.com/leejet/stable-diffusion.cpp

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1352-400a530
- Windows 安装说明: https://github.com/leejet/stable-diffusion.cpp#quick-start
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/leejet/stable-diffusion.cpp/releases/download/master-1352-400a530/sd-master-400a530-bin-win-cuda12-x64.zip
  - https://github.com/leejet/stable-diffusion.cpp/releases/download/master-1352-400a530/cudart-sd-bin-win-cu12-x64.zip

- version: 1352
- 资产：
  - `sd-master-400a530-bin-win-cuda12-x64.zip` size=469140199 sha256=`5418d1f04722f90dcbe6355371769899b677ada42e02af088ad62c6f86093b54` hash_source=download
  - `cudart-sd-bin-win-cu12-x64.zip` size=563452046 sha256=`fe20366827d357c00797eebb58244dddab7fd9a348d70090c3871004c320f38d` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `sd-master-400a530-bin-win-cuda12-x64.zip` total_files=24
    - `ggml-base.dll`
    - `ggml-cpu-x64.dll`
    - `ggml-cuda.dll`
    - `ggml.dll`
    - `sd-cli.exe`
    - `sd-server.exe`
    - `stable-diffusion.dll`
    - `start-server.bat`
  - `cudart-sd-bin-win-cu12-x64.zip` total_files=3
    - `cublas64_12.dll`
    - `cublasLt64_12.dll`
    - `cudart64_12.dll`
- 验证 bin: `[["sd-cli.exe", "sd-server.exe"]]`
- extract_dir: `[]`
- 官方安装方式：Download prebuilt binary zip from releases (cpu/vulkan/cuda12/rocm variants), download a model, run sd-cli.exe / sd-server.exe.
- 安装脚本行为：Old asset cudart-sd-bin-win-cu12-x64.zip contains only 3 CUDA runtime DLLs (cudart/cublas/cublasLt), no program and manifest had no bin. The cuda12 zip has sd-cli.exe/sd-server.exe + ggml DLLs but no CUDA runtime DLLs, so both assets are needed together.
- 结论：fixed。Now dual-url: sd-master-$matchSha-bin-win-cuda12-x64.zip + cudart-sd-bin-win-cu12-x64.zip with both hashes; bin sd-cli.exe + sd-server.exe; persist models; notes on NVIDIA driver/model download. Listings via zip central directory; cudart hash via asset digest (563MB > 500MB).
