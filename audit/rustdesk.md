# rustdesk

上游仓库：https://github.com/rustdesk/rustdesk

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/rustdesk/rustdesk/releases/tag/1.5.5
- Windows 安装说明: https://rustdesk.com/docs/en/client/#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/rustdesk/rustdesk/releases/download/1.5.5/rustdesk-1.5.5-x86_64.exe
  - https://github.com/rustdesk/rustdesk/releases/download/1.5.5/rustdesk-1.5.5-aarch64.exe
  - https://github.com/rustdesk/rustdesk/releases/download/1.5.5/rustdesk-1.5.5-x86-sciter.exe

- version: 1.5.5
- 资产：
  - `rustdesk-1.5.5-x86_64.exe` size=26389016 sha256=`24102101febd3cecd44a31b015c36221bb21bd5369a580435252b43353888cd9` hash_source=download
  - `rustdesk-1.5.5-aarch64.exe` size=24368152 sha256=`3fd8478ef23f6f017ebdd96cb1f3914f63c3330b5ea608f0f8649b64f0568166` hash_source=download
  - `rustdesk-1.5.5-x86-sciter.exe` size=13773848 sha256=`dca7952826f226cded9840240f47064acfa851dcfaadfb7d34db6cc46617b1d2` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `rustdesk-1.5.5-x86_64.exe` total_files=20
    - `.text`
    - `.rdata`
    - `.data`
    - `.pdata`
    - `.fptable`
    - `.rsrc/version.txt`
    - `.rsrc/ICON/1.ico`
    - `.rsrc/ICON/2`
    - `.rsrc/ICON/3`
    - `.rsrc/ICON/4.ico`
    - `.rsrc/ICON/5`
    - `.rsrc/ICON/6.ico`
    - `.rsrc/ICON/7.ico`
    - `.rsrc/ICON/8`
    - `.rsrc/ICON/9.ico`
    - `.rsrc/ICON/10`
    - `.rsrc/GROUP_ICON/1`
    - `.rsrc/MANIFEST/1`
    - `.reloc`
    - `CERTIFICATE`
  - `rustdesk-1.5.5-aarch64.exe` total_files=20
    - `.text`
    - `.rdata`
    - `.data`
    - `.pdata`
    - `.fptable`
    - `.rsrc/version.txt`
    - `.rsrc/ICON/1.ico`
    - `.rsrc/ICON/2`
    - `.rsrc/ICON/3`
    - `.rsrc/ICON/4.ico`
    - `.rsrc/ICON/5`
    - `.rsrc/ICON/6.ico`
    - `.rsrc/ICON/7.ico`
    - `.rsrc/ICON/8`
    - `.rsrc/ICON/9.ico`
    - `.rsrc/ICON/10`
    - `.rsrc/GROUP_ICON/1`
    - `.rsrc/MANIFEST/1`
    - `.reloc`
    - `CERTIFICATE`
  - `rustdesk-1.5.5-x86-sciter.exe` total_files=19
    - `.text`
    - `.rdata`
    - `.data`
    - `.fptable`
    - `.rsrc/version.txt`
    - `.rsrc/ICON/1.ico`
    - `.rsrc/ICON/2`
    - `.rsrc/ICON/3`
    - `.rsrc/ICON/4.ico`
    - `.rsrc/ICON/5`
    - `.rsrc/ICON/6.ico`
    - `.rsrc/ICON/7.ico`
    - `.rsrc/ICON/8`
    - `.rsrc/ICON/9.ico`
    - `.rsrc/ICON/10`
    - `.rsrc/GROUP_ICON/1`
    - `.rsrc/MANIFEST/1`
    - `.reloc`
    - `CERTIFICATE`
- 验证 bin: `["rustdesk.exe", "rustdesk.exe", "rustdesk.exe"]`
- extract_dir: `[]`
- 官方安装方式：Windows exe runs portable for attended support; Install inside the app (or MSI) installs the system service for unattended access, needs administrator.
- 安装脚本行为：rustdesk-1.5.5-x86_64.exe is a PE portable/installer dual-mode exe. Service install writes Program Files, registry and a Windows service; portable mode cannot operate UAC secure desktop without elevation. Old 64bit asset rustdesk-1.5.5-unsigned.tar.gz was a 269MB unsigned bundle, not the official Windows exe.
- 结论：fixed。64bit switched to official rustdesk-1.5.5-x86_64.exe (downloaded, PE x64 verified); shortcut; notes on portable vs service/admin. arm64/32bit exes downloaded and verified.
