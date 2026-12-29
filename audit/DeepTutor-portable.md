# DeepTutor-portable

Upstream: https://github.com/HKUDS/DeepTutor

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/HKUDS/DeepTutor/releases/tag/v1.7.7
- Windows 安装说明: https://deeptutor.info/docs/get-started/desktop/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/HKUDS/DeepTutor/releases/download/v1.7.7/Open-DeepTutor-Windows-v1.7.7-Portable.zip

- Version: 1.7.7
- Conclusion: fixed
- Assets:
  - `Open-DeepTutor-Windows-v1.7.7-Portable.zip` (default, 556991972 bytes, sha256 `cb4248cc166f7343df235ec7dfb8512c98e6c91adf05b9a929e295fa01d02cb0`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=108):
  - `Open DeepTutor-win32-x64/`
  - `Open DeepTutor-win32-x64/chrome_100_percent.pak`
  - `Open DeepTutor-win32-x64/chrome_200_percent.pak`
  - `Open DeepTutor-win32-x64/d3dcompiler_47.dll`
  - `Open DeepTutor-win32-x64/dxcompiler.dll`
  - `Open DeepTutor-win32-x64/electron_wer.dll`
  - `Open DeepTutor-win32-x64/ffmpeg.dll`
  - `Open DeepTutor-win32-x64/icudtl.dat`
  - `Open DeepTutor-win32-x64/LICENSE`
  - `Open DeepTutor-win32-x64/LICENSES.chromium.html`
  - `Open DeepTutor-win32-x64/locales/`
  - `Open DeepTutor-win32-x64/Open DeepTutor.exe`
  - `Open DeepTutor-win32-x64/resources/`
  - `Open DeepTutor-win32-x64/resources.pak`
  - `Open DeepTutor-win32-x64/snapshot_blob.bin`
  - `Open DeepTutor-win32-x64/v8_context_snapshot.bin`
  - `Open DeepTutor-win32-x64/version`
  - `Open DeepTutor-win32-x64/vk_swiftshader.dll`
  - `Open DeepTutor-win32-x64/vk_swiftshader_icd.json`
  - `Open DeepTutor-win32-x64/vulkan-1.dll`
- Verified bin: `"Open DeepTutor.exe"`
- Verified extract_dir: `"Open DeepTutor-win32-x64"`
- Official install: Desktop app from Releases (Open DeepTutor bundles Python, Node.js, full workspace); Windows Setup.exe or Portable.zip; also pip install deeptutor.
- Install script notes: No install script in repo root for the desktop build (start_deeptutor.bat is for source runs). Portable zip is an Electron app folder; Windows preview builds unsigned (SmartScreen).
- Changes: 531MB zip (>500MB): hash verified against asset digest, contents listed via central directory (108 files, Open DeepTutor-win32-x64/Open DeepTutor.exe) - extract_dir/bin were correct. Added shortcut and notes (unsigned, LLM provider setup).
- Commit: {"commit": "64946f26a57ba28ad8061d3f85d83ebdb5fffb35"}
