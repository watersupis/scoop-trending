# rustfs

上游仓库：https://github.com/rustfs/rustfs

## 2026-12-29 审核

- version: 1.1.0
- 资产：
  - `rustfs-windows-x86_64-v1.1.0.zip` size=222638299 sha256=`4252b25f06682cd08de9b4a97ed5aed95dad3fa0c8cb0cf46b7f08a7276ac664` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `rustfs-windows-x86_64-v1.1.0.zip` total_files=1
    - `rustfs.exe`
- 验证 bin: `["rustfs.exe"]`
- extract_dir: `[]`
- 官方安装方式：install_rustfs.sh one-click (Linux), Docker, or release binary; S3-compatible object storage server.
- 安装脚本行为：Windows zip contains a single rustfs.exe (222MB). Server data/config via CLI args and RUSTFS_* env vars; no installer/service on Windows.
- 结论：fixed。URL switched from rustfs-windows-x86_64-latest.zip (mutable name, hash breaks when latest moves) to versioned rustfs-windows-x86_64-v1.1.0.zip, same digest; autoupdate template fixed; notes on data dir/env. Listing via zip central directory, hash via asset digest.
