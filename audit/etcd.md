# etcd

Upstream: [etcd-io/etcd](https://github.com/etcd-io/etcd)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/etcd-io/etcd/releases/tag/v3.7.5
- Windows 安装说明: https://github.com/etcd-io/etcd#getting-etcd
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/etcd-io/etcd/releases/download/v3.7.5/etcd-v3.7.5-windows-amd64.zip


- Version: 3.7.5
- Assets:
  - `etcd-v3.7.5-windows-amd64.zip` (-, 24518734 bytes, sha256 `48c4cf4a13823cef7715c13de14e1709c555476c3eb5d47944fcb942ee926b4b`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=48):
  - `etcd-v3.7.5-windows-amd64/`
  - `etcd-v3.7.5-windows-amd64/Documentation`
  - `etcd-v3.7.5-windows-amd64/README-etcdctl.md`
  - `etcd-v3.7.5-windows-amd64/README-etcdutl.md`
  - `etcd-v3.7.5-windows-amd64/README.md`
  - `etcd-v3.7.5-windows-amd64/READMEv2-etcdctl.md`
  - `etcd-v3.7.5-windows-amd64/etcd.exe`
  - `etcd-v3.7.5-windows-amd64/etcdctl.exe`
  - `etcd-v3.7.5-windows-amd64/etcdutl.exe`
  - `-- executables: etcd-v3.7.5-windows-amd64/etcdutl.exe`
  - `-- executables: etcd-v3.7.5-windows-amd64/etcdctl.exe`
  - `-- executables: etcd-v3.7.5-windows-amd64/etcd.exe`
- bin: `["etcd.exe", "etcdctl.exe", "etcdutl.exe"]`
- extract_dir: `"etcd-v3.7.5-windows-amd64"`
- Official install: Official: pre-built release binaries for Windows from GitHub Releases.
- Install script notes: No installer; zip contains etcd.exe, etcdctl.exe, etcdutl.exe + Documentation. Data dir is wherever etcd is run / --data-dir.
- Conclusion: **fixed** - bin now includes etcdctl.exe and etcdutl.exe, not just etcd.exe.
