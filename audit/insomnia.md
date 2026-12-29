# insomnia

Upstream: https://github.com/Kong/insomnia

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Kong/insomnia/releases/tag/core%4013.5.0
- Windows 安装说明: https://github.com/Kong/insomnia#get-started-for-free
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Kong/insomnia/releases/download/core%4013.5.0/Insomnia.Core-nsis-13.5.0.exe

- Version: 13.5.0
- Conclusion: fixed
- Changes: URL changed from Squirrel installer shimmed as the app to NSIS installer extracted portably (#/dl.7z + nested app-64.7z expand); bin/shortcuts Insomnia.exe; hash from asset digest (>500MB).
- Official install: Download from insomnia.rest / GitHub releases. Windows builds are installers only: Insomnia.Core-<version>.exe (Squirrel) and Insomnia.Core-nsis-<version>.exe (electron-builder NSIS, the one latest.yml points to); Insomnia.Core-<version>.zip is the macOS .app build, not Windows (verified by downloading and listing it).
- Install script notes: Old manifest renamed the 675MB Squirrel installer to insomnia.exe and shimmed it - running it would run the installer, not the app. Switched to the NSIS installer extracted portably via #/dl.7z with pre_install expanding the nested $PLUGINSDIR/app-64.7z (electron-builder layout, same as lobehub-desktop verified locally); asset is 575MB (>500MB) so hash verified via GitHub asset digest, exe name Insomnia.exe from productName (macOS zip Contents/MacOS/Insomnia). Electron user data stays in %APPDATA%.
- Verified bin: `"Insomnia.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| Insomnia.Core-nsis-13.5.0.exe | 575459512 | 3b8280225ba96bb89258385502786801fff055673e890b39b18454d72e81332e | asset_digest |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 0 files total:

```text
Insomnia.Core-nsis-13.5.0.exe (575459512 bytes, >500MB - not downloaded; hash from GitHub asset digest. electron-builder NSIS per latest.yml: $PLUGINSDIR/app-64.7z containing Insomnia.exe - productName verified from the macOS zip Insomnia.app/Contents/MacOS/Insomnia, which was downloaded and listed; note Insomnia.Core-13.5.0.zip is the macOS build, not Windows)
```
