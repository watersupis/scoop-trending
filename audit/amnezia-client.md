# amnezia-client

Upstream: https://github.com/amnezia-vpn/amnezia-client

## 2026-12-29 — deprecated

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/amnezia-vpn/amnezia-client/releases/tag/5.1.1.10
- Windows 安装说明: https://docs.amnezia.org
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/amnezia-vpn/amnezia-client/releases/download/5.1.1.10/AmneziaVPN_5.1.1.10_windows_x64.exe


- Version: 5.1.1.10
- Assets:
- `AmneziaVPN_5.1.1.10_windows_x64.exe` (116049160 bytes) sha256 `58ecdebd470cf74b5db081d18f0ab310d618b17f6defb55ce07804493c129d19` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `installer exe (not extracted as portable; WiX/QIF installer per deploy/installer/)`
- Verified bin: none (was installer renamed to amnezia-client.exe)
- Verified extract_dir: none
- Official install: Official Windows installer exe from GitHub releases (admin, installs service).
- Install script notes: WiX service_install_patch registers AmneziaVPN-service (auto start, depends BFE/nsi); post_uninstall.cmd stops/deletes services and cleans %ProgramData%\AmneziaVPN and %AppData% logs.
- Conclusion: deprecated. Moved to deprecated/ with notes; installer-as-bin removed, service cannot be expressed portably.
