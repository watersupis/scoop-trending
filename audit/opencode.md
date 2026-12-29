# opencode

上游仓库：https://github.com/anomalyco/opencode
## 2026-12-29 — 64bit switched baseline -> standard x64

- Version: 2.6.7
- 新资产: `opencode-windows-x64.zip` size=131273528 sha256=`f0714eb89b2dc8390b75f1a739f7ac6bd1a873b046db6673672dd9d8d939f1c2` hash_source=download (matches GitHub asset digest)
- 解包文件列表: `opencode.exe` (total_files=1)，与 baseline 包同构，bin 不变。
- baseline 区别: baseline 构建不要求 AVX2、兼容老 CPU；标准 x64 构建要求 AVX2（现代 CPU 普遍支持）、性能更好。notes 已说明，autoupdate 模板同步改为 `opencode-windows-x64.zip`。arm64 不变。
- 结论: fixed。
- 证据链接:
  - Release: https://github.com/anomalyco/opencode/releases/tag/v2.6.7
  - Windows 安装说明: https://opencode.ai/docs/ (install section; 上游 README Install 章节 https://github.com/anomalyco/opencode#installation)
  - 安装脚本: https://github.com/anomalyco/opencode/blob/HEAD/install
  - 资产直链: https://github.com/anomalyco/opencode/releases/download/v2.6.7/opencode-windows-x64.zip ; https://github.com/anomalyco/opencode/releases/download/v2.6.7/opencode-windows-arm64.zip

## 2026-12-29 审核

- version: 2.6.7
- 资产：
  - `opencode-windows-arm64.zip` size=123944932 sha256=`bef0125416678332c391f9ef3f806b4b83961350572017f8639c6ded2660c385` hash_source=asset_digest
  - `opencode-windows-x64-baseline.zip` size=131273531 sha256=`3c983d26dba540fd984ba5c49af219ac5dc59067ee45ed3b293e500b6dbd3ea6` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `opencode-windows-arm64.zip` total_files=1
    - `opencode.exe`
  - `opencode-windows-x64-baseline.zip` total_files=1
    - `opencode.exe`
- 验证 bin: `["opencode.exe", "opencode.exe"]`
- extract_dir: `[]`
- 官方安装方式：Install script (irm|iex) to ~/.opencode/bin, npm/brew/scoop, or release zip; desktop app is a separate exe asset.
- 安装脚本行为：Install script downloads release zip, extracts to ~/.opencode/bin and edits user PATH. Release zips contain a single opencode.exe. x64-baseline build targets older CPUs without AVX2.
- 结论：fixed。Kept x64-baseline (works on all x64 CPUs) and documented it in notes plus config location; bin/hash/arch verified (zip central directory + asset digest; arm64/x64 both single opencode.exe).
