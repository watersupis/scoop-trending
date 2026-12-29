# goose-cli

Upstream: [aaif-goose/goose](https://github.com/aaif-goose/goose)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/aaif-goose/goose/releases/tag/v1.64.0
- Windows 安装说明: https://github.com/aaif-goose/goose#use-goose
- 安装脚本: https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh
- 资产直链:
  - https://github.com/aaif-goose/goose/releases/download/v1.64.0/goose-x86_64-pc-windows-msvc.zip


- Version: 1.64.0
- Assets:
  - `goose-x86_64-pc-windows-msvc.zip` (64bit, 54034204 bytes, sha256 `a02da1200886369806c601bc0772acfdd8da6814d20b936a6ff3928b6537ba60`, hash_source: download)
- File listing (top level / bin level; total_files=2):
  - `goose-package/`
  - `goose-package/goose.exe`
- bin: `{"64bit": "goose.exe"}`
- extract_dir: `{"64bit": "goose-package"}`
- Official install: README: desktop app download or CLI install script (download_cli.sh); this zip is the official Windows CLI release asset.
- Install script notes: Single goose.exe in goose-package/, no desktop app, no CUDA runtime. Upstream also ships goose-x86_64-pc-windows-msvc-cuda.zip (CLI+CUDA, 226720623 bytes) which is not packaged here.
- Conclusion: **ok** - New CLI-only variant split from goose at user request 2026-12-29; notes cross-reference goose (desktop) and goose-cuda (desktop+CUDA), shim conflict noted.
