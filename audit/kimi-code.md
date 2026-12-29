# kimi-code

Upstream: https://github.com/MoonshotAI/kimi-code

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.1
- Windows 安装说明: https://github.com/MoonshotAI/kimi-code#install
- 安装脚本: https://code.kimi.com/kimi-code/install.ps1
- 资产直链:
  - https://github.com/MoonshotAI/kimi-code/releases/download/%40moonshot-ai/kimi-code%402.11.1/kimi-code-win32-x64.zip
  - https://github.com/MoonshotAI/kimi-code/releases/download/%40moonshot-ai/kimi-code%402.11.1/kimi-code-win32-arm64.zip

- Version: 2.11.1
- Conclusion: fixed
- Changes: Added suggest git (Git Bash requirement) and notes; assets/hashes/bin verified.
- Official install: Windows PowerShell: `irm https://code.kimi.com/kimi-code/install.ps1 | iex` (no Node.js required); also Homebrew/npm. On Windows install Git for Windows first - it uses the bundled Git Bash as shell (KIMI_SHELL_PATH overrides).
- Install script notes: Read install.ps1: installs kimi.exe to %USERPROFILE%\.kimi-code\bin, prepends user PATH, renames legacy kimi-cli shims to kimi-legacy.exe, no admin/credentials. Scoop shim replaces PATH edit; added suggest git and notes.
- Verified bin: `{"arm64": "kimi.exe", "64bit": "kimi.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| kimi-code-win32-x64.zip | 57863530 | f2053ad81e5c757a4411f073be697bd98ba9980616b6deccc3f8773dee0d2937 | download |
| kimi-code-win32-arm64.zip | 54022841 | bb7a03d0d82d9ef4cee5c405b8d32d8997bc65136dc86660a0ab751089e3abb3 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
kimi.exe
```

Asset `arm64` - 1 files total:

```text
kimi.exe
```
