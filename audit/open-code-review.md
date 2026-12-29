# open-code-review

上游仓库：https://github.com/alibaba/open-code-review

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/alibaba/open-code-review/releases/tag/v1.15.5
- Windows 安装说明: https://github.com/alibaba/open-code-review#install
- 安装脚本: https://github.com/alibaba/open-code-review/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/alibaba/open-code-review/releases/download/v1.15.5/opencodereview-windows-amd64.exe
  - https://github.com/alibaba/open-code-review/releases/download/v1.15.5/opencodereview-windows-arm64.exe

- version: 1.15.5
- 资产：
  - `opencodereview-windows-amd64.exe` size=64427008 sha256=`be155caffec7a01376a34ffdb4a61f973df089410175312e402a9d4ecd2d47be` hash_source=download
  - `opencodereview-windows-arm64.exe` size=59933696 sha256=`d7daee03f5b07f5f04ad19ef29dfe71e03d2f31ce9de90fa8e85dd70a272dbf4` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `opencodereview-windows-amd64.exe` total_files=8
    - `.text`
    - `.rdata`
    - `.data`
    - `.pdata`
    - `.xdata`
    - `.idata`
    - `.reloc`
    - `.symtab`
  - `opencodereview-windows-arm64.exe` total_files=6
    - `.text`
    - `.rdata`
    - `.data`
    - `.idata`
    - `.reloc`
    - `.symtab`
- 验证 bin: `[[["open-code-review.exe", "ocr"], "open-code-review.exe"], [["open-code-review.exe", "ocr"], "open-code-review.exe"]]`
- extract_dir: `[]`
- 官方安装方式：npm install -g @alibaba-group/open-code-review, install script, or GitHub Release binary; command name is ocr. Requires Git >= 2.41 and an LLM provider config.
- 安装脚本行为：Release assets are bare single exes (amd64/arm64); no installer/registry/PATH changes. npm route installs ocr shim globally.
- 结论：fixed。bin alias ocr added (official command name); suggest git; notes on LLM configuration. Hashes verified by full download.
