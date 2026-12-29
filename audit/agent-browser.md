# agent-browser

Upstream: https://github.com/vercel-labs/agent-browser

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.1
- Windows 安装说明: https://github.com/vercel-labs/agent-browser#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/vercel-labs/agent-browser/releases/download/v0.45.1/agent-browser-win32-x64.exe


- Version: 0.45.1
- Assets:
- `agent-browser-win32-x64.exe` (25354752 bytes) sha256 `a90d64f8b010b0fcba570b4835ccbf8e5b6ca3b0ac9bc325ecb03fa96b19fa29` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `single exe asset agent-browser-win32-x64.exe`
- Verified bin: agent-browser.exe
- Verified extract_dir: none
- Official install: npm install -g agent-browser, then agent-browser install (Chrome for Testing); Scoop uses the release exe directly.
- Install script notes: No install script in release; browser download is a first-run subcommand, writes to user profile.
- Conclusion: fixed. Verified exe/hash by download; added notes that Chrome for Testing must be fetched via agent-browser install.
