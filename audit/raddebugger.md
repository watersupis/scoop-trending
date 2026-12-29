# raddebugger

上游仓库：https://github.com/EpicGames/raddebugger

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/EpicGames/raddebugger/releases/tag/v0.9.29-alpha
- Windows 安装说明: https://github.com/EpicGames/raddebugger#windows-x64
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/EpicGames/raddebugger/releases/download/v0.9.29-alpha/raddbg.exe
  - https://github.com/EpicGames/raddebugger/releases/download/v0.9.29-alpha/radlink.exe

- version: 0.9.29-alpha
- 资产：
  - `raddbg.exe` size=4760224 sha256=`a9ccb5f4894b530ec22019ae39128d24226ec377b9861c718fa701121eb80879` hash_source=download
  - `radlink.exe` size=1341088 sha256=`ce5b5106392a49548f727ac37f86d38c4f5a15ae40e1f49a5a3cfd6ea632401a` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `raddbg.exe` total_files=14
    - `.text`
    - `.rdata`
    - `.data`
    - `.pdata`
    - `.fptable`
    - `.raddbg`
    - `.rdbgia`
    - `.tls`
    - `_RDATA`
    - `.rsrc/ICON/1`
    - `.rsrc/GROUP_ICON/1`
    - `.rsrc/MANIFEST/1`
    - `.reloc`
    - `CERTIFICATE`
  - `radlink.exe` total_files=12
    - `.text`
    - `.rdata`
    - `.data`
    - `.pdata`
    - `.fptable`
    - `.raddbg`
    - `.rdbgia`
    - `.tls`
    - `_RDATA`
    - `.rsrc/MANIFEST/1`
    - `.reloc`
    - `CERTIFICATE`
- 验证 bin: `[["raddebugger.exe", ["raddebugger.exe", "raddbg"], "radlink.exe"]]`
- extract_dir: `[]`
- 官方安装方式：Download raddbg.exe (and radlink.exe linker) from GitHub Releases and run; build from source needs MSVC/Clang + Windows SDK.
- 安装脚本行为：Bare single exes, no installer/registry/PATH. Alpha releases are marked latest on GitHub.
- 结论：fixed。Added radlink.exe as second url/bin (official companion linker); bin alias raddbg added. Both exes downloaded, hashes verified.
