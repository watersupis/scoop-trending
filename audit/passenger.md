# passenger

上游仓库：https://github.com/Zaneris/passenger

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Zaneris/passenger/releases/tag/v0.5.10
- Windows 安装说明: https://github.com/Zaneris/passenger#installing
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Zaneris/passenger/releases/download/v0.5.10/Passenger-debugger-win-x86.zip
  - https://github.com/Zaneris/passenger/releases/download/v0.5.10/Passenger-windows-arm64.exe
  - https://github.com/Zaneris/passenger/releases/download/v0.5.10/Passenger-windows-x64.exe

- version: 0.5.10
- 资产：
  - `Passenger-debugger-win-x86.zip` size=32749026 sha256=`6ec6740786cc3d17cee3e4d753dc451da70cbc6994dde342256d67280dd6de4c` hash_source=download
  - `Passenger-windows-arm64.exe` size=303309680 sha256=`e8b7ed6ed1783343d7d1a5d07f63616d7ddb219c0b198d1755b864cd284c6a34` hash_source=asset_digest
  - `Passenger-windows-x64.exe` size=318540344 sha256=`15c6e614773233dd2c9ae89466198b0d59553457232873d0a0a15fc5576e5396` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `Passenger-debugger-win-x86.zip` total_files=192
    - `Microsoft.CSharp.dll`
    - `Microsoft.Extensions.Caching.Abstractions.dll`
    - `Microsoft.Extensions.Configuration.Abstractions.dll`
    - `Microsoft.Extensions.DependencyInjection.Abstractions.dll`
    - `Microsoft.Extensions.Diagnostics.Abstractions.dll`
    - `Microsoft.Extensions.FileProviders.Abstractions.dll`
    - `Microsoft.Extensions.Hosting.Abstractions.dll`
    - `Microsoft.Extensions.Logging.Abstractions.dll`
    - `Microsoft.Extensions.Options.dll`
    - `Microsoft.Extensions.Primitives.dll`
    - `Microsoft.VisualBasic.Core.dll`
    - `Microsoft.VisualBasic.dll`
    - `Microsoft.Win32.Primitives.dll`
    - `Microsoft.Win32.Registry.dll`
    - `System.AppContext.dll`
    - `System.Buffers.dll`
    - `System.Collections.Concurrent.dll`
    - `System.Collections.Immutable.dll`
    - `System.Collections.NonGeneric.dll`
    - `System.Collections.Specialized.dll`
  - `Passenger-windows-arm64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
  - `Passenger-windows-x64.exe` total_files=1
    - `(single exe asset; not fully downloaded, hash via asset digest)`
- 验证 bin: `["passenger-helper.exe", "passenger.exe", "passenger.exe"]`
- extract_dir: `[]`
- 官方安装方式：Windows installer (x64/Arm64, per-user, no admin, adds passenger-ide to PATH) or winget install PassengerIDE.Passenger; portable zip also published.
- 安装脚本行为：Passenger-windows-*.exe is a Velopack Setup (verified strings: Velopack Setup 1.2.161): running it installs to %LocalAppData% and creates shortcuts/PATH, it is not the IDE. The 32bit asset was Passenger-debugger-win-x86.zip containing only passenger-helper.exe + DLLs, not the IDE.
- 结论：deprecated。Deprecated: shimmed bin was the installer, 32bit was a debugger helper. Use passenger-portable (same IDE from the official portable zip) or the official installer/winget. Duplicate judgment: passenger-portable is the Scoop-correct form; keeping both would duplicate the same program.
