# uv

Upstream: https://github.com/astral-sh/uv

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/astral-sh/uv/releases/tag/0.14.0
- Windows 安装说明: https://github.com/astral-sh/uv#installation
- 安装脚本: https://astral.sh/uv/install.ps1
- 资产直链:
  - https://github.com/astral-sh/uv/releases/download/0.14.0/uv-x86_64-pc-windows-msvc.zip
  - https://github.com/astral-sh/uv/releases/download/0.14.0/uv-aarch64-pc-windows-msvc.zip
  - https://github.com/astral-sh/uv/releases/download/0.14.0/uv-i686-pc-windows-msvc.zip

- Version: 0.14.0
- Assets:
  - `uv-x86_64-pc-windows-msvc.zip` (15809813 bytes) sha256 `4599e5fcab7f4eb1c1524c2ead0a95f825971b5d32015cdc22477193b4b7e27f` (hash_source: asset_digest)
  - `uv-aarch64-pc-windows-msvc.zip` (16033577 bytes) sha256 `8499027486706f43a068b484e8ff22cc2eafe84d9207da46de848832544ff404` (hash_source: asset_digest)
  - `uv-i686-pc-windows-msvc.zip` (16597018 bytes) sha256 `47fc25bc672b9c1616e00fb3503ea22187c0d7503d1aab2d9b8d5c8db835844a` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `uv.exe`
  - `uvx.exe`
  - `uvw.exe`
  - total_files: 3
- Verified bin: uv.exe, uvx.exe, uvw.exe
- Verified extract_dir: none (zip root)
- Official install: Official install.ps1 / winget / Scoop main; release zips per arch.
- Install script notes: Installer puts uv in ~/.local/bin and edits PATH; cache/python/tool dirs under %APPDATA%/uv and %LOCALAPPDATA%/uv unless env vars set.
- Conclusion: ok. Quick recheck: digests match all three arch, bin correct. No change.
