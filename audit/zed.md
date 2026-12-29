# zed

Upstream: https://github.com/zed-industries/zed

## 2026-12-29 — added to bucket

- Version: 1.33.0
- Conclusion: ok (new manifest). Official Windows asset is an Inno Setup installer (no portable zip); manifest extracts it portably with Scoop's Expand-InnoArchive (`{app}` + `{code_GetInstallDir}`), the same pattern ScoopInstaller/Extras uses for zed 1.33.0. Installer is not run: no registry/PATH/context-menu/file-association writes.
- Assets (both downloaded, sha256 measured, matches GitHub asset digest):
  - `Zed-x86_64.exe` (71222488 bytes) sha256 `24dc5959b4b39de3e547176bd09c0fb8a2705e0cc66625f56eff54d775f395d5` (hash_source: download)
  - `Zed-aarch64.exe` (62748832 bytes) sha256 `915776739206037ecffbf46d1c4c12dc570a8543dabb4392381035897e7578bc` (hash_source: download)
- File listing: Inno Setup 6.4.3 payload; 7zz sees only the PE stub and innoextract 1.9 cannot parse setup data 6.4.3, so layout verified from upstream `zed.iss` [Files] + `script/bundle-windows.ps1` CollectFiles instead of local unpack:
  - `Zed.exe` (editor, shortcut target)
  - `bin/zed.exe` (CLI, bin shim), `bin/zed` (shell script)
  - `tools/auto_update_helper.exe`
  - `conpty.dll`, `x64/OpenConsole.exe`, `arm64/OpenConsole.exe` (x64 package; arm64 package has `arm64/OpenConsole.exe`)
  - `appx/Zed.appx`, `appx/explorer_command.dll` (Explorer context-menu sparse package, not registered in portable extract)
- Verified bin: `bin\zed.exe`; shortcuts: `zed.exe` -> Zed; extract_dir: none (Inno extract to install dir)
- Official install: download page installer or `winget install -e --id ZedIndustries.Zed`; per-user Inno installer (PrivilegesRequired=lowest) to `%LOCALAPPDATA%\Programs\Zed`, optional desktop icon, Explorer context menu, file associations, add-to-path tasks; settings/extensions in user profile; auto-update checks after first install. Requires DirectX 11 GPU.
- Install script notes: `script/bundle-windows.ps1` builds Zed.exe + cli.exe (renamed bin/zed.exe) + auto_update_helper.exe, bundles ConPTY/OpenConsole, compiles `crates/zed/resources/windows/zed.iss` with Inno Setup; no hardcoded credentials, only extra download is Microsoft ConPTY nupkg with pinned sha256. Manifest translation: Expand-InnoArchive extract, bin/shortcuts as above, no persist (config in %APPDATA%\Zed), notes warn to disable auto-update and cross-reference zed-server.
- 证据链接:
  - Release: https://github.com/zed-industries/zed/releases/tag/v1.33.0
  - Windows 安装说明: https://zed.dev/docs/windows （README Installation: https://github.com/zed-industries/zed#installation）
  - 安装脚本: https://github.com/zed-industries/zed/blob/main/script/bundle-windows.ps1 ; https://github.com/zed-industries/zed/blob/main/crates/zed/resources/windows/zed.iss
  - 资产直链: https://github.com/zed-industries/zed/releases/download/v1.33.0/Zed-x86_64.exe ; https://github.com/zed-industries/zed/releases/download/v1.33.0/Zed-aarch64.exe
