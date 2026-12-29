# ai-memory

Upstream: https://github.com/akitaonrails/ai-memory

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/akitaonrails/ai-memory/releases/tag/v3.8.4
- Windows 安装说明: https://github.com/akitaonrails/ai-memory/blob/HEAD/docs/windows.md
- 安装脚本: https://github.com/akitaonrails/ai-memory/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/akitaonrails/ai-memory/releases/download/v3.8.4/ai-memory-windows-x86_64.zip


- Version: 3.8.4
- Assets:
- `ai-memory-windows-x86_64.zip` (33274803 bytes) sha256 `aabd8ea3b72368194d0d3b954d1a0fccaf07c78c792c9eed74ec160b90fc19a4` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `ai-memory.exe`
- `LICENSE`
- `README.md`
- `docs/windows.md`
- `hooks/ (203 total)`
- Verified bin: ai-memory.exe
- Verified extract_dir: none (zip root)
- Official install: Release zip / install.ps1; native Windows mode documented in docs/windows.md (install-mcp/install-hooks from same environment as agent CLI).
- Install script notes: install.ps1 in release; hooks are compatibility bundles, main program is ai-memory.exe at zip root (previously fixed from hooks package).
- Conclusion: ok. Quick recheck after recent fix: downloaded zip, sha256 matches, bin ai-memory.exe at root. No change.
