# GeoLibre

Upstream: https://github.com/opengeos/GeoLibre

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/opengeos/GeoLibre/releases/tag/v3.16.0
- Windows 安装说明: https://github.com/opengeos/GeoLibre#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/opengeos/GeoLibre/releases/download/v3.16.0/geolibre-desktop_windows_x64.exe
  - https://github.com/opengeos/GeoLibre/releases/download/v3.16.0/geolibre-desktop_windows_arm64.exe

- Version: 3.16.0
- Conclusion: fixed
- Assets:
  - `geolibre-desktop_windows_x64.exe` (64bit, 58179072 bytes, sha256 `b1525a077ca7d778d7e5d7a93746d210eb1320436a47c103498ce5ce9a945511`, hash_source=asset_digest)
  - `geolibre-desktop_windows_arm64.exe` (arm64, 57302528 bytes, sha256 `435103355c06f4bd6083d741f986d09ff4c730a4ed40a2a12c0e562a2ad95a68`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `geolibre-desktop_windows_<arch>.exe raw Tauri GUI binary (PE32+ GUI x86-64)`
- Verified bin: `"GeoLibre.exe"`
- Verified extract_dir: `null`
- Official install: Installers/package managers via geolibre.app/downloads (NSIS setup, MSI, MSIX, Microsoft Store), web app, pip/conda, Docker.
- Install script notes: No install script in repo. geolibre-desktop_windows_x64.exe is the raw Tauri GUI binary (PE32+ GUI, Tauri strings); the -setup.exe/MSI/MSIX are the installers. Raw binary lacks the backend/ geoprocessing files bundled in the portable zip.
- Changes: Added arm64 architecture, bin/shortcut, notes (WebView2, backend missing - GeoLibre-portable is the complete package). Kept alongside GeoLibre-portable: raw binary vs complete portable zip are distinct upstream assets.
- Commit: {"commit": "992f26b30b1b0966e2f38654ebe8e72351a5e292"}
