# openbao

上游仓库：https://github.com/openbao/openbao

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/openbao/openbao/releases/tag/v2.7.4
- Windows 安装说明: https://openbao.org/docs/install/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/openbao/openbao/releases/download/v2.7.4/openbao_2.7.4_windows_amd64.zip
  - https://github.com/openbao/openbao/releases/download/v2.7.4/openbao_2.7.4_windows_arm64.zip

- version: 2.7.4
- 资产：
  - `openbao_2.7.4_windows_amd64.zip` size=75635793 sha256=`4d3b5085cc53e2323ff665d2146ed2920957abaec5150a7e641ca5153e768b96` hash_source=download
  - `openbao_2.7.4_windows_arm64.zip` size=68847431 sha256=`bf3b7ab9626a1a07fd3c45a9a7b75517991f2a3ebecc893fbff3decd4b98ce58` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `openbao_2.7.4_windows_amd64.zip` total_files=4
    - `bao.exe`
    - `LICENSE`
    - `README.md`
    - `CHANGELOG.md`
  - `openbao_2.7.4_windows_arm64.zip` total_files=4
    - `bao.exe`
    - `LICENSE`
    - `README.md`
    - `CHANGELOG.md`
- 验证 bin: `["bao.exe", "bao.exe"]`
- extract_dir: `[]`
- 官方安装方式：Portable zip containing bao.exe (also distro packages/Helm for servers).
- 安装脚本行为：No Windows installer; zip has bao.exe + license/readme only. No registry/PATH/service changes; server config/data user-managed.
- 结论：ok。None. Quick recheck: both arch zips downloaded, bao.exe present, hashes match.
