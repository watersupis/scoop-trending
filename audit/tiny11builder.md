# tiny11builder

Upstream: https://github.com/ntdevlabs/tiny11builder

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/ntdevlabs/tiny11builder/releases/tag/winui-v0.2.0
- Windows 安装说明: https://github.com/ntdevlabs/tiny11builder#get-started
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/ntdevlabs/tiny11builder/releases/download/winui-v0.2.0/Tiny11Builder-0.2.0-win-arm64.zip
  - https://github.com/ntdevlabs/tiny11builder/releases/download/winui-v0.2.0/Tiny11Builder-0.2.0-win-x64.zip

- Version: 0.2.0
- Assets:
  - `Tiny11Builder-0.2.0-win-x64.zip` (94701568 bytes) sha256 `88f4b958d45b87601b3dbc97c089712a3cedc7820744f980379055de604b5766` (hash_source: asset_digest)
  - `Tiny11Builder-0.2.0-win-arm64.zip` (92173312 bytes) sha256 `44e7458b2227eb181af3cb6a55e0d103f836a2f0af85178065b235e9f028055f` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `Tiny11Builder-0.2.0-win-x64/Tiny11Builder.exe`
  - `Tiny11Builder-0.2.0-win-x64/RestartAgent.exe`
  - `bundled .NET/WinUI dlls (552 total x64, 548 arm64)`
  - total_files: 552
- Verified bin: Tiny11Builder.exe
- Verified extract_dir: Tiny11Builder-$version-win-x64 / -win-arm64
- Official install: Download and extract whole ZIP (x64 or ARM64), open Tiny11Builder.exe, approve admin prompt.
- Install script notes: Self-contained .NET runtime bundled; requires administrator and a Windows 11 22H2+ image; no installer/registry setup.
- Conclusion: fixed. Verified extract_dir/bin via zip central directory; added shortcut and notes (admin, ISO, bundled runtime).
