# code-graph-rag

Upstream: [vitali87/code-graph-rag](https://github.com/vitali87/code-graph-rag)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/vitali87/code-graph-rag/releases/tag/v0.11.0
- Windows 安装说明: https://github.com/vitali87/code-graph-rag#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/vitali87/code-graph-rag/releases/download/v0.11.0/code-graph-rag-windows-amd64.exe


- Version: 0.11.0
- Assets:
  - `code-graph-rag-windows-amd64.exe` (-, 48492017 bytes, sha256 `c8453cbe76cf5a2b2e530db9d495618d62089e733d9ba9d8cf5ccf3c3147cb1e`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=1):
  - `code-graph-rag-windows-amd64.exe (bare PE, MZ header verified)`
- bin: `[["code-graph-rag.exe", "cgr"], ["code-graph-rag.exe", "code-graph-rag"]]`
- extract_dir: `null`
- Official install: Official: uv tool install / pipx install code-graph-rag[extras] from PyPI (command `cgr`); GitHub release also ships a bare windows-amd64 exe used here.
- Install script notes: No install script in repo root. Graph DB defaults to ~/.cgr/graph.sqlite (SQLITE_GRAPH_PATH).
- Conclusion: **fixed** - bin now exposes both `cgr` (official command name) and `code-graph-rag` aliases; added notes. Bare PE exe, MZ header + digest verified.
