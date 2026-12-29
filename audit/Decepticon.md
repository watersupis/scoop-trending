# Decepticon

Upstream: https://github.com/BitterSecurity/Decepticon

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/BitterSecurity/Decepticon/releases/tag/v2.2.2
- Windows 安装说明: https://github.com/BitterSecurity/Decepticon#install
- 安装脚本: https://decepticon.red/install.ps1
- 资产直链:
  - https://github.com/BitterSecurity/Decepticon/releases/download/v2.2.2/decepticon-windows-amd64.exe
  - https://github.com/BitterSecurity/Decepticon/releases/download/v2.2.2/decepticon-windows-arm64.exe

- Version: 2.2.2
- Conclusion: fixed
- Assets:
  - `decepticon-windows-amd64.exe` (64bit, 13675008 bytes, sha256 `f44997fc32e52f4a678ffb45eaed21f9ed2362e03d47d2111c038671e3edb2ab`, hash_source=download)
  - `decepticon-windows-arm64.exe` (arm64, 12634624 bytes, sha256 `dfed45a747e91194b6c7505952ece5cac9fc67e1f8bb6df8f8cefff825126da0`, hash_source=download)
- File listing (top level / bin layer):
  - `decepticon-windows-<arch>.exe (PE32+ console, downloaded both arches)`
- Verified bin: `[["Decepticon.exe", "decepticon"]]`
- Verified extract_dir: `null`
- Official install: irm https://decepticon.red/install.ps1 | iex (Windows) / curl install.sh; requires Docker + Compose v2 running; then 'decepticon onboard' and 'decepticon'.
- Install script notes: install.ps1 read in full: preflight Docker/Compose, downloads docker-compose.yml/.env.example/config/litellm.yaml (checksum-verified) and the launcher exe into ~/.decepticon/{bin,config,workspace}, adds bin to user PATH, pulls Docker images. No hardcoded credentials, no admin/registry/service.
- Changes: Both arch exes downloaded: PE32+ x86-64/Aarch64, sha256 match. bin alias decepticon; notes: Docker required, onboard first, official installer also fetches stack config into ~/.decepticon and pulls images - Scoop provides the launcher via shim.
- Commit: {"commit": "4b06850ca9058a0058f7dfbaa391035e3c0173b6"}
