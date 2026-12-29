# GeoLibre-portable

Upstream: https://github.com/opengeos/GeoLibre

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/opengeos/GeoLibre/releases/tag/v3.16.0
- Windows 安装说明: https://github.com/opengeos/GeoLibre#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/opengeos/GeoLibre/releases/download/v3.16.0/geolibre-desktop-3.16.0-x64-portable.zip
  - https://github.com/opengeos/GeoLibre/releases/download/v3.16.0/geolibre-desktop-3.16.0-arm64-portable.zip

- Version: 3.16.0
- Conclusion: fixed
- Assets:
  - `geolibre-desktop-3.16.0-x64-portable.zip` (64bit, 52519937 bytes, sha256 `6a558a54def95e9bb1649148d92bf1590aa223e4f8df59ad8b41effadb905b42`, hash_source=asset_digest)
  - `geolibre-desktop-3.16.0-arm64-portable.zip` (arm64, 52308735 bytes, sha256 `385f2e47f70e2cbe237b06427a87d0f24a78c68f067c37a995a7e5d22b80f92a`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=68):
  - `geolibre-desktop-3.16.0-x64/backend/`
  - `geolibre-desktop-3.16.0-x64/geolibre-desktop.exe`
  - `geolibre-desktop-3.16.0-x64/portable.marker`
  - `geolibre-desktop-3.16.0-x64/README.txt`
- Verified bin: `"geolibre-desktop.exe"`
- Verified extract_dir: `["geolibre-desktop-3.16.0-arm64", "geolibre-desktop-3.16.0-x64"]`
- Official install: Portable zip from Releases (geolibre-desktop-<version>-<arch>-portable.zip) alongside setup/MSI/MSIX installers.
- Install script notes: Zip listed via central directory (68 files): geolibre-desktop-3.16.0-x64/{geolibre-desktop.exe, portable.marker, README.txt, backend/geolibre_server/...}. No registry/PATH writes.
- Changes: extract_dir/bin verified correct. Added arm64 architecture with matching extract_dir, shortcut, notes (portable.marker + backend, WebView2).
- Commit: {"commit": "3e74322dc38308c6ccf1692192ff9753a7531623"}
