# basalt

Upstream: https://github.com/jesdga95/basalt

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Windows 安装说明: https://github.com/jesdga95/basalt#prebuilt-release
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/jesdga95/basalt/releases/download/v0.12.0/basalt-v0.12.0-windows-x64.zip
  - https://github.com/jesdga95/basalt/releases/download/v0.12.0/basalt-v0.12.0-windows-arm64.zip


- Version: 0.12.0
- Assets:
- `basalt-v0.12.0-windows-x64.zip` (83197970 bytes) sha256 `80cb6ca543be672c2c8e9bbd63cfaf6680dfaf6cd9686bf8a2d43c2adaf626a8` (hash_source: asset_digest)
- `basalt-v0.12.0-windows-arm64.zip` (80598407 bytes) sha256 `da57167f61ac09960415403832fba00fb7cae7e7e32e098903de5ccac2eb9bca` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `basalt-v0.12.0-windows-x64/bin/basalt.exe (first zip entry, from local headers of partial download)`
- Verified bin: bin/basalt.exe
- Verified extract_dir: basalt-v0.12.0-windows-x64 / -windows-arm64
- Official install: Prebuilt release archive per OS/CPU, extract, uv sync, run bin/basalt doctor.
- Install script notes: No install script; README requirements: Blackwell GPU, R580+ driver, CUDA 13 cuBLAS, uv for Python env, FFmpeg optional.
- Conclusion: fixed. Added windows-arm64 architecture, suggest uv, notes on Blackwell/CUDA/uv sync. bin/extract_dir verified, hashes match asset digests.
