# iii-console

Upstream: https://github.com/iii-hq/iii

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/iii-hq/iii/releases/tag/iii/v0.24.6
- Windows 安装说明: https://github.com/iii-hq/iii#install
- 安装脚本: https://iii.dev/registry/install/iii/latest.ps1
- 资产直链:
  - https://github.com/iii-hq/iii/releases/download/iii/v0.24.6/iii-console-x86_64-pc-windows-msvc.zip
  - https://github.com/iii-hq/iii/releases/download/iii/v0.24.6/iii-console-aarch64-pc-windows-msvc.zip
  - https://github.com/iii-hq/iii/releases/download/iii/v0.24.6/iii-console-i686-pc-windows-msvc.zip


- Version: 0.24.6
- Conclusion: fixed
- Changes: Added missing 64bit architecture; license unknown -> Elastic-2.0; notes on version lag.
- Official install: Console component of iii, shipped in the same iii releases (iii-console-*-pc-windows-msvc.zip); main install is the iii installer script.
- Install script notes: Same registry installer family as iii; no credentials/admin. v0.28.2 release has no iii-console asset, so this package stays at 0.24.6 (checkver only matches releases containing the console asset). Manifest was missing the x86_64 (64bit) build.
- Verified bin: `{"64bit": "iii-console.exe", "arm64": "iii-console.exe", "32bit": "iii-console.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| iii-console-x86_64-pc-windows-msvc.zip | 4002715 | c5679f4b1e749d2b0691c02c02cfb83e0bed397dd99fbfd2db0e52040143d189 | download |
| iii-console-aarch64-pc-windows-msvc.zip | 3766331 | 8eca5e083abd2f62fbc00ec04524f882b63bd6f993d7e309cb2db1761a06cd3d | download |
| iii-console-i686-pc-windows-msvc.zip | 3501522 | 6cd6dd8887ee65630b10e8b60357fb0f8017e865535ce3e9fa0d02c988a04ab6 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
iii-console.exe
```

Asset `arm64` - 1 files total:

```text
iii-console.exe
```

Asset `32bit` - 1 files total:

```text
iii-console.exe
```
