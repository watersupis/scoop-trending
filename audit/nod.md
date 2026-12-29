# nod

Upstream: https://github.com/n8n-io/nod

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/n8n-io/nod/releases/tag/nod-v0.11.4
- Windows 安装说明: https://nod.n8n.io/docs/get-started/install-desktop/
- 安装脚本: https://github.com/n8n-io/nod/releases/download/nod-v0.11.4/nod-install.ps1
- 资产直链:
  - https://github.com/n8n-io/nod/releases/download/nod-v0.11.4/nod-Runtime-win32-x64.tar.gz

- Version: 0.11.4
- Conclusion: deprecated
- Changes: Moved to deprecated/ with notes: use the official Setup/bootstrapper (runtime bundle + WSL setup not expressible in Scoop).
- Official install: Download nod-Setup-x64.exe from GitHub releases / nod.n8n.io (Windows 11 preview), or the nod-install.ps1 bootstrapper which downloads both the Setup exe and the 1.3GB nod-Runtime-win32-x64.tar.gz, verifies hashes/signature, installs to %LOCALAPPDATA%\Programs\nod (HKCU\Software\nod InstallDir) and asks for admin approval to install WSL if missing.
- Install script notes: Old manifest pointed at the Runtime tarball alone (1.3GB component, no bin) - not the app. The Setup exe is an NSIS installer whose runtime payload is supplied beside it by the bootstrapper and which sets up WSL; a portable Scoop extract cannot reproduce that. Contents of the Setup exe were listed with 7zz to confirm nod.exe/resources layout before deciding.
- Verified bin: `{"64bit": null}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| nod-Setup-x64.exe | 320178832 | 053ccd3f9958c657e5382a56dffa2fa9ae2bc22d55bbef2989b246255996ccf7 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 20810 files total, showing first 60:

```text
[0]
[0]
$PLUGINSDIR/System.dll
$PLUGINSDIR/nsExec.dll
LICENSE
LICENSES.chromium.html
chrome_100_percent.pak
chrome_200_percent.pak
concrt140.dll
d3dcompiler_47.dll
dxcompiler.dll
electron_wer.dll
ffmpeg.dll
icudtl.dat
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_atomic_wait.dll
msvcp140_codecvt_ids.dll
nod.exe
resources.pak
snapshot_blob.bin
v8_context_snapshot.bin
vccorlib140.dll
vcruntime140.dll
vcruntime140_1.dll
vcruntime140_threads.dll
version
vk_swiftshader.dll
vk_swiftshader_icd.json
vulkan-1.dll
locales/af.pak
locales/am.pak
locales/ar.pak
locales/bg.pak
locales/bn.pak
locales/ca.pak
locales/cs.pak
locales/da.pak
locales/de.pak
locales/el.pak
locales/en-GB.pak
locales/en-US.pak
locales/es-419.pak
locales/es.pak
locales/et.pak
locales/fa.pak
locales/fi.pak
locales/fil.pak
locales/fr.pak
locales/gu.pak
locales/he.pak
locales/hi.pak
locales/hr.pak
locales/hu.pak
locales/id.pak
locales/it.pak
locales/ja.pak
locales/kn.pak
locales/ko.pak
```
