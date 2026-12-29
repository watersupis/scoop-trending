# Hentai-Park-portable

Upstream: https://github.com/twobirdsfly/Hentai-Park

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/twobirdsfly/Hentai-Park/releases/tag/v0.15.6
- Windows 安装说明: https://github.com/twobirdsfly/Hentai-Park#下载与平台
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/twobirdsfly/Hentai-Park/releases/download/v0.15.6/HentaiPark-0.15.6-87-windows-arm64-portable-unsigned.zip
  - https://github.com/twobirdsfly/Hentai-Park/releases/download/v0.15.6/HentaiPark-0.15.6-87-windows-x64-portable-unsigned.zip

- Version: 0.15.6
- Conclusion: fixed
- Assets:
  - `HentaiPark-0.15.6-87-windows-arm64-portable-unsigned.zip` (arm64, 91692000 bytes, sha256 `fc70ae61596c3eeb7d230687075b976428ced3f022c85fd1f6604f875910c2f5`, hash_source=asset_digest)
  - `HentaiPark-0.15.6-87-windows-x64-portable-unsigned.zip` (64bit, 94545931 bytes, sha256 `58666834a63b7dd838595b3bf9b7e99b66bed071aa7f8c5c3973fdd29e72455e`, hash_source=asset_digest)
- File listing (top level / bin layer, truncated, total_files=691):
  - `clretwrc.dll`
  - `clrgc.dll`
  - `clrgcexp.dll`
  - `clrjit.dll`
  - `CommunityToolkit.Mvvm.dll`
  - `coreclr.dll`
  - `CoreMessagingXP.dll`
  - `createdump.exe`
  - `dcompi.dll`
  - `DirectML.dll`
  - `dwmcorei.dll`
  - `DwmSceneI.dll`
  - `DWriteCore.dll`
  - `e_sqlite3.dll`
  - `HentaiPark.deps.json`
  - `HentaiPark.dll`
  - `HentaiPark.exe`
  - `HentaiPark.pdb`
  - `HentaiPark.pri`
  - `HentaiPark.runtimeconfig.json`
  - `hostfxr.dll`
  - `hostpolicy.dll`
  - `marshal.dll`
  - `Microsoft.CSharp.dll`
  - `Microsoft.Data.Sqlite.dll`
  - `Microsoft.DiaSymReader.Native.amd64.dll`
  - `Microsoft.DirectManipulation.dll`
  - `Microsoft.Foundation.winmd`
  - `Microsoft.Graphics.Display.dll`
  - `Microsoft.Graphics.Imaging.dll`
  - `Microsoft.Graphics.Imaging.Projection.dll`
  - `Microsoft.Graphics.Imaging.winmd`
  - `Microsoft.Graphics.ImagingInternal.ImageObjectRemover.winmd`
  - `Microsoft.Graphics.ImagingInternal.winmd`
  - `Microsoft.Graphics.Internal.Imaging.winmd`
  - `Microsoft.Graphics.winmd`
  - `Microsoft.InputStateManager.dll`
  - `Microsoft.InteractiveExperiences.Projection.dll`
  - `Microsoft.Internal.FrameworkUdk.dll`
  - `Microsoft.ML.OnnxRuntime.dll`
- Verified bin: `"HentaiPark.exe"`
- Verified extract_dir: `null`
- Official install: Windows x64/ARM64 installer or portable ZIP from Releases (Android recommended by upstream; Windows is a prototype).
- Install script notes: No install script. Portable zip is a self-contained .NET app folder (HentaiPark.exe + runtime dlls at root, 691 files), unsigned.
- Changes: bin verified at zip root for both arches (central-directory listing), hashes match digests. checkver/autoupdate fixed: asset names embed a changing build number (0.15.6-87, latest 0.19.0-105) that was hardcoded as 87 - now captured via named group $matchBuild from the assets API. Added shortcut, notes (18+, unsigned, prototype).
- Commit: {"commit": "385a1c3e2a58f1b739e60f5cf4699a20e1e9cd98"}
