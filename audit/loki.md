# loki

Upstream: https://github.com/grafana/loki

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/grafana/loki/releases/tag/v3.7.11
- Windows 安装说明: https://grafana.com/docs/loki/latest/installation/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/grafana/loki/releases/download/v3.7.11/loki-windows-amd64.exe.zip
  - https://github.com/grafana/loki/releases/download/v3.7.11/logcli-windows-amd64.exe.zip

- Version: 3.7.11
- Conclusion: fixed
- Changes: Main asset changed logcli -> loki server zip, logcli kept as second url/bin with aliases; notes added.
- Official install: Grafana Loki log aggregation server; install per grafana.com/docs/loki installation docs. Windows assets: loki-windows-amd64.exe.zip (server), logcli-windows-amd64.exe.zip (query CLI), lokitool, loki-canary.
- Install script notes: Old manifest shipped only logcli (the client) under the name loki. Now installs the loki server as the main bin plus logcli as a second URL/bin; both zips verified to contain the single named exe. Server needs a config file argument (notes).
- Verified bin: `[["loki-windows-amd64.exe", "loki"], ["logcli-windows-amd64.exe", "logcli"]]`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| loki-windows-amd64.exe.zip | 49090904 | 25614f6ac51ffc596a699a77a37ebf6a814587565ea23eb2d4c49e3b7a71efbb | download |
| logcli-windows-amd64.exe.zip | 39891712 | d413fffb9f7bf9103dc96b18bfb7899fdbb34ba4f7d8d761c7208bde00871a4b | download |

### File listing (top level / bin layer, truncated)

Asset `loki` - 1 files total:

```text
loki-windows-amd64.exe
```

Asset `logcli` - 1 files total:

```text
logcli-windows-amd64.exe
```
