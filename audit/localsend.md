# localsend

Upstream: https://github.com/localsend/localsend

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/localsend/localsend/releases/tag/v1.19.1
- Windows 安装说明: https://github.com/localsend/localsend#download
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/localsend/localsend/releases/download/v1.19.1/LocalSend-1.19.1-windows-x86-64.zip
  - https://github.com/localsend/localsend/releases/download/v1.19.1/LocalSend-1.19.1-windows-arm-64.zip

- Version: 1.19.1
- Conclusion: fixed
- Changes: Replaced arm64-only CLI exe with GUI portable zips (64bit + arm64); bin localsend_app.exe/shortcuts/persist settings.json set from verified contents.
- Official install: Windows: WinGet/Scoop/Chocolatey, EXE installer, or portable ZIP (GUI app); a separate LocalSend-CLI asset exists for the command-line build.
- Install script notes: Old manifest only had the arm64 CLI exe - no 64bit build and not the GUI app the package name implies. Switched to the portable GUI zips for x86-64 and arm64, verified contents, added shortcut. Settings live in app data outside the install dir.
- Verified bin: `"localsend_app.exe"`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| LocalSend-1.19.1-windows-x86-64.zip | 26125828 | d1053adabb90d8bf957506edb6579be72470fd9fded855b12fa5d06b59994250 | download |
| LocalSend-1.19.1-windows-arm-64.zip | 24574486 | f9b7e17bb06e2e07a44fb7353ca71c4aa0cb3d466948c17a144e90f5bae45443 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 61 files total, showing first 60:

```text
data/app.so
data/icudtl.dat
data/flutter_assets/packages/
data/flutter_assets/AssetManifest.bin
data/flutter_assets/FontManifest.json
data/flutter_assets/NativeAssetsManifest.json
data/flutter_assets/NOTICES.Z
data/flutter_assets/assets/CHANGELOG.md
data/flutter_assets/assets/img/logo-128.png
data/flutter_assets/assets/img/logo-256.png
data/flutter_assets/assets/img/logo-32-black.png
data/flutter_assets/assets/img/logo-32-white.png
data/flutter_assets/assets/img/logo-32.png
data/flutter_assets/assets/img/logo-512-white.png
data/flutter_assets/assets/img/logo-512.png
data/flutter_assets/assets/img/logo.ico
data/flutter_assets/fonts/MaterialIcons-Regular.otf
data/flutter_assets/packages/flex_color_picker/
data/flutter_assets/packages/system_date_time_format/
data/flutter_assets/packages/wakelock_plus/
data/flutter_assets/packages/wechat_assets_picker/
data/flutter_assets/packages/yaru/
data/flutter_assets/packages/flex_color_picker/assets/opacity.png
data/flutter_assets/packages/system_date_time_format/web/system_date_time_format.min.js
data/flutter_assets/packages/wakelock_plus/assets/no_sleep.js
data/flutter_assets/packages/wechat_assets_picker/assets/
data/flutter_assets/packages/wechat_assets_picker/assets/icon/indicator-live-photos.png
data/flutter_assets/packages/yaru/assets/yaru_icons.otf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-B.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-BI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-L.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-LI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-M.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-MI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-R.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-RI.ttf
data/flutter_assets/packages/yaru/assets/fonts/UbuntuMono-Regular.ttf
data/flutter_assets/shaders/ink_sparkle.frag
data/flutter_assets/shaders/stretch_effect.frag
connectivity_plus_plugin.dll
dartjni.dll
desktop_drop_plugin.dll
dynamic_color_plugin.dll
file_selector_windows_plugin.dll
flutter_windows.dll
gal_plugin.dll
localsend_app.exe
msvcp140.dll
pasteboard_plugin.dll
permission_handler_windows_plugin.dll
rust_lib_localsend_app.dll
screen_retriever_windows_plugin.dll
settings.json
system_date_time_format_plugin.dll
tray_manager_plugin.dll
uri_content_plugin.dll
url_launcher_windows_plugin.dll
vcruntime140_1.dll
vcruntime140.dll
window_manager_plugin.dll
```

Asset `arm64` - 61 files total, showing first 60:

```text
data/app.so
data/icudtl.dat
data/flutter_assets/packages/
data/flutter_assets/AssetManifest.bin
data/flutter_assets/FontManifest.json
data/flutter_assets/NativeAssetsManifest.json
data/flutter_assets/NOTICES.Z
data/flutter_assets/assets/CHANGELOG.md
data/flutter_assets/assets/img/logo-128.png
data/flutter_assets/assets/img/logo-256.png
data/flutter_assets/assets/img/logo-32-black.png
data/flutter_assets/assets/img/logo-32-white.png
data/flutter_assets/assets/img/logo-32.png
data/flutter_assets/assets/img/logo-512-white.png
data/flutter_assets/assets/img/logo-512.png
data/flutter_assets/assets/img/logo.ico
data/flutter_assets/fonts/MaterialIcons-Regular.otf
data/flutter_assets/packages/flex_color_picker/
data/flutter_assets/packages/system_date_time_format/
data/flutter_assets/packages/wakelock_plus/
data/flutter_assets/packages/wechat_assets_picker/
data/flutter_assets/packages/yaru/
data/flutter_assets/packages/flex_color_picker/assets/opacity.png
data/flutter_assets/packages/system_date_time_format/web/system_date_time_format.min.js
data/flutter_assets/packages/wakelock_plus/assets/no_sleep.js
data/flutter_assets/packages/wechat_assets_picker/assets/
data/flutter_assets/packages/wechat_assets_picker/assets/icon/indicator-live-photos.png
data/flutter_assets/packages/yaru/assets/yaru_icons.otf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-B.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-BI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-L.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-LI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-M.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-MI.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-R.ttf
data/flutter_assets/packages/yaru/assets/fonts/Ubuntu-RI.ttf
data/flutter_assets/packages/yaru/assets/fonts/UbuntuMono-Regular.ttf
data/flutter_assets/shaders/ink_sparkle.frag
data/flutter_assets/shaders/stretch_effect.frag
connectivity_plus_plugin.dll
dartjni.dll
desktop_drop_plugin.dll
dynamic_color_plugin.dll
file_selector_windows_plugin.dll
flutter_windows.dll
gal_plugin.dll
localsend_app.exe
msvcp140.dll
pasteboard_plugin.dll
permission_handler_windows_plugin.dll
rust_lib_localsend_app.dll
screen_retriever_windows_plugin.dll
settings.json
system_date_time_format_plugin.dll
tray_manager_plugin.dll
uri_content_plugin.dll
url_launcher_windows_plugin.dll
vcruntime140_1.dll
vcruntime140.dll
window_manager_plugin.dll
```
