# claude-code

Upstream: [anthropics/claude-code](https://github.com/anthropics/claude-code)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/anthropics/claude-code/releases/tag/v2.1.358
- Windows 安装说明: https://github.com/anthropics/claude-code#get-started
- 安装脚本: https://claude.ai/install.ps1
- 资产直链:
  - https://github.com/anthropics/claude-code/releases/download/v2.1.358/claude-win32-arm64.zip
  - https://github.com/anthropics/claude-code/releases/download/v2.1.358/claude-win32-x64.zip


- Version: 2.1.358
- Assets:
  - `claude-win32-arm64.zip` (arm64, 165412704 bytes, sha256 `b5c44287975c04fb5f592b07c312fb580f6c100614bfd458e8bc0feed0bbe428`, hash_source: download)
  - `claude-win32-x64.zip` (64bit, 165969462 bytes, sha256 `34de6a383837fa579f7a1042c21f5bfab9ec5659d4c918c8f0a3800fa27c4ea7`, hash_source: download)
- File listing (top level / bin level; total_files=1):
  - `claude.exe`
- bin: `{"arm64": "claude.exe", "64bit": "claude.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Official: irm https://claude.ai/install.ps1 | iex (also npm/winget); GitHub release zip contains the single claude.exe used here.
- Install script notes: install.ps1 downloads claude.exe to ~/.claude/downloads, verifies manifest checksum, runs `claude install` which self-installs and edits user PATH; config/state under ~/.claude and ~/.claude.json. No admin/registry.
- Conclusion: **fixed** - Added notes (official installer behaviour, config dir) and suggest Git; bin/hash/arch verified (both zips fully downloaded, sha256 match).
