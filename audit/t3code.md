# t3code

Upstream: https://github.com/pingdotgg/t3code

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/pingdotgg/t3code/releases/tag/v0.1.18
- Windows 安装说明: https://github.com/pingdotgg/t3code#install
- 安装脚本: https://t3.codes/install.ps1
- 资产直链:
  - https://github.com/pingdotgg/t3code/releases/download/v0.1.18/T3-Code-0.1.18-x64.exe
  - https://github.com/pingdotgg/t3code/releases/download/v0.1.18/T3-Code-0.1.18-arm64.exe

- Version: 0.1.18
- Assets:
  - `T3-Code-0.1.18-x64.exe` (435886080 bytes) sha256 `e1081e9bf16df07e0db2b3bd590081a57af90f6439c8d815442aaf3059ef9397` (hash_source: asset_digest)
  - `T3-Code-0.1.18-arm64.exe` (402010112 bytes) sha256 `81485a5528e14fee179c6f2eb677ce14a84ddb599415a3260274ca35ada83e92` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `NSIS installer: $PLUGINSDIR/app-*.7z payload containing T3 Code (Beta).exe (structure verified against Scoop Extras t3code 0.1.18; old asset T3-Code-0.1.18-arm64.zip was the macOS .app zip)`
- Verified bin: T3 Code (Beta).exe
- Verified extract_dir: none (NSIS payload expanded in pre_install)
- Official install: Desktop download / winget T3Tools.T3Code / scoop extras; CLI via irm t3.codes/install.ps1.
- Install script notes: Electron NSIS installer; config in ~/.t3 and %APPDATA%\t3code; needs a signed-in coding agent.
- Conclusion: fixed. Replaced macOS .app zip + gradlew.bat bin with Windows NSIS x64/arm64 (#/dl.7z), pre_install payload expansion, bin/shortcut T3 Code (Beta).exe, persist user/app with junctions, description and notes.
