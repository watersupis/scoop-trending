# goose-cuda

Upstream: [aaif-goose/goose](https://github.com/aaif-goose/goose)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/aaif-goose/goose/releases/tag/v1.64.0
- Windows 安装说明: https://github.com/aaif-goose/goose#use-goose
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/aaif-goose/goose/releases/download/v1.64.0/Goose-win32-x64-cuda.zip


- Version: 1.64.0
- Assets:
  - `Goose-win32-x64-cuda.zip` (64bit, 410082641 bytes, sha256 `5a0333bc9c87ef6df3720a5a4c30639f525d1982849e6abf417ac499762b8b43`, hash_source: download)
- File listing (top level / bin level, truncated; total_files=96):
  - `dist-windows/`
  - `dist-windows/Goose.exe`
  - `dist-windows/LICENSE`
  - `dist-windows/LICENSES.chromium.html`
  - `dist-windows/chrome_100_percent.pak`
  - `dist-windows/d3dcompiler_47.dll`
  - `dist-windows/dxcompiler.dll`
  - `dist-windows/ffmpeg.dll`
  - `dist-windows/icudtl.dat`
  - `dist-windows/locales/`
  - `dist-windows/resources/`
  - `-- executables: dist-windows/Goose.exe`
  - `-- executables: dist-windows/resources/bin/goose.exe`
  - `-- executables: dist-windows/resources/bin/jbang.cmd`
  - `-- executables: dist-windows/resources/bin/npx.cmd`
  - `-- executables: dist-windows/resources/bin/uv.exe`
  - `-- executables: dist-windows/resources/bin/uvx.exe`
- bin: `{"64bit": [["Goose.exe", "Goose"], ["resources/bin/goose.exe", "goose"]]}`
- extract_dir: `{"64bit": "dist-windows"}`
- Official install: Official: desktop app download (setup.exe on Windows) or CLI install script; Goose-win32-x64-cuda.zip is the portable desktop build with bundled CUDA local-model runtime.
- Install script notes: Same dist-windows layout as standard goose (96 files), 410MB vs 237MB due to CUDA runtime. This was the variant bucket/goose.json pointed at before the 2026-12-29 full-bucket audit switched it to the standard build.
- Conclusion: **ok** - New desktop+CUDA variant split from goose at user request 2026-12-29; notes cross-reference goose (desktop) and goose-cli (CLI only), shim conflict noted.
