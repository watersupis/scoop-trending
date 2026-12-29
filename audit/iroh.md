# iroh

Upstream: https://github.com/n0-computer/iroh

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/n0-computer/iroh/releases/tag/v1.7.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/n0-computer/iroh/releases/download/v1.7.0/iroh-relay-v1.7.0-x86_64-pc-windows-msvc.zip

- Version: 1.7.0
- Conclusion: fixed
- Changes: Added notes clarifying relay-only component; asset/hash/bin verified.
- Official install: iroh is a Rust library (`cargo add iroh`); the only Windows binaries in releases are the iroh-relay and iroh-dns-server components. This package is the relay server.
- Install script notes: No installer script; zip contains only iroh-relay.exe. Added notes clarifying this is not a general `iroh` CLI.
- Verified bin: `"iroh-relay.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| iroh-relay-v1.7.0-x86_64-pc-windows-msvc.zip | 4475138 | da7c9eab71622fc04e43c0cdc036a7764736c177304976375e69f1993d29302f | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
iroh-relay.exe
```
