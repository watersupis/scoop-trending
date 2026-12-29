# trivy

Upstream: https://github.com/aquasecurity/trivy

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/aquasecurity/trivy/releases/tag/v0.77.0
- Windows 安装说明: https://trivy.dev/docs/latest/getting-started/installation/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_windows-64bit.zip

- Version: 0.77.0
- Assets:
  - `trivy_0.77.0_windows-64bit.zip` (54285312 bytes) sha256 `a9edb7f1fa8cc1617368dc9012a949448f37e0649f3995028bf15d0915115ceb` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `LICENSE`
  - `README.md`
  - `contrib/*.tpl`
  - `trivy.exe`
  - total_files: 8
- Verified bin: trivy.exe
- Verified extract_dir: none (zip root)
- Official install: Binary from GitHub releases / package managers / Docker.
- Install script notes: No Windows install script; single exe, DB downloaded at runtime.
- Conclusion: fixed. Wrapped into architecture.64bit.
