# argo-cd

Upstream: https://github.com/argoproj/argo-cd

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/argoproj/argo-cd/releases/tag/v3.6.7
- Windows 安装说明: https://argo-cd.readthedocs.io/en/stable/cli_installation/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/argoproj/argo-cd/releases/download/v3.6.7/argocd-windows-amd64.exe


- Version: 3.6.7
- Assets:
- `argocd-windows-amd64.exe` (267294720 bytes) sha256 `8fad8112b13ffc671555ef11a4db9bfa753a2d9b131aed7d9c9258a450975d8a` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `single exe asset argocd-windows-amd64.exe`
- Verified bin: argocd.exe
- Verified extract_dir: none
- Official install: Download argocd CLI binary from releases / package managers; command name is argocd.
- Install script notes: No install script; config in ~/.config/argocd.
- Conclusion: fixed. Renamed shim from argo-cd.exe to upstream command name argocd.exe (url fragment + bin + autoupdate). Hash matches asset digest.
