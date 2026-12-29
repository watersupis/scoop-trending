# hister

Upstream: https://github.com/asciimoo/hister

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/asciimoo/nogon/releases/tag/v0.18.0
- Windows 安装说明: https://github.com/asciimoo/nogon#quickstart
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/asciimoo/hister/releases/download/v0.18.0/hister_0.18.0_windows_amd64.exe


- Version: 0.18.0
- Conclusion: ok
- Changes: No manifest change; asset, hash and bin verified.
- Official install: Download the single binary from GitHub releases and rename it to hister.exe (upstream has since renamed the project to Nogon); run `hister listen` and open http://127.0.0.1:4433.
- Install script notes: No installer script in the release; the binary is self-contained, stores its index/config on the server host, writes no registry/PATH/shortcuts. Scoop shim replaces the manual rename via the #/hister.exe fragment.
- Verified bin: `"hister.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| hister_0.18.0_windows_amd64.exe | 110083072 | 1b55e01a290b9775e6e89f00326ebab4e0cbf876008ae84f61114e12edf51439 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
hister_0.18.0_windows_amd64.exe (bare PE executable, no archive contents)
```
