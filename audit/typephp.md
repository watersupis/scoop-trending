# typephp

Upstream: https://github.com/swoole/typephp

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/swoole/typephp/releases/tag/v0.6.6
- Windows 安装说明: https://github.com/swoole/typephp#requirements
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/swoole/typephp/releases/download/v0.6.6/tpc_v0.6.6_windows_x64.zip

- Version: 0.6.6
- Assets:
  - `tpc_v0.6.6_windows_x64.zip` (57750528 bytes) sha256 `de6bd71ef659283c4311e25838cca98b65f6314a314d3a74dcde9437a50829ec` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `tpc_v0.6.6_windows_x64/tpc.exe`
  - `tpc_v0.6.6_windows_x64/php.exe (bundled runtime)`
  - `tpc_v0.6.6_windows_x64/WINDOWS-SETUP.txt, SDK/, ext/, examples/ (1382 total)`
  - total_files: 1382
- Verified bin: tpc.exe
- Verified extract_dir: tpc_v0.6.6_windows_x64
- Official install: Composer package, or Windows x64 release archive with bundled PHP/PHPX runtime+SDK.
- Install script notes: Archive is a full PHP distribution; main compiler is tpc.exe, php.exe is the bundled runtime.
- Conclusion: fixed. bin php.exe -> tpc.exe; wrapped 64bit; stripped sha256: hash prefix; notes.
