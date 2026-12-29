# feynman

Upstream: [Companion-Inc/feynman](https://github.com/Companion-Inc/feynman)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Companion-Inc/feynman/releases/tag/v0.5.92
- Windows 安装说明: https://github.com/Companion-Inc/feynman#install
- 安装脚本: https://feynman.is/install.ps1
- 资产直链:
  - https://github.com/advaitpaliwal/feynman/releases/download/v0.5.92/feynman-0.5.92-win32-x64.zip


- Version: 0.5.92
- Assets:
  - `feynman-0.5.92-win32-x64.zip` (-, 128825024 bytes, sha256 `55721aeb73096578acc946e7b486d138d5c293e3d5b37f4657c0d56cc70414ff`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=36005):
  - `feynman-0.5.92-win32-x64/`
  - `feynman-0.5.92-win32-x64/app`
  - `feynman-0.5.92-win32-x64/feynman.cmd`
  - `feynman-0.5.92-win32-x64/feynman.ps1`
  - `feynman-0.5.92-win32-x64/node`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/acorn.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/alpha-mcp.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/alpha.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/anthropic-ai-sdk.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/defuddle.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/fxparser.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/jiti.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/lit.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/liteparse.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/marked.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/node-which.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/pi-ai.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/pi-subagents.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/pi-web-access-mcp.cmd`
  - `-- executables: feynman-0.5.92-win32-x64/app/node_modules/.bin/pi.cmd`
- bin: `[["feynman.cmd", "feynman"]]`
- extract_dir: `"feynman-0.5.92-win32-x64"`
- Official install: Official Windows: irm https://feynman.is/install.ps1 | iex, or npm i -g @companion-ai/feynman (Node 22.22+). Repo moved advaitpaliwal/feynman -> Companion-Inc/feynman.
- Install script notes: install.ps1 unpacks feynman-<ver>-win32-x64.zip to %LOCALAPPDATA%\Programs\feynman, verifies archive, puts a feynman.cmd shim on user PATH. Bundle contains feynman.cmd/feynman.ps1 launcher + app/ + bundled node/.
- Conclusion: **fixed** - bin was node/node.exe (bundled runtime); changed to feynman.cmd alias feynman; homepage/checkver updated to Companion-Inc/feynman; added notes.
