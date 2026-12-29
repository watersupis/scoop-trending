# no-mistakes

Upstream: https://github.com/kunchenguid/no-mistakes

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/kunchenguid/no-mistakes/releases/tag/v1.106.1
- Windows 安装说明: https://kunchenguid.github.io/no-mistakes/start-here/installation/
- 安装脚本: https://github.com/kunchenguid/no-mistakes/blob/HEAD/docs/install.sh
- 资产直链:
  - https://github.com/kunchenguid/no-mistakes/releases/download/v1.106.1/no-mistakes-v1.106.1-windows-amd64.zip
  - https://github.com/kunchenguid/no-mistakes/releases/download/v1.106.1/no-mistakes-v1.106.1-windows-arm64.zip

- Version: 1.106.1
- Conclusion: ok
- Changes: No manifest change; both arch assets, hashes and bin verified.
- Official install: `curl -fsSL https://raw.githubusercontent.com/kunchenguid/no-mistakes/main/docs/install.sh | sh` (Windows/Go/Nix/source alternatives in docs); then `no-mistakes init` in your repo.
- Install script notes: Read install.sh: installs to ~/.no-mistakes/bin, symlinks into ~/.local/bin, restarts its daemon, no credentials. Windows zips verified to contain no-mistakes.exe for both arches.
- Verified bin: `{"64bit": "no-mistakes.exe", "arm64": "no-mistakes.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| no-mistakes-v1.106.1-windows-amd64.zip | 16427719 | 78e17f98e9d9448368ce126f34101f01ca43f55d5797e3f55f5e11aadd175bef | download |
| no-mistakes-v1.106.1-windows-arm64.zip | 15054073 | 69a95132ae0140e8d15878657e9bc3ba9c555d9aa49b37c640f5115fb67af5a8 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
no-mistakes.exe
```

Asset `arm64` - 1 files total:

```text
no-mistakes.exe
```
