# sub2api

上游仓库：https://github.com/Wei-Shaw/sub2api

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.33
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: https://github.com/Wei-Shaw/sub2api/blob/HEAD/deploy/install.sh
- 资产直链:
  - https://github.com/Wei-Shaw/sub2api/releases/download/v0.2.33/sub2api_0.2.33_windows_amd64.zip

- version: 0.2.33
- 资产：
  - `sub2api_0.2.33_windows_amd64.zip` size=42376449 sha256=`eba80786113c7851030a73474a1644de092737b015cb4531e3622c63b82478af` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `sub2api_0.2.33_windows_amd64.zip` total_files=38
    - `LICENSE`
    - `README.md`
    - `README_CN.md`
    - `README_JA.md`
    - `deploy/.env.example`
    - `deploy/.gitignore`
    - `deploy/APPLE_CONTAINER.md`
    - `deploy/Caddyfile`
    - `deploy/DATAMANAGEMENTD_CN.md`
    - `deploy/DOCKER.md`
    - `deploy/Dockerfile`
    - `deploy/EDGE_SECURITY.md`
    - `deploy/Makefile`
    - `deploy/README.md`
    - `deploy/apple-container.sh`
    - `deploy/build_image.sh`
    - `deploy/codex-instructions.md.tmpl`
    - `deploy/config.example.yaml`
    - `deploy/docker-compose.dev.yml`
    - `deploy/docker-compose.local.yml`
- 验证 bin: `["sub2api.exe"]`
- extract_dir: `[]`
- 官方安装方式：Linux script install (systemd service in /opt/sub2api) or Docker Compose with PostgreSQL+Redis; Windows zip is the bare server binary.
- 安装脚本行为：install.sh (Linux, root) downloads binary, creates systemd service/user, config in /etc/sub2api. Windows zip: sub2api.exe + deploy/ examples (38 files). Requires PostgreSQL 15+ and Redis 7+.
- 结论：fixed。suggest postgresql+redis; notes on prerequisites and setup wizard. bin sub2api.exe verified via zip central directory, hash via asset digest.
