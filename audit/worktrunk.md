# worktrunk

Upstream: https://github.com/max-sixty/worktrunk

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/max-sixty/worktrunk/releases/tag/v0.85.1
- Windows 安装说明: https://github.com/max-sixty/worktrunk#install
- 安装脚本: https://github.com/max-sixty/worktrunk/releases/download/v0.85.1/worktrunk-installer.ps1
- 资产直链:
  - https://github.com/max-sixty/worktrunk/releases/download/v0.85.1/worktrunk-x86_64-pc-windows-msvc.zip

- Version: 0.85.1
- Assets:
  - `worktrunk-x86_64-pc-windows-msvc.zip` (18384203 bytes) sha256 `eca646c420de77942c64680aeb66a361ef70304530bf853ae573f7ba5a46c893` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `wt.exe`
  - `git-wt.exe`
  - total_files: 2
- Verified bin: wt.exe, git-wt.exe
- Verified extract_dir: none (zip root)
- Official install: winget or cargo-dist install.ps1.
- Install script notes: install.ps1 installs to ~/.cargo/bin, edits user PATH; wt conflicts with Windows Terminal wt (already in notes).
- Conclusion: ok. Quick recheck: digest matches, bin/notes correct. No change.
