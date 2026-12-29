# ipatool

Upstream: https://github.com/majd/ipatool

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/majd/ipatool/releases/tag/v2.8.3
- Windows 安装说明: https://github.com/majd/ipatool#linux-and-windows
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/majd/ipatool/releases/download/v2.8.3/ipatool-2.8.3-windows-amd64.tar.gz
  - https://github.com/majd/ipatool/releases/download/v2.8.3/ipatool-2.8.3-windows-arm64.tar.gz

- Version: 2.8.3
- Conclusion: fixed
- Changes: bin corrected to ipatool-2.8.3-windows-<arch>.exe with ipatool alias; autoupdate bin templated with $version.
- Official install: Grab the windows tar.gz from GitHub releases (Linux/Windows) or Homebrew; requires an Apple Account configured for the App Store.
- Install script notes: No installer script; tar.gz contains bin/ipatool-<version>-windows-<arch>.exe. Manifest bin still pointed at the 2.4.0 exe name while version is 2.8.3, so the shim target did not exist.
- Verified bin: `{"64bit": [["ipatool-2.8.3-windows-amd64.exe", "ipatool"]], "arm64": [["ipatool-2.8.3-windows-arm64.exe", "ipatool"]]}`
- Verified extract_dir: `{"64bit": "bin", "arm64": "bin"}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| ipatool-2.8.3-windows-amd64.tar.gz | 27110170 | 1f702d7ae7c38466406527e2fa242c67d8dcbc643ff4c3e4103d783c92faa46b | download |
| ipatool-2.8.3-windows-arm64.tar.gz | 25451613 | 39ba8ab968d9e0c692e66a08f5425eb07183553d10260a9e51d67c7d6b7dedf1 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
bin/ipatool-2.8.3-windows-amd64.exe
```

Asset `arm64` - 1 files total:

```text
bin/ipatool-2.8.3-windows-arm64.exe
```
