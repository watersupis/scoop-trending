# Codex-X-portable

Upstream: https://github.com/yynxxxxx/Codex-X

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/yynxxxxx/Codex-X/releases/tag/v0.3.38
- Windows 安装说明: https://github.com/yynxxxxx/Codex-X#桌面端安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/yynxxxxx/Codex-X/releases/download/v0.3.38/Codex-X-0.3.38-windows-x64-portable.zip

- Version: 0.3.38
- Conclusion: fixed
- Assets:
  - `Codex-X-0.3.38-windows-x64-portable.zip` (default, 9488950 bytes, sha256 `13b659f383a295146d0c1f9d0620871ead1a7f4703151f572c58c98323a9c225`, hash_source=download)
- File listing (top level / bin layer):
  - `Codex-X.exe`
  - `Codex-X.portable`
  - `README-portable.txt`
  - `THIRD_PARTY_NOTICES.md`
- Verified bin: `"Codex-X.exe"`
- Verified extract_dir: `null`
- Official install: Download portable zip (or MSI) from Releases, unzip and run Codex-X.exe; keep Codex-X.portable marker beside it.
- Install script notes: No install script. README-portable.txt in zip: no installation required, portable edition uses manual downloads instead of in-app installation, WebView2 Runtime required. Database defaults to ~/.codexx/codexx.db.
- Changes: Zip downloaded: Codex-X.exe + Codex-X.portable + README at root, sha256 matches, bin correct. Added shortcut and notes (WebView2, marker file, db path).
- Commit: {"commit": "d9cf28433287a7039d0ba5554d0a556ffc0e9279"}
