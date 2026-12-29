# microsandbox

Upstream: https://github.com/superradcompany/microsandbox

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/superradcompany/microsandbox/releases/tag/v0.8.7
- Windows 安装说明: https://github.com/superradcompany/microsandbox#install-the-cli
- 安装脚本: https://install.microsandbox.dev/windows
- 资产直链:
  - https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-windows-x86_64.zip
  - https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-windows-aarch64.zip

- Version: 0.8.7
- Conclusion: fixed
- Changes: Asset msb-metrics exe -> microsandbox-windows bundle zip (msb.exe + libkrunfw.dll); bin msb with microsandbox alias; notes WHP requirement.
- Official install: Windows PowerShell: `irm https://install.microsandbox.dev/windows | iex`; also npm/uv/cargo/Homebrew. Requires Windows Hypervisor Platform (WHP) enabled.
- Install script notes: Read install.ps1 (release asset): downloads microsandbox-windows-<arch>.zip bundle, verifies SHA256 against checksums.sha256, installs msb.exe (+ microsandbox.exe copy) and libkrunfw.dll under %USERPROFILE%\.microsandbox\bin|lib, prepends bin to user PATH, no admin/credentials. Old manifest shimmed msb-metrics-*.exe (the metrics helper) as microsandbox.exe and lacked libkrunfw.dll, so sandboxes could not run.
- Verified bin: `[["msb.exe", "msb"], ["msb.exe", "microsandbox"]]`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| microsandbox-windows-x86_64.zip | 33945466 | a16f3ad6a822a856a26a56d9f061db26dbe66fdfa5b9418670af3d11c4a9d249 | download |
| microsandbox-windows-aarch64.zip | 36577164 | e9c4cda3309e2250fc2104fb10284546d55e1df2565df484cc3371c52137450d | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 2 files total:

```text
msb.exe
libkrunfw.dll
```

Asset `arm64` - 2 files total:

```text
msb.exe
libkrunfw.dll
```
