# hex

Upstream: [anomalyco/hex](https://github.com/anomalyco/hex)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/anomalyco/hex/releases/tag/v3.9.1
- Windows 安装说明: https://github.com/anomalyco/hex#downloads
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/anomalyco/hex/releases/download/v3.9.1/hex-3.9.1-windows-arm64.exe
  - https://github.com/anomalyco/hex/releases/download/v3.9.1/hex-3.9.1-windows-x64.exe


- Version: 3.9.1
- Assets:
  - `hex-3.9.1-windows-arm64.exe` (arm64, 107231160 bytes, sha256 `bcd3c809bb4dfc0bad86998b7408ac88396d41c9ddba682c8e2f373051e26fda`, hash_source: asset_digest)
  - `hex-3.9.1-windows-x64.exe` (64bit, 136034232 bytes, sha256 `846e22792cda7a24328d1e1812030f818f871e695b0f9fac3b6c66f8ed85d1e7`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=2):
  - `hex-3.9.1-windows-x64.exe (bare PE app binary, MZ header verified)`
  - `hex-3.9.1-windows-arm64.exe (bare PE)`
  - `hex-setup-*.exe (official bootstrapper, not used)`
- bin: `{"arm64": "hex.exe", "64bit": "hex.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Official Windows: hex-setup-<ver>-windows-<arch>.exe installer from anoma.ly/hex; hex-<ver>-windows-<arch>.exe is the app binary itself (setup is the smaller bootstrapper).
- Install script notes: No script; first run downloads a speech model, then transcription is local. Settings/history kept by the app.
- Conclusion: **fixed** - Added Hex shortcut and notes (first-run model download).
