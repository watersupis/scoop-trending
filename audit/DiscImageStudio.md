# DiscImageStudio

Upstream: https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio/releases/tag/v1.8.0
- Windows 安装说明: https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio#快速开始
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio/releases/download/v1.8.0/DiscImageStudio-v1.8.0-win-x64.exe
  - https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio/releases/download/v1.8.0/DiscImageStudio-v1.8.0-win-arm64.exe

- Version: 1.8.0
- Conclusion: fixed
- Assets:
  - `DiscImageStudio-v1.8.0-win-x64.exe` (64bit, 86053418 bytes, sha256 `88a73e2f888897a712d9159fa3f1bfbf295509efcfca15606918d414c1ca5526`, hash_source=asset_digest)
  - `DiscImageStudio-v1.8.0-win-arm64.exe` (arm64, 82205856 bytes, sha256 `63e4cd971e7ae749254248221a932c5b351f76896521d45ea1a2c2d4acecb972`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `DiscImageStudio-v1.8.0-win-<arch>.exe single GUI exe (PE32+ GUI x86-64)`
- Verified bin: `"DiscImageStudio.exe"`
- Verified extract_dir: `null`
- Official install: Download win-x64.exe (or win-arm64.exe) from Releases and double-click; release bundle includes the runtime.
- Install script notes: No install script. Single self-contained .NET GUI exe; burning via Windows IMAPI2, no driver/registry/service.
- Changes: Empty description filled, license corrected to GPL-3.0-or-later, added missing arm64 architecture, bin/shortcut/notes (Win10 2004+/11, IMAPI2). x64 exe PE32+ GUI verified; hashes match asset digests.
- Commit: {"commit": "75e9f1496a7a830a9f0358ba1841db5076ee8100"}
