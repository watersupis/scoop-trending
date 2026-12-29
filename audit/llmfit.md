# llmfit

Upstream: https://github.com/AlexsJones/llmfit

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/AlexsJones/llmfit/releases/tag/v1.1.28
- Windows 安装说明: https://github.com/AlexsJones/llmfit#windows
- 安装脚本: https://llmfit.axjns.dev/install.sh
- 资产直链:
  - https://github.com/AlexsJones/llmfit/releases/download/v1.1.28/llmfit-v1.1.28-x86_64-pc-windows-msvc.zip
  - https://github.com/AlexsJones/llmfit/releases/download/v1.1.28/llmfit-v1.1.28-aarch64-pc-windows-msvc.zip

- Version: 1.1.28
- Conclusion: ok
- Changes: No manifest change; both arch assets, hashes, extract_dir and bin verified.
- Official install: Windows: WinGet `winget install --exact --id AlexsJones.llmfit` or Scoop; macOS/Linux Homebrew or curl install.sh (installs to /usr/local/bin or ~/.local/bin with checksum verification).
- Install script notes: Read install.sh: downloads release binary, verifies checksum, no PATH/registry edits beyond install dir choice, no credentials. Zip extract_dir and llmfit.exe verified for both arches.
- Verified bin: `{"arm64": "llmfit.exe", "64bit": "llmfit.exe"}`
- Verified extract_dir: `{"arm64": "llmfit-v1.1.28-aarch64-pc-windows-msvc", "64bit": "llmfit-v1.1.28-x86_64-pc-windows-msvc"}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| llmfit-v1.1.28-x86_64-pc-windows-msvc.zip | 8255471 | 8508e657af49f7eb5ea22aeee1df5ea83fffabb3a9dfe9b9410ef7c72e837768 | download |
| llmfit-v1.1.28-aarch64-pc-windows-msvc.zip | 7891936 | 335a803ea83ed2abe1ee74e584c7c87e74b69ecc219bfce28c5af74db7ba7888 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 4 files total:

```text
llmfit-v1.1.28-x86_64-pc-windows-msvc/
llmfit-v1.1.28-x86_64-pc-windows-msvc/README.md
llmfit-v1.1.28-x86_64-pc-windows-msvc/llmfit.exe
llmfit-v1.1.28-x86_64-pc-windows-msvc/LICENSE
```

Asset `arm64` - 4 files total:

```text
llmfit-v1.1.28-aarch64-pc-windows-msvc/
llmfit-v1.1.28-aarch64-pc-windows-msvc/README.md
llmfit-v1.1.28-aarch64-pc-windows-msvc/LICENSE
llmfit-v1.1.28-aarch64-pc-windows-msvc/llmfit.exe
```
