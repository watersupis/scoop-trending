# jcode

Upstream: https://github.com/1jehuang/jcode

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/1jehuang/jcode/releases/tag/v1.12.0
- Windows 安装说明: https://github.com/1jehuang/jcode#installation
- 安装脚本: https://jcode.sh/install.ps1
- 资产直链:
  - https://github.com/1jehuang/jcode/releases/download/v1.12.0/jcode-windows-x86_64.exe
  - https://github.com/1jehuang/jcode/releases/download/v1.12.0/jcode-windows-aarch64.exe

- Version: 1.12.0
- Conclusion: ok
- Changes: No manifest change; both arch assets, hashes and bin verified.
- Official install: Windows PowerShell: `irm https://jcode.sh/install.ps1 | iex` (picks x64/ARM64), or download the exe from releases.
- Install script notes: Read install.ps1: installs to %LOCALAPPDATA%\jcode\bin, verifies SHA256SUMS, edits user PATH, config in ~/.jcode, no admin, no hardcoded credentials. Scoop shim replaces PATH edit; bare exe assets verified as PE executables.
- Verified bin: `{"arm64": "jcode.exe", "64bit": "jcode.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| jcode-windows-x86_64.exe | 169523712 | 720f537ff0061a99f62a7ffe744adeb71f1dff0ff98c0bf1462b0bc4562780c9 | download |
| jcode-windows-aarch64.exe | 133805568 | 84ea3d6e64ead656c9a34eeeda603bb91983552e9db90ecbc2db6ccadac287c4 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
jcode-windows-x86_64.exe (bare PE executable, no archive contents)
```

Asset `arm64` - 1 files total:

```text
jcode-windows-aarch64.exe (bare PE executable, no archive contents)
```
