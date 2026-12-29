# pi-web

上游仓库：https://github.com/agegr/pi-web

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/agegr/pi-web/releases/tag/v0.26.1
- Windows 安装说明: https://github.com/agegr/pi-web/blob/HEAD/docs/windows-app.md
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/agegr/pi-web/releases/download/v0.26.1/Pi-Web-windows-arm64.zip
  - https://github.com/agegr/pi-web/releases/download/v0.26.1/Pi-Web-windows-x64.zip

- version: 0.26.1
- 资产：
  - `Pi-Web-windows-arm64.zip` size=95678691 sha256=`e1ec21d657913a6edd0d4b15dd4a8ddfd382591b45be0673a103773de62bd1ff` hash_source=asset_digest
  - `Pi-Web-windows-x64.zip` size=100480926 sha256=`2ad2e07ca7003629b716fea969d6b6e8c1402e07383153d391fbfe406f6879ec` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `Pi-Web-windows-arm64.zip` total_files=19056
    - `Pi Web/`
    - `Pi Web/payload/`
    - `Pi Web/payload/app/`
    - `Pi Web/payload/app/node_modules/`
    - `Pi Web/payload/app/node_modules/.bin/`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk.cmd`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk.ps1`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping.cmd`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping.ps1`
    - `Pi Web/payload/app/node_modules/.bin/jiti`
    - `Pi Web/payload/app/node_modules/.bin/jiti.cmd`
    - `Pi Web/payload/app/node_modules/.bin/jiti.ps1`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml.cmd`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml.ps1`
    - `Pi Web/payload/app/node_modules/.bin/marked`
    - `Pi Web/payload/app/node_modules/.bin/marked.cmd`
    - `Pi Web/payload/app/node_modules/.bin/marked.ps1`
  - `Pi-Web-windows-x64.zip` total_files=19056
    - `Pi Web/`
    - `Pi Web/payload/`
    - `Pi Web/payload/app/`
    - `Pi Web/payload/app/node_modules/`
    - `Pi Web/payload/app/node_modules/.bin/`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk.cmd`
    - `Pi Web/payload/app/node_modules/.bin/anthropic-ai-sdk.ps1`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping.cmd`
    - `Pi Web/payload/app/node_modules/.bin/baseline-browser-mapping.ps1`
    - `Pi Web/payload/app/node_modules/.bin/jiti`
    - `Pi Web/payload/app/node_modules/.bin/jiti.cmd`
    - `Pi Web/payload/app/node_modules/.bin/jiti.ps1`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml.cmd`
    - `Pi Web/payload/app/node_modules/.bin/js-yaml.ps1`
    - `Pi Web/payload/app/node_modules/.bin/marked`
    - `Pi Web/payload/app/node_modules/.bin/marked.cmd`
    - `Pi Web/payload/app/node_modules/.bin/marked.ps1`
- 验证 bin: `[[["Pi Web.exe", "pi-web"]]]`
- extract_dir: `["Pi Web"]`
- 官方安装方式：Windows desktop zip: extract to a kept folder and run Pi Web.exe; or npm/npx @agegr/pi-web (Node >= 22.19).
- 安装脚本行为：Zip contains Pi Web/Pi Web.exe with bundled node payload (19056 files); no installer/registry. Shares pi config/session files.
- 结论：ok。None. Quick recheck: extract_dir Pi Web, bin/shortcut Pi Web.exe verified in central directory of both arch zips, hashes match asset digests.
