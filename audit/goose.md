# goose

Upstream: [aaif-goose/goose](https://github.com/aaif-goose/goose)

## 2026-12-29 (variant split)

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/aaif-goose/goose/releases/tag/v1.64.0
- Windows 安装说明: https://github.com/aaif-goose/goose#use-goose
- 安装脚本: https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh
- 资产直链:
  - https://github.com/aaif-goose/goose/releases/download/v1.64.0/Goose-win32-x64.zip


- Version: 1.64.0 (unchanged)
- Conclusion: **ok** - Split into three variants at user request: goose (desktop standard, Goose-win32-x64.zip), goose-cuda (desktop+CUDA, Goose-win32-x64-cuda.zip), goose-cli (CLI only, goose-x86_64-pc-windows-msvc.zip). Notes in all three cross-reference each other; all shim the goose command, do not co-install. See audit/goose-cuda.md and audit/goose-cli.md.

## 2026-12-29

- Version: 1.64.0
- Assets:
  - `Goose-win32-x64.zip` (64bit, 237395743 bytes, sha256 `59e7e5483018217b337b8ecae84fce885b258c4c5a4886634e824ad1a1e39831`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=96):
  - `dist-windows/`
  - `dist-windows/Goose.exe`
  - `dist-windows/LICENSE`
  - `dist-windows/LICENSES.chromium.html`
  - `dist-windows/chrome_100_percent.pak`
  - `dist-windows/chrome_200_percent.pak`
  - `dist-windows/d3dcompiler_47.dll`
  - `dist-windows/dxcompiler.dll`
  - `dist-windows/electron_wer.dll`
  - `dist-windows/ffmpeg.dll`
  - `dist-windows/icudtl.dat`
  - `dist-windows/locales`
  - `dist-windows/resources`
  - `dist-windows/resources.pak`
  - `dist-windows/snapshot_blob.bin`
  - `dist-windows/v8_context_snapshot.bin`
  - `dist-windows/version`
  - `dist-windows/vk_swiftshader.dll`
  - `dist-windows/vk_swiftshader_icd.json`
  - `dist-windows/vulkan-1.dll`
  - `-- executables: dist-windows/Goose.exe`
  - `-- executables: dist-windows/resources/bin/goose.exe`
  - `-- executables: dist-windows/resources/bin/jbang.cmd`
  - `-- executables: dist-windows/resources/bin/npx.cmd`
  - `-- executables: dist-windows/resources/bin/uv.exe`
  - `-- executables: dist-windows/resources/bin/uvx.exe`
- bin: `{"64bit": [["Goose.exe", "Goose"], ["resources/bin/goose.exe", "goose"]]}`
- extract_dir: `{"64bit": "dist-windows"}`
- Official install: Official: desktop app download (setup.exe on Windows) or CLI install script; Goose-win32-x64.zip is the portable desktop build.
- Install script notes: Desktop zip: dist-windows/Goose.exe (Electron) + resources/bin/goose.exe CLI + uv/jbang/npx helpers. The -cuda variant bundles CUDA local-model runtime (410MB vs 237MB).
- Conclusion: **fixed** - Switched from Goose-win32-x64-cuda.zip to the standard Goose-win32-x64.zip; bin adds goose CLI alias; added shortcut + notes.
