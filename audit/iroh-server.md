# iroh-server

Upstream: https://github.com/n0-computer/iroh

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/n0-computer/iroh/releases/tag/v1.7.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/n0-computer/iroh/releases/download/v1.7.0/iroh-dns-server-v1.7.0-x86_64-pc-windows-msvc.zip

- Version: 1.7.0
- Conclusion: fixed
- Changes: Added notes clarifying dns-server component; asset/hash/bin verified.
- Official install: iroh is a Rust library (`cargo add iroh`); this package is the iroh-dns-server component from the same releases (relay is the separate iroh package).
- Install script notes: No installer script; zip contains only iroh-dns-server.exe. Added notes clarifying the component split vs the iroh (relay) package.
- Verified bin: `"iroh-dns-server.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| iroh-dns-server-v1.7.0-x86_64-pc-windows-msvc.zip | 5237140 | 4b82afb744c5a1de893f23d763c0267af853957c70f9b2940dbc26d038040d9a | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
iroh-dns-server.exe
```
