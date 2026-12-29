# ghidra

Upstream: [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.2_build
- Windows 安装说明: https://github.com/NationalSecurityAgency/ghidra#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_12.2_build/ghidra_12.2_PUBLIC_20261016.zip


- Version: 12.2
- Assets:
  - `ghidra_12.2_PUBLIC_20261016.zip` (-, 569712708 bytes, sha256 `2c2cd776db3c1f6a097ba418922378ac3649cadd5e844a6f5f088ae628a7be67`, hash_source: asset_digest)
- File listing (top level / bin level, truncated; total_files=6823):
  - `ghidra_12.2_PUBLIC/`
  - `ghidra_12.2_PUBLIC/Extensions`
  - `ghidra_12.2_PUBLIC/GPL`
  - `ghidra_12.2_PUBLIC/GettingStarted.html`
  - `ghidra_12.2_PUBLIC/GettingStarted.md`
  - `ghidra_12.2_PUBLIC/Ghidra`
  - `ghidra_12.2_PUBLIC/LICENSE`
  - `ghidra_12.2_PUBLIC/bom.json`
  - `ghidra_12.2_PUBLIC/docker`
  - `ghidra_12.2_PUBLIC/docs`
  - `ghidra_12.2_PUBLIC/ghidraRun`
  - `ghidra_12.2_PUBLIC/ghidraRun.bat`
  - `ghidra_12.2_PUBLIC/licenses`
  - `ghidra_12.2_PUBLIC/server`
  - `ghidra_12.2_PUBLIC/support`
  - `-- executables: ghidra_12.2_PUBLIC/ghidraRun.bat`
  - `-- executables: ghidra_12.2_PUBLIC/GPL/DemanglerGnu/os/win_x86_64/demangler_gnu_v2_24.exe`
  - `-- executables: ghidra_12.2_PUBLIC/GPL/DemanglerGnu/os/win_x86_64/demangler_gnu_v2_41.exe`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/kernel-dbgeng.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/local-dbgeng-attach.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/local-dbgeng-ext.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/local-dbgeng-trace.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/local-dbgeng.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/remote-dbgeng.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-dbgeng/data/debugger-launchers/svrcx-dbgeng.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-x64dbg/data/debugger-launchers/local-x64dbg-attach.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Debug/Debugger-agent-x64dbg/data/debugger-launchers/local-x64dbg.bat`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Features/Decompiler/os/win_x86_64/decompile.exe`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Features/Decompiler/os/win_x86_64/sleigh.exe`
  - `-- executables: ghidra_12.2_PUBLIC/Ghidra/Features/FileFormats/os/win_x86_64/lzfse.exe`
- bin: `[["ghidraRun.bat", "ghidra"], ["support/analyzeHeadless.bat", "analyzeHeadless"]]`
- extract_dir: `"ghidra_12.2_PUBLIC"`
- Official install: Official: install JDK 25 64-bit, extract ghidra_<ver>_PUBLIC_<date>.zip, launch ghidraRun.bat. Multi-platform zip, no installer.
- Install script notes: No installer; zip root ghidra_12.2_PUBLIC/ with ghidraRun.bat, support/analyzeHeadless.bat, native win_x86_64 decompiler binaries. User config under ~/.ghidra.
- Conclusion: **fixed** - Manifest had no bin/extract_dir at all (installed nothing runnable); added extract_dir ghidra_$version_PUBLIC, bin ghidra/analyzeHeadless, Ghidra shortcut, suggest JDK 25, notes. Hash verified via asset digest (>500MB).
