# CloakBrowser

Upstream: https://github.com/CloakHQ/CloakBrowser

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/CloakHQ/CloakBrowser/releases/tag/chromium-v146.0.7680.177.5
- Windows 安装说明: https://github.com/CloakHQ/CloakBrowser#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/CloakHQ/CloakBrowser/releases/download/chromium-v146.0.7680.177.5/cloakbrowser-windows-x64.zip

- Version: 146.0.7680.177.5
- Conclusion: fixed
- Assets:
  - `cloakbrowser-windows-x64.zip` (default, 562004238 bytes, sha256 `b213795cb32c3169f766c74ce1d0275fc89d3df256de39c04da7fb4c23b7fdbe`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=678):
  - `chrome.exe`
  - `chromedriver.exe`
  - `chrome.dll`
  - `chrome_elf.dll`
  - `chrome_wer.dll`
  - `chrome_pwa_launcher.exe`
  - `elevation_service.exe`
  - `notification_helper.exe`
  - `chrome_proxy.exe`
  - `libEGL.dll`
  - `libGLESv2.dll`
  - `vk_swiftshader.dll`
  - `vulkan-1.dll`
  - `vk_swiftshader_icd.json`
  - `icudtl.dat`
  - `v8_context_snapshot.bin`
  - `chrome_100_percent.pak`
  - `chrome_200_percent.pak`
  - `resources.pak`
  - `First Run`
  - `setup.exe`
  - `146.0.7680.177.manifest`
  - `locales/af.pak`
  - `locales/af.pak.info`
  - `locales/af_FEMININE.pak`
  - `locales/af_FEMININE.pak.info`
  - `locales/af_MASCULINE.pak`
  - `locales/af_MASCULINE.pak.info`
  - `locales/af_NEUTER.pak`
  - `locales/af_NEUTER.pak.info`
  - `locales/am.pak`
  - `locales/am.pak.info`
  - `locales/am_FEMININE.pak`
  - `locales/am_FEMININE.pak.info`
  - `locales/am_MASCULINE.pak`
  - `locales/am_MASCULINE.pak.info`
  - `locales/am_NEUTER.pak`
  - `locales/am_NEUTER.pak.info`
  - `locales/ar.pak`
  - `locales/ar.pak.info`
- Verified bin: `[["chrome.exe", "cloakbrowser"], ["chromedriver.exe", "cloakbrowser-chromedriver"]]`
- Verified extract_dir: `null`
- Official install: pip install cloakbrowser / npm install cloakbrowser (+playwright-core) / dotnet add package; wrapper auto-downloads the stealth Chromium binary on first launch. License key required (free by email).
- Install script notes: No install script in repo; wrapper downloads binary to ~/.cloakbrowser cache, reads CLOAKBROWSER_LICENSE_KEY / ~/.cloakbrowser/license.key, CLOAKBROWSER_BINARY_PATH overrides the binary.
- Changes: Manifest had no bin at all. Zip is 536MB (>500MB): hash verified against GitHub asset digest; contents listed via zip central directory (678 files, chrome.exe/chromedriver.exe at root). Added bin aliases cloakbrowser/cloakbrowser-chromedriver, shortcut, env_set CLOAKBROWSER_BINARY_PATH=$dir\chrome.exe so the pip/npm wrapper uses the Scoop copy, notes on license key.
- Commit: {"commit": "af14849626f1ad09ca31fb6ff521fd24f2a52ed4"}
