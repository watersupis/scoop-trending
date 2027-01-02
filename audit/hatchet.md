# hatchet

Upstream: https://github.com/hatchet-dev/hatchet

## 2027-01-02 — 审核通过（修正后合并）

### 证据链接

- 审计版本 release: https://github.com/hatchet-dev/hatchet/releases/tag/v0.123.4
- Windows 安装说明: 上游无 Windows 安装说明；README「Get started quickly」只写 CLI 装在 macOS、Linux 或 WSL 上（需 Docker）：https://github.com/hatchet-dev/hatchet#get-started-quickly
- 安装脚本: https://install.hatchet.run/install.sh （官方脚本，明确只支持 macOS/Linux，x86_64/arm64；下载同名 release 资产、校验 checksums.txt 后把单个 `hatchet` 二进制装进 PATH 目录，无注册表/PATH 改写之外的系统变更）
- 资产直链:
  - https://github.com/hatchet-dev/hatchet/releases/download/v0.123.4/hatchet_0.123.4_Windows_x86_64.zip

- Version: 0.123.4
- 官方安装方式: 云服务或自托管；本地快速上手装 Hatchet CLI（macOS/Linux/WSL，`curl -fsSL https://install.hatchet.run/install.sh | bash`，本地实例依赖 Docker）。Windows 无官方安装路径，但 release 官方提供 Windows_x86_64 zip（checksums.txt 含该资产），内含单个 `hatchet.exe`（PE machine 0x8664 = x86_64，CLI 本体，配置在 `~/.hatchet`）。
- 安装脚本行为: install.sh 按 OS/arch 拼资产名下载、校验 sha256、解包单二进制后 mv 到 `~/.local/bin` 或 `/usr/local/bin`；无硬编码凭据、无未知下载；其版本探测明确要避开 scoped tag（如 `vscode/v0.1.2`）与 prerelease。
- Manifest 表达: 便携 zip 直接解包，`bin: hatchet.exe`，无 installer/shortcuts/persist（配置在 `~/.hatchet`，在 Scoop app 目录外）；notes 写明官方仅 macOS/Linux/WSL、本地实例需 Docker。
- Assets (downloaded, sha256 measured, 与上游 checksums.txt 一致):
  - `hatchet_0.123.4_Windows_x86_64.zip` (64bit, 14148701 bytes, sha256 `f2114cabd04e976eba848cf2a5ce2111e5945a67b82149875e30616655ff4248`, hash_source: download)
- File listing (64bit, total_files=1):
  - `hatchet.exe` (40573952 bytes)
- bin (64bit): `hatchet.exe`；无 extract_dir（exe 在 zip 根目录）
- 修正: 生成器把 x86_64 资产写成顶层 url（32bit 也会尝试安装）→ 改 `architecture.64bit` + autoupdate 同步；hash 去 `sha256:` 前缀与 bucket 惯例一致；checkver 改为 releases 列表 + 正则只匹配稳定版 `vX.Y.Z` tag，避开 scoped/prerelease tag（同 install.sh 的防护）；补 notes。
- Conclusion: **fixed** — 下载实测 hash/文件列表/PE 架构均与 manifest 一致，修正后合并。

## 2027-01-01 — 生成器草稿，待审核补安装说明解读

### 证据链接

- 审计版本 release: https://github.com/hatchet-dev/hatchet/releases/tag/v0.123.4
- Windows 安装说明: 待审核补（生成器未解读上游 README/安装脚本）
- 资产直链:
  - https://github.com/hatchet-dev/hatchet/releases/download/v0.123.4/hatchet_0.123.4_Windows_x86_64.zip

- Version: 0.123.4
- Conclusion: **generator draft** — 下载验证通过，待人工审核（安装脚本/官方安装方式/persist 等未解读）
- Assets (downloaded, sha256 measured):
  - `hatchet_0.123.4_Windows_x86_64.zip` (64bit, 14148701 bytes, sha256 `f2114cabd04e976eba848cf2a5ce2111e5945a67b82149875e30616655ff4248`, hash_source: download)
- File listing (64bit, total_files=1):
  - `hatchet.exe`
- bin (64bit): `hatchet.exe`

