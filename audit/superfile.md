# superfile

上游仓库：https://github.com/yorukot/superfile

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/yorukot/superfile/releases/tag/v1.6.1
- Windows 安装说明: https://github.com/yorukot/superfile#windows
- 安装脚本: https://superfile.dev/install.ps1
- 资产直链:
  - https://github.com/yorukot/superfile/releases/download/v1.6.1/superfile-windows-v1.6.1-amd64.zip
  - https://github.com/yorukot/superfile/releases/download/v1.6.1/superfile-windows-v1.6.1-arm64.zip

- version: 1.6.1
- 资产：
  - `superfile-windows-v1.6.1-amd64.zip` size=14683054 sha256=`dd7156c51bbbba7a0a0d1fcb10ebf60560762c4917729c40450641e27e2cb7c5` hash_source=download
  - `superfile-windows-v1.6.1-arm64.zip` size=13380717 sha256=`55b25919f7adc8bdafbb47e0cdda10b8d285347a8505f6071f359ea190391965` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `superfile-windows-v1.6.1-amd64.zip` total_files=2
    - `dist/superfile-windows-v1.6.1-amd64/`
    - `dist/superfile-windows-v1.6.1-amd64/spf.exe`
  - `superfile-windows-v1.6.1-arm64.zip` total_files=2
    - `dist/superfile-windows-v1.6.1-arm64/`
    - `dist/superfile-windows-v1.6.1-arm64/spf.exe`
- 验证 bin: `["superfile-windows-v1.6.1-amd64/spf.exe", "superfile-windows-v1.6.1-arm64/spf.exe"]`
- extract_dir: `["dist", "dist"]`
- 官方安装方式：Install script / package managers; Windows zip contains spf.exe. Config/data in %LOCALAPPDATA%\superfile on Windows.
- 安装脚本行为：Zip layout dist/superfile-windows-v<ver>-<arch>/spf.exe (2 entries). Uninstall script removes binary but not %LOCALAPPDATA%\superfile config.
- 结论：fixed。bin pointed at v1.6.0 folder while version is 1.6.1 - fixed for both arch; autoupdate now templates extract_dir/bin so version bumps do not break bin; notes on config location. Both zips downloaded, hashes verified.
