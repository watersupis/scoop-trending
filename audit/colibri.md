# colibri

Upstream: [JustVugg/colibri](https://github.com/JustVugg/colibri)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/JustVugg/colibri/releases/tag/v2.5.0
- Windows 安装说明: https://github.com/JustVugg/colibri#install
- 安装脚本: https://github.com/JustVugg/colibri/blob/HEAD/install.ps1
- 资产直链:
  - https://github.com/JustVugg/colibri/releases/download/v2.5.0/colibri-v2.5.0-windows-x86_64.zip


- Version: 2.5.0
- Assets:
  - `colibri-v2.5.0-windows-x86_64.zip` (-, 27779268 bytes, sha256 `6e3b0e85705fb52a4ddbd2990878342f44674d02e2f43e543e6d7664c74c88d1`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=163):
  - `LICENSE`
  - `audio_dmel.py`
  - `autotune.py`
  - `cluster.py`
  - `coli`
  - `coli.cmd`
  - `colibri-desktop.exe`
  - `colibri-tui.exe`
  - `colibri.exe`
  - `commands.py`
  - `compaction.py`
  - `connect.py`
  - `deepseek_v4.exe`
  - `deepseek_v41.exe`
  - `doctor.py`
  - `ergo.exe`
  - `family_registry.py`
  - `gliner_decide.exe`
  - `glm53.exe`
  - `hy4_flash.exe`
  - `image_engine.py`
  - `inkling.exe`
  - `kimi_k3.exe`
  - `launch.py`
  - `launch_models.py`
  - `-- executables: coli.cmd`
  - `-- executables: colibri-desktop.exe`
  - `-- executables: colibri-tui.exe`
  - `-- executables: colibri.exe`
  - `-- executables: deepseek_v4.exe`
  - `-- executables: deepseek_v41.exe`
  - `-- executables: ergo.exe`
  - `-- executables: gliner_decide.exe`
  - `-- executables: glm53.exe`
  - `-- executables: hy4_flash.exe`
  - `-- executables: inkling.exe`
  - `-- executables: kimi_k3.exe`
  - `-- executables: laya.exe`
  - `-- executables: mimo.exe`
  - `-- executables: nemochonk.exe`
- bin: `"colibri.exe"`
- extract_dir: `null`
- Official install: Official: desktop setup.exe, or terminal install.ps1 (irm|iex) which fetches the terminal zip; engine package and model download on first launch.
- Install script notes: install.ps1 installs under %LOCALAPPDATA%\colibri, verifies signed component index + zip sha256, adds bin to user PATH and Start-menu shortcuts (unless -NoShortcuts). Zip here contains colibri.exe/colibri-desktop.exe/colibri-tui.exe + engine exes + Python launcher scripts.
- Conclusion: **fixed** - Added Colibri desktop shortcut and notes (first-launch engine/model download).
