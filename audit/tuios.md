# tuios

Upstream: https://github.com/Gaurav-Gosain/tuios

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Gaurav-Gosain/tuios/releases/tag/v0.13.3
- Windows 安装说明: https://github.com/Gaurav-Gosain/tuios#installation
- 安装脚本: https://github.com/Gaurav-Gosain/tuios/blob/HEAD/install.sh
- 资产直链:
  - https://github.com/Gaurav-Gosain/tuios/releases/download/v0.13.3/tuios_0.13.3_Windows_x86_64.tar.gz
  - https://github.com/Gaurav-Gosain/tuios/releases/download/v0.13.3/tuios_0.13.3_Windows_i386.tar.gz

- Version: 0.13.3
- Assets:
  - `tuios_0.13.3_Windows_x86_64.tar.gz` (20204544 bytes) sha256 `0c1217af004fbb2d5b1867cb16bcf1f75dde7e35b371826dbcfb68e4967c084f` (hash_source: asset_digest)
  - `tuios_0.13.3_Windows_i386.tar.gz` (19363840 bytes) sha256 `8a74bd7669479ca08c60407e424b62822e0747a74497816d1e026cc618a9a733` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `LICENSE`
  - `README.md`
  - `licenses/sketch/*`
  - `tuios.exe`
  - total_files: 5
- Verified bin: tuios.exe
- Verified extract_dir: none (tar root)
- Official install: install.sh (Git Bash/WSL on Windows), brew/AUR/Nix, or release binaries.
- Install script notes: Release also ships sketch/tml/tplot companion tools and tuios-ghostty/web variants; plain tuios Windows builds are x86_64+i386 only, no arm64.
- Conclusion: fixed. Was pointing at sketch companion tool (sketch.exe) for arm64/64bit; now tuios_ Windows x86_64 (64bit) + i386 (32bit), bin tuios.exe, description/notes fixed.
