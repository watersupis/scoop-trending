# MasterDnsVPN

Upstream: https://github.com/masterking32/MasterDnsVPN

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/masterking32/MasterDnsVPN/releases/tag/v2026.05.10.180256-27c7e11
- Windows 安装说明: https://github.com/masterking32/MasterDnsVPN#section-23--preparing-and-running-the-client-on-windows
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/masterking32/MasterDnsVPN/releases/download/v2026.05.10.180256-27c7e11/MasterDnsVPN_Client_Windows_AMD64.zip
  - https://github.com/masterking32/MasterDnsVPN/releases/download/v2026.05.10.180256-27c7e11/MasterDnsVPN_Client_Windows_X86.zip
  - https://github.com/masterking32/MasterDnsVPN/releases/download/v2026.05.10.180256-27c7e11/MasterDnsVPN_Client_Windows_ARM64.zip

- Version: 2026.05.10.180256-27c7e11
- Conclusion: fixed
- Assets:
  - `MasterDnsVPN_Client_Windows_AMD64.zip` (64bit, 4227696 bytes, sha256 `320f7b6e6458de6b9177005318df1bbf37047fbcf518fe7e9ae9b5ba2fea5572`, hash_source=download)
  - `MasterDnsVPN_Client_Windows_X86.zip` (32bit, 4178042 bytes, sha256 `a69ff7dbd557af9d5830397573c960d7d75baadbd9dcc0c231368fbd937353c7`, hash_source=asset_digest)
  - `MasterDnsVPN_Client_Windows_ARM64.zip` (arm64, 3914404 bytes, sha256 `8f023956ba174f9c22e89605ce3d97718cbe691a7f73a0f1decf8e6dc1c8a8ce`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `MasterDnsVPN_Client_Windows_AMD64_v2026.05.10.180256-27c7e11.exe`
  - `client_config.toml`
  - `client_resolvers.txt`
  - `README.html`
  - `README_FA.html`
- Verified bin: `"MasterDnsVPN_Client_Windows_AMD64_v2026.05.10.180256-27c7e11.exe"`
- Verified extract_dir: `null`
- Official install: Download client zip for your platform from Releases, edit client_config.toml (domain, encryption key, resolvers), run the client exe; browser/app uses SOCKS5 127.0.0.1:18000. Server + delegated DNS domain required.
- Install script notes: server_linux_install.sh is for the Linux server only. Client zip (5 files): versioned exe, client_config.toml, client_resolvers.txt, README.html/README_FA.html. No registry/PATH/service.
- Changes: Added arm64 architecture. autoupdate now templates the versioned bin name per arch (previously bin would break on update). persist client_config.toml/client_resolvers.txt, notes (edit config first, SOCKS5 18000, server/domain prerequisite).
- Commit: {"commit": "29f01d2455c06914962dbcbb9de9007cc3c8bff1"}
