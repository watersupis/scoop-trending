# codebase-memory-mcp

Upstream: [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/DeusData/codebase-memory-mcp/releases/tag/v0.13.0
- Windows 安装说明: https://github.com/DeusData/codebase-memory-mcp#quick-start
- 安装脚本: https://github.com/DeusData/codebase-memory-mcp/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/DeusData/codebase-memory-mcp/releases/download/v0.13.0/codebase-memory-mcp-ui-windows-amd64.zip
  - https://github.com/DeusData/codebase-memory-mcp/releases/download/v0.13.0/codebase-memory-mcp-ui-windows-arm64.zip


- Version: 0.13.0
- Assets:
  - `codebase-memory-mcp-ui-windows-amd64.zip` (64bit, 50189003 bytes, sha256 `8b73424bf60e94f74ab8a87476d69f999c6285400ef9e3e42cf391e7ad5f5f1e`, hash_source: asset_digest)
  - `codebase-memory-mcp-ui-windows-arm64.zip` (arm64, 49661802 bytes, sha256 `5408391ec265530c1bd7c6f50a7f913ab9db9aafdc69ad8a2968c65d20377a27`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=4):
  - `codebase-memory-mcp.exe`
  - `LICENSE`
  - `install.ps1`
  - `THIRD_PARTY_NOTICES.md`
- bin: `{"64bit": "codebase-memory-mcp.exe", "arm64": "codebase-memory-mcp.exe"}`
- extract_dir: `{"64bit": null, "arm64": null}`
- Official install: Official Windows: download install.ps1 from repo and run it; it fetches codebase-memory-mcp-windows-<arch>.zip (the -ui- zip here is byte-identical).
- Install script notes: install.ps1 installs to %LOCALAPPDATA%\Programs\codebase-memory-mcp, verifies archive, adds user PATH and (unless --skip-config) runs the binary to configure detected coding agents. No admin.
- Conclusion: **fixed** - Added missing arm64 architecture; added notes on installer/agent-config behaviour.
