# meshery

Upstream: https://github.com/meshery/meshery

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/meshery/meshery/releases/tag/v1.0.88
- Windows 安装说明: https://docs.meshery.io/installation/mesheryctl/windows
- 安装脚本: https://meshery.io/install
- 资产直链:
  - https://github.com/meshery/meshery/releases/download/v1.0.88/mesheryctl_1.0.88_Windows_x86_64.zip

- Version: 1.0.88
- Conclusion: fixed
- Changes: Added notes (mesheryctl only; server needs Docker/Kubernetes); asset/hash/bin verified.
- Official install: mesheryctl CLI: Scoop/Windows docs (docs.meshery.io/installation/mesheryctl/windows), curl install script, Docker/Kubernetes for the server itself.
- Install script notes: Read install script: downloads mesheryctl tarball, verifies checksums.txt, installs to /usr/local/bin (sudo if needed), then can start the server via Docker/Kubernetes. Windows zip verified to contain mesheryctl.exe; server operation needs Docker or a cluster (notes).
- Verified bin: `"mesheryctl.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| mesheryctl_1.0.88_Windows_x86_64.zip | 38248508 | 53d51753c168dc7577d7ad4a21c114f2ca0db07a52c3dd34b91fcf8aef1c74ab | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 4 files total:

```text
CHANGELOG.md
LICENSE
README.md
mesheryctl.exe
```
