# magnitude

Upstream: https://github.com/magnitudedev/magnitude

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/magnitudedev/magnitude/releases/tag/%40magnitudedev/cli%400.3.58
- Windows 安装说明: https://magnitude.dev/download
- 安装脚本: https://magnitude.dev/install.ps1
- 资产直链:
  - https://github.com/magnitudedev/magnitude/releases/download/%40magnitudedev/cli%400.3.58/magnitude-cli-windows-x64-msvc.tar.gz
  - https://github.com/magnitudedev/magnitude/releases/download/%40magnitudedev/cli%400.3.58/magnitude-cli-windows-arm64-msvc.tar.gz

- Version: 0.3.58
- Conclusion: fixed
- Changes: Asset acn component -> magnitude-cli tar.gz (64bit + arm64 added); bin bin/magnitude-cli.exe alias magnitude from verified contents.
- Official install: Desktop installer from magnitude.dev/download (Windows x64/ARM exe), or CLI-only for servers: `irm https://magnitude.dev/install.ps1 | iex`.
- Install script notes: Read install.ps1: CLI-only install puts magnitude.exe + magnitude-service.exe + desktop-host.node + launcher under %USERPROFILE%\.magnitude\cli\<version>, registers the launcher dir on the user PATH, verifies Authenticode publisher, no admin. Old manifest used the magnitude-acn-* component tarball with bin magnitude-service.exe (the background service, not the CLI). Switched to magnitude-cli-windows-<arch>-msvc.tar.gz for 64bit+arm64; tarball contains only bin/magnitude-cli.exe (verified), shimmed as magnitude.
- Verified bin: `[["bin/magnitude-cli.exe", "magnitude"]]`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| magnitude-cli-windows-x64-msvc.tar.gz | 41686155 | 3df9de8a7e4c69afc4e1ac1477711a053cfe94381a79549fe92743906b4b72b8 | download |
| magnitude-cli-windows-arm64-msvc.tar.gz | 38393707 | fd290b10771994fd9534f95554ea6602d265ceab53930abc8e9d1c4d3d461178 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
bin/magnitude-cli.exe
```

Asset `arm64` - 1 files total:

```text
bin/magnitude-cli.exe
```
