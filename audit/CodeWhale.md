# CodeWhale

Upstream: https://github.com/codewhale-hq/Codewhale

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/codewhale-hq/Codewhale/releases/tag/v0.10.5
- Windows 安装说明: https://github.com/codewhale-hq/Codewhale#install
- 安装脚本: https://codewhale.net/install.sh
- 资产直链:
  - https://github.com/codewhale-hq/Codewhale/releases/download/v0.10.5/codewhale-tui-windows-x64.exe
  - https://github.com/codewhale-hq/Codewhale/releases/download/v0.10.5/codewhale-tui-windows-arm64.exe

- Version: 0.10.5
- Conclusion: fixed
- Assets:
  - `codewhale-tui-windows-x64.exe` (64bit, 213107712 bytes, sha256 `61045c29b3d73ae6be5d847c37bdfef1ab995eb96544016cbb312892563440bc`, hash_source=asset_digest)
  - `codewhale-tui-windows-arm64.exe` (arm64, 169803776 bytes, sha256 `dbae33ea7e2fc2573979cf2bfccf8f450b08cf6fd6703b8992e165e6a1cd7521`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `codewhale-tui-windows-<arch>.exe single binary`
- Verified bin: `[["CodeWhale.exe", "codewhale"], ["CodeWhale.exe", "codew"]]`
- Verified extract_dir: `null`
- Official install: Windows: winget (HunterBown.CodeWhale), npm install -g codewhale, or manual release binaries/archives; install.sh for macOS/Linux. Desktop app has no Windows download.
- Install script notes: Release notes: archives contain codewhale+codew command names; direct installs self-update via 'codewhale update'. Config/state in ~/.codewhale; provider API key via /connect.
- Changes: Upstream repo moved Hmbown/CodeWhale -> codewhale-hq/Codewhale (301); homepage/checkver/autoupdate updated. Added arm64 architecture (codewhale-tui-windows-arm64.exe exists), bin aliases codewhale/codew, notes. Hashes match asset digests.
- Commit: {"commit": "e0816f8691a5b8b51e4d0015e515235dc181478c"}
