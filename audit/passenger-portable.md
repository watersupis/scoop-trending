# passenger-portable

上游仓库：https://github.com/Zaneris/passenger

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Zaneris/passenger/releases/tag/v0.5.10
- Windows 安装说明: https://github.com/Zaneris/passenger#installing
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Zaneris/passenger/releases/download/v0.5.10/Passenger-windows-arm64-portable.zip
  - https://github.com/Zaneris/passenger/releases/download/v0.5.10/Passenger-windows-x64-portable.zip

- version: 0.5.10
- 资产：
  - `Passenger-windows-arm64-portable.zip` size=286353592 sha256=`babaa6574834cf6955d38b20f6ce5a8fd3b1d678e9d5dcfcd9dcac46ef5a9e51` hash_source=asset_digest
  - `Passenger-windows-x64-portable.zip` size=298676647 sha256=`73b46eb3ea99f5789d03a610434d68f06e26ec82d26b3291ebe453c582edf020` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `Passenger-windows-arm64-portable.zip` total_files=1500
    - `Passenger/`
    - `Passenger/Apache.Arrow.dll`
    - `Passenger/Apache.Arrow.Scalars.dll`
    - `Passenger/arm64/`
    - `Passenger/Avalonia.Base.dll`
    - `Passenger/Avalonia.Controls.dll`
    - `Passenger/Avalonia.Controls.WebView.dll`
    - `Passenger/Avalonia.DesignerSupport.dll`
    - `Passenger/Avalonia.Desktop.dll`
    - `Passenger/Avalonia.Dialogs.dll`
    - `Passenger/Avalonia.dll`
    - `Passenger/Avalonia.FreeDesktop.AtSpi.dll`
    - `Passenger/Avalonia.FreeDesktop.dll`
    - `Passenger/Avalonia.HarfBuzz.dll`
    - `Passenger/Avalonia.Headless.dll`
    - `Passenger/Avalonia.Markup.dll`
    - `Passenger/Avalonia.Markup.Xaml.dll`
    - `Passenger/Avalonia.Metal.dll`
    - `Passenger/Avalonia.MicroCom.dll`
    - `Passenger/Avalonia.Native.dll`
  - `Passenger-windows-x64-portable.zip` total_files=1502
    - `Passenger/`
    - `Passenger/Apache.Arrow.dll`
    - `Passenger/Apache.Arrow.Scalars.dll`
    - `Passenger/arm64/`
    - `Passenger/Avalonia.Base.dll`
    - `Passenger/Avalonia.Controls.dll`
    - `Passenger/Avalonia.Controls.WebView.dll`
    - `Passenger/Avalonia.DesignerSupport.dll`
    - `Passenger/Avalonia.Desktop.dll`
    - `Passenger/Avalonia.Dialogs.dll`
    - `Passenger/Avalonia.dll`
    - `Passenger/Avalonia.FreeDesktop.AtSpi.dll`
    - `Passenger/Avalonia.FreeDesktop.dll`
    - `Passenger/Avalonia.HarfBuzz.dll`
    - `Passenger/Avalonia.Headless.dll`
    - `Passenger/Avalonia.Markup.dll`
    - `Passenger/Avalonia.Markup.Xaml.dll`
    - `Passenger/Avalonia.Metal.dll`
    - `Passenger/Avalonia.MicroCom.dll`
    - `Passenger/Avalonia.Native.dll`
- 验证 bin: `[["Passenger.exe", "bin/passenger-ide.exe"], ["Passenger.exe", "bin/passenger-ide.exe"]]`
- extract_dir: `["Passenger", "Passenger"]`
- 官方安装方式：Portable zip: unpack anywhere, create data folder in Passenger folder to keep settings there; installer/winget also available.
- 安装脚本行为：Zip contains Passenger/Passenger.exe (GUI), Passenger/bin/passenger-ide.exe (CLI), passenger-helper.exe and runtimes (1502 files). No registry/PATH; portable data in Passenger/data when present.
- 结论：fixed。bin now also shims bin/passenger-ide.exe (official CLI), shortcut added, persist=data, suggest .NET SDK for building projects. extract_dir=Passenger verified via zip central directory; hashes via asset digest.
