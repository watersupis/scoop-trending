# lobehub-desktop

Upstream: https://github.com/lobehub/lobehub

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/lobehub/lobehub/releases/tag/v2.3.12
- Windows 安装说明: https://lobehub.com/docs/usage/getting-started/get-lobehub
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/lobehub/lobehub/releases/download/v2.3.12/LobeHub-2.3.12-setup.exe

- Version: 2.3.12
- Conclusion: fixed
- Changes: Asset changed to LobeHub setup.exe (#/dl.7z portable extract); bin/shortcuts/pre_install set from verified NSIS contents; license corrected.
- Official install: Desktop app from GitHub releases: LobeHub-<version>-setup.exe (NSIS, electron-builder) on Windows; dmg/AppImage/deb/rpm elsewhere.
- Install script notes: Old manifest used lobehub-desktop-<version>.tar.gz (Linux/source bundle) with bin pointing at resources/app.asar.unpacked/node_modules/node-gyp/gyp/gyp.bat - not a Windows program. Switched to the NSIS setup exe extracted portably via #/dl.7z (contents listed with 7zz, real app exe verified), pre_install expands nested $PLUGINSDIR/app-64.7z (LobeHub.exe verified inside with 7zz) and removes $PLUGINSDIR/$R0, shortcut added. License is the LobeHub Community License, not unknown.
- Verified bin: `"LobeHub.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| LobeHub-2.3.12-setup.exe | 172337792 | d43c3590d5f145f53d79de512932e86a55c3612f2fc4c040f9e1a0caa8c3a7c0 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 11 files total:

```text
$PLUGINSDIR/System.dll
$PLUGINSDIR/UAC.dll
$PLUGINSDIR/StdUtils.dll
$PLUGINSDIR/nsDialogs.dll
$PLUGINSDIR/modern-wizard.bmp
$PLUGINSDIR/modern-header.bmp
$PLUGINSDIR/nsExec.dll
$PLUGINSDIR/app-64.7z
$PLUGINSDIR/nsis7z.dll
$R0/Uninstall LobeHub.exe
$PLUGINSDIR/WinShell.dll
$PLUGINSDIR/app-64.7z -> LobeHub.exe, locales/, resources/app.asar.unpacked/..., resources/elevate.exe (69 entries, listed with 7zz)
```
