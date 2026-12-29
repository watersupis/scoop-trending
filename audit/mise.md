# mise

Upstream: https://github.com/jdx/mise

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/jdx/mise/releases/tag/v2026.12.21
- Windows 安装说明: https://mise.jdx.dev/installing-mise.html
- 安装脚本: https://mise.run/powershell
- 资产直链:
  - https://github.com/jdx/mise/releases/download/v2026.12.21/mise-v2026.12.21-windows-x64.zip
  - https://github.com/jdx/mise/releases/download/v2026.12.21/mise-v2026.12.21-windows-arm64.zip

- Version: 2026.12.21
- Conclusion: fixed
- Changes: Asset bare exe -> release zip (mise.exe + mise-shim.exe), extract_dir mise/bin; notes on shell activation.
- Official install: Windows: `irm https://mise.run/powershell | iex` or `winget install jdx.mise`; also Scoop/Homebrew/apt. Activate in your shell profile after install (mise activate).
- Install script notes: Read install.ps1: downloads mise-v<version>-windows-<arch>.zip, verifies SHASUMS256.txt, installs mise.exe and mise-shim.exe side by side to ~/.local/bin, edits user PATH in the registry. Old manifest used the bare mise.exe asset without the companion mise-shim.exe that mise needs for shims. Switched to the zip with extract_dir mise/bin so both exes stay together.
- Verified bin: `{"64bit": "mise.exe", "arm64": "mise.exe"}`
- Verified extract_dir: `{"64bit": "mise/bin", "arm64": "mise/bin"}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| mise-v2026.12.21-windows-x64.zip | 104535644 | cd61eee8a286b7f211de6b9da6359cb4b143fd95356f5807f1242240217e4004 | download |
| mise-v2026.12.21-windows-arm64.zip | 95450386 | e5ff5800118c0d9c3a8a131bdd8c95b9f3278a05bc9c4080d2a5fe0096531f92 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 6 files total:

```text
mise/
mise/bin/
mise/bin/mise-shim.exe
mise/bin/mise.exe
mise/LICENSE
mise/README.md
```

Asset `arm64` - 6 files total:

```text
mise/
mise/bin/
mise/bin/mise-shim.exe
mise/bin/mise.exe
mise/LICENSE
mise/README.md
```
