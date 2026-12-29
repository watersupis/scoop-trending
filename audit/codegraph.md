# codegraph

Upstream: [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/colbymchenry/codegraph/releases/tag/v1.6.7
- Windows 安装说明: https://github.com/colbymchenry/codegraph#1-install-the-cli
- 安装脚本: https://github.com/colbymchenry/codegraph/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/colbymchenry/codegraph/releases/download/v1.6.7/codegraph-win32-arm64.zip
  - https://github.com/colbymchenry/codegraph/releases/download/v1.6.7/codegraph-win32-x64.zip


- Version: 1.6.7
- Assets:
  - `codegraph-win32-arm64.zip` (arm64, 51781124 bytes, sha256 `dedf14412c1c19827bbc75391c2f1f522410b9bab4596d2139c5a94b1f11e68f`, hash_source: asset_digest)
  - `codegraph-win32-x64.zip` (64bit, 56032608 bytes, sha256 `b2c7c9d71ecb7616103f50b9592e15cbc21877667d3c4f530a48ed354060ad2c`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=1737):
  - `codegraph-win32-x64/`
  - `codegraph-win32-x64/bin`
  - `codegraph-win32-x64/lib`
  - `codegraph-win32-x64/node.exe`
  - `-- executables: codegraph-win32-x64/bin/codegraph.cmd`
  - `-- executables: codegraph-win32-x64/node.exe`
- bin: `{"arm64": [["bin/codegraph.cmd", "codegraph"]], "64bit": [["bin/codegraph.cmd", "codegraph"]]}`
- extract_dir: `{"arm64": "codegraph-win32-arm64", "64bit": "codegraph-win32-x64"}`
- Official install: Official Windows: irm install.ps1 | iex, or npm i -g @colbymchenry/codegraph. Bundle ships its own Node runtime, no Node required.
- Install script notes: install.ps1 unpacks codegraph-win32-<arch>.zip to %LOCALAPPDATA%\codegraph\current and prepends current\bin to user PATH; launcher is bin\codegraph.cmd calling bundled node.exe. Then `codegraph install` wires agents.
- Conclusion: **fixed** - bin was node.exe (the bundled runtime, not the product); changed to bin/codegraph.cmd with alias codegraph; added notes.
