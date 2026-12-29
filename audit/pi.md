# pi

上游仓库：https://github.com/earendil-works/pi

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/earendil-works/pi/releases/tag/v1.12.0
- Windows 安装说明: https://github.com/earendil-works/pi#getting-started
- 安装脚本: https://pi.dev/install.ps1
- 资产直链:
  - https://github.com/earendil-works/pi/releases/download/v1.12.0/pi-windows-arm64.zip
  - https://github.com/earendil-works/pi/releases/download/v1.12.0/pi-windows-x64.zip

- version: 1.12.0
- 资产：
  - `pi-windows-arm64.zip` size=56780852 sha256=`db7358c9f332f7e722cc9fc5a28c399e9943cecac97562cb0a96e956890a29c1` hash_source=asset_digest
  - `pi-windows-x64.zip` size=62104500 sha256=`e5a6085dabaeb534bf3893efab2976c56513dc14b61434e8e70c62af624950ee` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `pi-windows-arm64.zip` total_files=234
    - `package.json`
    - `export-html/`
    - `export-html/ansi-to-html.d.ts.map`
    - `export-html/template.js`
    - `export-html/template.css`
    - `export-html/index.d.ts`
    - `export-html/index.js.map`
    - `export-html/tool-renderer.js`
    - `export-html/template.html`
    - `export-html/ansi-to-html.js`
    - `export-html/tool-renderer.js.map`
    - `export-html/ansi-to-html.js.map`
    - `export-html/index.d.ts.map`
    - `export-html/vendor/`
    - `export-html/vendor/marked-cjk-friendly.min.js`
    - `export-html/vendor/marked.min.js`
    - `export-html/vendor/highlight.min.js`
    - `export-html/index.js`
    - `export-html/tool-renderer.d.ts.map`
    - `export-html/tool-renderer.d.ts`
  - `pi-windows-x64.zip` total_files=234
    - `package.json`
    - `export-html/`
    - `export-html/ansi-to-html.d.ts.map`
    - `export-html/template.js`
    - `export-html/template.css`
    - `export-html/index.d.ts`
    - `export-html/index.js.map`
    - `export-html/tool-renderer.js`
    - `export-html/template.html`
    - `export-html/ansi-to-html.js`
    - `export-html/tool-renderer.js.map`
    - `export-html/ansi-to-html.js.map`
    - `export-html/index.d.ts.map`
    - `export-html/vendor/`
    - `export-html/vendor/marked-cjk-friendly.min.js`
    - `export-html/vendor/marked.min.js`
    - `export-html/vendor/highlight.min.js`
    - `export-html/index.js`
    - `export-html/tool-renderer.d.ts.map`
    - `export-html/tool-renderer.d.ts`
- 验证 bin: `["pi.exe", "pi.exe"]`
- extract_dir: `[]`
- 官方安装方式：irm https://pi.dev/install.ps1 | iex, or npm install -g @earendil-works/pi-coding-agent; requires Node.js >= 22.19 (installer can install it).
- 安装脚本行为：install.ps1 checks/installs Node, installs pinned npm package, edits user PATH via registry. Release zip contains pi.exe plus package files (234 entries).
- 结论：fixed。suggest nodejs-lts; notes on Node requirement and ~/.pi config. bin pi.exe verified via zip central directory; hashes via asset digest.
