# OfficeCLI

Upstream: https://github.com/iOfficeAI/OfficeCLI

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/iOfficeAI/OfficeCLI/releases/tag/v1.0.167
- Windows 安装说明: https://github.com/iOfficeAI/OfficeCLI#installation
- 安装脚本: https://github.com/iOfficeAI/OfficeCLI/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/iOfficeAI/OfficeCLI/releases/download/v1.0.167/officecli-win-arm64.exe
  - https://github.com/iOfficeAI/OfficeCLI/releases/download/v1.0.167/officecli-win-x64.exe

- Version: 1.0.167
- Conclusion: fixed
- Assets:
  - `officecli-win-arm64.exe` (arm64, 34059249 bytes, sha256 `f4803f60f05b2c5859c40e9d158cd0878a4a80d44921e473383aa6290c2e2241`, hash_source=asset_digest)
  - `officecli-win-x64.exe` (64bit, 33620965 bytes, sha256 `438f2b8ea82b5da25e1633b9d2cceb148b8f98179925a9cd89d6c889942f9b9f`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `officecli-win-<arch>.exe single binary`
- Verified bin: `[["OfficeCLI.exe", "officecli"]]`
- Verified extract_dir: `null`
- Official install: irm install.ps1 | iex (Windows), brew/npm, Scoop, or manual single-binary download from Releases; .NET runtime embedded.
- Install script notes: install.ps1 read in full: downloads officecli-win-<arch>.exe (mirror first, GitHub fallback, sha256 verified), installs to %LOCALAPPDATA%\OfficeCLI, adds to user PATH, drops an agent skill into detected agent config dirs. Bare 'officecli'/'officecli install' self-installs the same way; background auto-update unless OFFICECLI_SKIP_UPDATE=1. Config ~/.officecli/config.json.
- Changes: bin alias officecli, env_set OFFICECLI_SKIP_UPDATE=1 so it does not self-update outside Scoop, notes (do not run officecli install, config path, installer behavior). Hashes match asset digests.
- Commit: {"commit": "62e2d0029508681289db7741bc6960e8fd50911f"}
