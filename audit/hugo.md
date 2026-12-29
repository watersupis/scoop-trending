# hugo

Upstream: https://github.com/gohugoio/hugo

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/gohugoio/hugo/releases/tag/v0.173.2
- Windows 安装说明: https://github.com/gohugoio/hugo#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/gohugoio/hugo/releases/download/v0.173.2/hugo_0.173.2_windows-amd64.zip
  - https://github.com/gohugoio/hugo/releases/download/v0.173.2/hugo_0.173.2_windows-arm64.zip


- Version: 0.173.2
- Conclusion: ok
- Changes: No manifest change; both architecture assets, hashes and bin re-verified.
- Official install: Prebuilt binary zip from GitHub releases (or package manager); this manifest tracks the standard edition, extended/withdeploy are separate assets.
- Install script notes: No installer script; zip contains hugo.exe at top level for both amd64 and arm64. No registry/PATH changes upstream.
- Verified bin: `{"64bit": "hugo.exe", "arm64": "hugo.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| hugo_0.173.2_windows-amd64.zip | 23318137 | 21358ce6fb3f55c34d029aab1be4b25026438f5bf370a6edff2f1f7ee7165052 | download |
| hugo_0.173.2_windows-arm64.zip | 21463580 | b2c7d6807c83230df2541a537fb4601d851723856b874249d6dfcb21cdfc4e12 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 3 files total:

```text
hugo.exe
README.md
LICENSE
```

Asset `arm64` - 3 files total:

```text
hugo.exe
README.md
LICENSE
```
