# AnyPS5

Upstream: https://github.com/boykopovar/AnyPS5

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/boykopovar/AnyPS5/releases/tag/v0.1.6
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/boykopovar/AnyPS5/releases/download/v0.1.6/relinker-v0.1.6.exe

- Version: 0.1.6
- Conclusion: fixed
- Assets:
  - `relinker-v0.1.6.exe` (default, 6583012 bytes, sha256 `fd727920a0e83a80481154e928be202ce1f9a16531400c0d51a2f5ad661322a9`, hash_source=download)
- File listing (top level / bin layer):
  - `relinker-v0.1.6.exe (PE32+ console x86-64, downloaded)`
- Verified bin: `[["AnyPS5.exe", "relinker"], ["AnyPS5.exe", "anyps5"]]`
- Verified extract_dir: `null`
- Official install: Download relinker exe from Releases (or use the web converter); system PRX libraries are separate prx-windows-*.zip downloads.
- Install script notes: No install script. Single console exe, no registry/PATH/config writes; conversion output layout is chosen by CLI args.
- Changes: Downloaded and verified PE32+ x86-64, sha256 matches. bin now aliases relinker/anyps5; notes state this is the relinker only and the PRX libraries are a separate download not included.
- Commit: {"commit": "f86b59ae87079752fffb24683125fa441540100c"}
