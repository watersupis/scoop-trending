# voicebox

Upstream: https://github.com/jamiepine/voicebox

## 2026-12-29 — ok

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/jamiepine/voicebox/releases/tag/v0.7.3
- Windows 安装说明: https://github.com/jamiepine/voicebox#download
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/jamiepine/voicebox/releases/download/v0.7.3/Voicebox_0.7.3_x64-setup.exe

- Version: 0.7.3
- Assets:
  - `Voicebox_0.7.3_x64-setup.exe` (566493514 bytes) sha256 `204f1fbbd18ebf146ee357e0dd8afb26e61b6bbaf9df68628e2982b425076b75` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `NSIS payload: voicebox.exe (verified by download+NSIS listing in prior fix, hash matches digest)`
- Verified bin: voicebox.exe
- Verified extract_dir: none (NSIS extracted via #/dl.7z)
- Official install: Windows MSI/setup download; CUDA server auto-downloads in app on NVIDIA.
- Install script notes: Tauri NSIS installer extracted portably, $PLUGINSDIR/uninstall removed in pre_install.
- Conclusion: ok. Quick recheck (>500MB, digest only): hash matches manifest, bin/shortcut already verified. No change.
