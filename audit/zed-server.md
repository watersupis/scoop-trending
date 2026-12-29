# zed-server

Upstream: https://github.com/zed-industries/zed
## 2026-12-29 — kept in bucket (component, by decision)

- Version: 1.33.0 (unchanged)
- Conclusion: ok. Kept in bucket per user decision; description and notes already state this is the Zed remote_server component for SSH remote development, not the Zed editor (editor: https://zed.dev/download). No manifest change needed.
- 证据链接:
  - Release: https://github.com/zed-industries/zed/releases/tag/v1.33.0
  - Windows 安装说明: 上游无 Windows 安装说明（组件由编辑器自动下载；编辑器下载页 https://zed.dev/download）
  - 安装脚本: 无
  - 资产直链: https://github.com/zed-industries/zed/releases/download/v1.33.0/zed-remote-server-windows-x86_64.zip ; https://github.com/zed-industries/zed/releases/download/v1.33.0/zed-remote-server-windows-aarch64.zip

## 2026-12-29 — fixed

- Version: 1.33.0
- Assets:
  - `zed-remote-server-windows-x86_64.zip` (42687488 bytes) sha256 `c6d508518b2e066d90f7a866cdd771dff069683cff4a3a5cd3c8c1b31a69ac05` (hash_source: asset_digest)
  - `zed-remote-server-windows-aarch64.zip` (38860800 bytes) sha256 `fd09b2fd7cb81435dde7c705ca50250a9d04288cf85a878df18482b2404264f4` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `remote_server.exe`
  - total_files: 1
- Verified bin: remote_server.exe
- Verified extract_dir: none (zip root)
- Official install: Zed editor from zed.dev/download; remote server normally auto-downloaded by editor for SSH remotes.
- Install script notes: Component binary only; no installer/registry writes.
- Conclusion: fixed. Description/notes clarified: remote_server component, not the Zed editor.
