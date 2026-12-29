# oh-my-pi

Upstream: https://github.com/can1357/oh-my-pi

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/can1357/oh-my-pi/releases/tag/v19.8.15
- Windows 安装说明: https://github.com/can1357/oh-my-pi#install
- 安装脚本: https://omp.sh/install.ps1
- 资产直链:
  - https://github.com/can1357/oh-my-pi/releases/download/v19.8.15/omp-windows-x64.exe
  - https://github.com/can1357/oh-my-pi/releases/download/v19.8.15/omp-windows-arm64.exe

- Version: 19.8.15
- Conclusion: fixed
- Changes: Added arm64 architecture; bin alias omp added; suggest git and notes.
- Official install: Windows PowerShell: `irm https://omp.sh/install.ps1 | iex`; also Bun (`bun install -g @oh-my-pi/pi-coding-agent`), Homebrew, Nix. The installed command is `omp`; state lives in ~/.omp. A Git Bash shell is configured during install if present.
- Install script notes: Read install.ps1: installs omp.exe to %LOCALAPPDATA%\omp, adds user PATH entry, verifies SHA-256, writes shellPath into ~/.omp/agent/settings.json when Git Bash is found, no hardcoded credentials. Old manifest only had the x64 build and renamed the command to oh-my-pi; added arm64 and an omp alias.
- Verified bin: `[["oh-my-pi.exe", "omp"], ["oh-my-pi.exe", "oh-my-pi"]]`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| omp-windows-x64.exe | 390257408 | 4103503674124de00921c4c003d446497a62d29d1c918a4d4cdb55012ae43723 | download |
| omp-windows-arm64.exe | 373555456 | c8fb8cbb0d59715a5694ebb1127cd0f1cc0239bf24f37951d94b016c36ab5a1d | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
omp-windows-x64.exe (bare PE executable, no archive contents)
```

Asset `arm64` - 1 files total:

```text
omp-windows-arm64.exe (bare PE executable, no archive contents)
```
