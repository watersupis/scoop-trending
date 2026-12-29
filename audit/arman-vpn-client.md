# arman-vpn-client

Upstream: https://github.com/armanlife/arman-vpn-client

## 2026-12-29 — fixed

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/armanlife/arman-vpn-client/releases/tag/v1.0.24
- Windows 安装说明: https://github.com/armanlife/arman-vpn-client#download
- 安装脚本: https://github.com/armanlife/arman-vpn-client/blob/HEAD/install.sh
- 资产直链:
  - https://github.com/armanlife/arman-vpn-client/releases/download/v1.0.24/Arman-VPN-Windows-x64.zip


- Version: 1.0.24
- Assets:
- `Arman-VPN-Windows-x64.zip` (33862264 bytes) sha256 `480de46c7aa07eb5075235f23be8ffe5f199ee5d2c1726a6f8db50eb1e1fb890` (hash_source: download)
- File listing (top level / bin level, truncated where noted):
- `Arman VPN/arman-vpn.exe`
- `Arman VPN/firefox-vpn.exe`
- `Arman VPN/core/arman-vpn-core.exe`
- `Arman VPN/core/arman-vpn-tun.exe`
- `Arman VPN/data/flutter_assets/`
- Verified bin: arman-vpn.exe
- Verified extract_dir: Arman VPN
- Official install: Windows Setup exe or portable zip from releases; Scoop uses portable zip.
- Install script notes: No install script in zip; Flutter app with bundled core/TUN exes and VC++ runtime DLLs.
- Conclusion: fixed. Verified zip/hash/extract_dir/bin/shortcuts by download; added Mozilla-account/admin notes.
