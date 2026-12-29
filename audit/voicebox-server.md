# voicebox-server

Upstream: https://github.com/jamiepine/voicebox

## 2026-12-29 — deprecated

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/jamiepine/voicebox/releases/tag/v0.5.0
- Windows 安装说明: https://github.com/jamiepine/voicebox#download
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/jamiepine/voicebox/releases/download/v0.5.0/voicebox-server-cuda.tar.gz

- Version: 0.5.0
- Assets:
  - `voicebox-server-cuda.tar.gz` (1034697728 bytes) sha256 `976b99e0e818ecd620b4a9a421cc6b8fced6153902d0e41f6dd254f6e5d94db4` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `~1 GB CUDA backend tarball, no bin was declared`
- Verified bin: none
- Verified extract_dir: none
- Official install: Not standalone: desktop app auto-downloads CUDA binary from within the app (Windows NVIDIA).
- Install script notes: Component of voicebox desktop; asset renamed to voicebox-server-cuda-windows-x86_64.tar.gz (~1.04 GB) in current releases, breaking autoupdate.
- Conclusion: deprecated. Moved to deprecated: app-internal component duplicating voicebox, stale/renamed asset, no bin.
