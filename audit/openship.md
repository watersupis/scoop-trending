# openship

上游仓库：https://github.com/oblien/openship

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/oblien/openship/releases/tag/v2.1.5
- Windows 安装说明: https://github.com/oblien/openship#quick-start
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/oblien/openship/releases/download/v2.1.5/Openship-win32-x64.zip

- version: 2.1.5
- 资产：
  - `Openship-win32-x64.zip` size=270730381 sha256=`461d06d0f3ba8732a9fe44ee4694e3db265e8b3090049cdf5b669ace64596bbe` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `Openship-win32-x64.zip` total_files=7512
    - `chrome_100_percent.pak`
    - `chrome_200_percent.pak`
    - `d3dcompiler_47.dll`
    - `dxcompiler.dll`
    - `dxil.dll`
    - `ffmpeg.dll`
    - `icudtl.dat`
    - `LICENSE`
    - `LICENSES.chromium.html`
    - `openship.exe`
    - `resources.pak`
    - `snapshot_blob.bin`
    - `v8_context_snapshot.bin`
    - `version`
    - `vk_swiftshader.dll`
    - `vk_swiftshader_icd.json`
    - `vulkan-1.dll`
    - `locales\af.pak`
    - `locales\am.pak`
    - `locales\ar.pak`
- 验证 bin: `["openship.exe"]`
- extract_dir: `[]`
- 官方安装方式：Desktop app zip for solo use (control plane runs while app is open), self-hosted server via openship up / Docker Compose, or Openship Cloud.
- 安装脚本行为：Electron zip (7512 files): openship.exe at root, bundled cloudflared/esbuild/pagent helpers under resources. No installer; app data under %APPDATA%.
- 结论：fixed。bin openship.exe verified in zip central directory; shortcut added; notes on desktop vs self-hosted modes and bundled helpers. Hash via asset digest (270MB zip, listing via central directory).
