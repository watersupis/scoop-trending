# cua

Upstream: [trycua/cua](https://github.com/trycua/cua)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/trycua/cua/releases/tag/cua-sdk-v0.36.8
- Windows 安装说明: https://github.com/trycua/cua#cua-sdk-and-cli
- 安装脚本: https://cua.ai/install.ps1
- 资产直链:
  - https://github.com/trycua/cua/releases/download/cua-sdk-v0.36.8/cua-cli-0.36.8-windows-x64.zip
  - https://github.com/trycua/cua/releases/download/cua-sdk-v0.36.8/cua-cli-0.36.8-windows-arm64.zip


- Version: 0.36.8
- Assets:
  - `cua-cli-0.36.8-windows-x64.zip` (64bit, 105698897 bytes, sha256 `7b45734aff9c435d1cefe6f3f93da2c125bdfedc6e84dac93347f0c711f54bdc`, hash_source: asset_digest)
  - `cua-cli-0.36.8-windows-arm64.zip` (arm64, 97521518 bytes, sha256 `73041841b6f62350c97e1cf23ce5bb879686960063840659d4d2b4ef42e73377`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=3):
  - `cua.exe`
  - `cua-netgw.exe`
  - `cua-spacesd-linux-x86_64`
- bin: `{"64bit": "cua.exe", "arm64": "cua.exe"}`
- extract_dir: `{"64bit": null, "arm64": null}`
- Official install: Official: irm|iex installer; same cua-cli zip used here (rechecked after earlier deep audit).
- Install script notes: Installer copies cua.exe/cua-netgw.exe to %LOCALAPPDATA%\Programs\cua\bin and adds user PATH; config/telemetry under ~/.cua.
- Conclusion: **ok** - No change; listing (cua.exe, cua-netgw.exe, linux spacesd) and digests re-verified.
