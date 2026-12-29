# crossdesk-portable

Upstream: [kunkundi/crossdesk](https://github.com/kunkundi/crossdesk)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/kunkundi/crossdesk/releases/tag/v1.7.14-1-20261228
- Windows 安装说明: https://github.com/kunkundi/crossdesk#download-and-platform-support
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/kunkundi/crossdesk/releases/download/v1.7.14-1-20261228/crossdesk-win-x64-portable-v1.7.14-1-20261228.zip
  - https://github.com/kunkundi/crossdesk/releases/download/v1.7.14-1-20261228/crossdesk-win-x86-portable-v1.7.14-1-20261228.zip


- Version: 1.7.14-1-20261228
- Assets:
  - `crossdesk-win-x64-portable-v1.7.14-1-20261228.zip` (64bit, 32840784 bytes, sha256 `ebabf4bc61725a518bd7a47155e6c267def57ce3258258f8f0f334754d399fc6`, hash_source: asset_digest)
  - `crossdesk-win-x86-portable-v1.7.14-1-20261228.zip` (32bit, 27626503 bytes, sha256 `2c90510ed31a99571d2d7731631f39cd3e2fa5a90563654ad193e950fa512230`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=16):
  - `vdd/LICENSE.txt`
  - `vdd/ARM64/MttVDD.cat`
  - `vdd/ARM64/MttVDD.dll`
  - `vdd/ARM64/MttVDD.inf`
  - `vdd/x64/MttVDD.cat`
  - `vdd/x64/MttVDD.dll`
  - `vdd/x64/MttVDD.inf`
  - `CrossDesk.exe`
  - `crossdesk_service.exe`
  - `crossdesk_session_helper.exe`
  - `crossdesk_privacy_cursor_helper.exe`
  - `crossdesk_privacy_window.dll`
  - `slint_cpp.dll`
  - `wgc_plugin.dll`
  - `crossdesk_unlock.dll`
  - `VBCABLE_Driver_Pack46.zip`
- bin: `{"64bit": "CrossDesk.exe", "32bit": "CrossDesk.exe"}`
- extract_dir: `{"64bit": null, "32bit": null}`
- Official install: Official Windows: installer exe or portable zip (x64 and x86) from GitHub Releases / crossdesk.cn.
- Install script notes: Portable zip: CrossDesk.exe + service/session helpers, virtual-display driver (vdd/*.inf) and VB-CABLE driver pack; host features may prompt for admin/driver install. No installer script.
- Conclusion: **fixed** - Added missing 32bit (win-x86 portable) architecture and CrossDesk shortcut; added notes.
