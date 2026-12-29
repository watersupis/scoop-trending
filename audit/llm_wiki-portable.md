# llm_wiki-portable

Upstream: https://github.com/nashsu/llm_wiki

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/nashsu/llm_wiki/releases/tag/v0.6.13
- Windows 安装说明: https://github.com/nashsu/llm_wiki#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/nashsu/llm_wiki/releases/download/v0.6.13/LLM-Wiki-0.6.13-windows-x64-portable.zip

- Version: 0.6.13
- Conclusion: fixed
- Changes: Added shortcuts; bin/asset/hash verified.
- Official install: Pre-built binaries from GitHub releases: Windows .msi installer, plus a portable zip (this package); macOS .dmg, Linux .deb/.AppImage. Tauri desktop app; projects are created in a folder you choose.
- Install script notes: No install script; portable zip verified to contain the GUI exe at top level. Added Start Menu shortcut; app settings live in the Tauri app-data dir, projects outside the install dir, so no persist needed.
- Verified bin: `"LLM Wiki.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| LLM-Wiki-0.6.13-windows-x64-portable.zip | 45054378 | 84700195ce6bb0a683a96a55e670349b47cf235cf8e55c571a1eaf8443a00dc2 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 3788 files total, showing first 60:

```text
mcp-server/dist/
mcp-server/package.json
mcp-server/dist/src/api-client.js
mcp-server/dist/src/index.js
mcp-server/dist/src/project-binding.js
mcp-server/dist/src/version.js
mcp-server/dist/test/api-client.test.js
mcp-server/dist/test/project-binding.test.js
mcp-server/dist/test/version.test.js
mcp-server/node_modules/@hono/
mcp-server/node_modules/@modelcontextprotocol/
mcp-server/node_modules/@types/
mcp-server/node_modules/.package-lock.json
mcp-server/node_modules/.bin/node-which
mcp-server/node_modules/.bin/node-which.cmd
mcp-server/node_modules/.bin/node-which.ps1
mcp-server/node_modules/.bin/tsc
mcp-server/node_modules/.bin/tsc.cmd
mcp-server/node_modules/.bin/tsc.ps1
mcp-server/node_modules/.bin/tsserver
mcp-server/node_modules/.bin/tsserver.cmd
mcp-server/node_modules/.bin/tsserver.ps1
mcp-server/node_modules/@hono/node-server/LICENSE
mcp-server/node_modules/@hono/node-server/package.json
mcp-server/node_modules/@hono/node-server/README.md
mcp-server/node_modules/@hono/node-server/dist/conninfo.d.mts
mcp-server/node_modules/@hono/node-server/dist/conninfo.d.ts
mcp-server/node_modules/@hono/node-server/dist/conninfo.js
mcp-server/node_modules/@hono/node-server/dist/conninfo.mjs
mcp-server/node_modules/@hono/node-server/dist/globals.d.mts
mcp-server/node_modules/@hono/node-server/dist/globals.d.ts
mcp-server/node_modules/@hono/node-server/dist/globals.js
mcp-server/node_modules/@hono/node-server/dist/globals.mjs
mcp-server/node_modules/@hono/node-server/dist/index.d.mts
mcp-server/node_modules/@hono/node-server/dist/index.d.ts
mcp-server/node_modules/@hono/node-server/dist/index.js
mcp-server/node_modules/@hono/node-server/dist/index.mjs
mcp-server/node_modules/@hono/node-server/dist/listener.d.mts
mcp-server/node_modules/@hono/node-server/dist/listener.d.ts
mcp-server/node_modules/@hono/node-server/dist/listener.js
mcp-server/node_modules/@hono/node-server/dist/listener.mjs
mcp-server/node_modules/@hono/node-server/dist/request.d.mts
mcp-server/node_modules/@hono/node-server/dist/request.d.ts
mcp-server/node_modules/@hono/node-server/dist/request.js
mcp-server/node_modules/@hono/node-server/dist/request.mjs
mcp-server/node_modules/@hono/node-server/dist/response.d.mts
mcp-server/node_modules/@hono/node-server/dist/response.d.ts
mcp-server/node_modules/@hono/node-server/dist/response.js
mcp-server/node_modules/@hono/node-server/dist/response.mjs
mcp-server/node_modules/@hono/node-server/dist/serve-static.d.mts
mcp-server/node_modules/@hono/node-server/dist/serve-static.d.ts
mcp-server/node_modules/@hono/node-server/dist/serve-static.js
mcp-server/node_modules/@hono/node-server/dist/serve-static.mjs
mcp-server/node_modules/@hono/node-server/dist/server.d.mts
mcp-server/node_modules/@hono/node-server/dist/server.d.ts
mcp-server/node_modules/@hono/node-server/dist/server.js
mcp-server/node_modules/@hono/node-server/dist/server.mjs
mcp-server/node_modules/@hono/node-server/dist/types.d.mts
mcp-server/node_modules/@hono/node-server/dist/types.d.ts
mcp-server/node_modules/@hono/node-server/dist/types.js
```
