# harbor

Upstream: [goharbor/harbor](https://github.com/goharbor/harbor)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/goharbor/harbor/releases/tag/v2.15.5
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: https://github.com/goharbor/harbor/blob/HEAD/make/install.sh
- 资产直链:
  - https://github.com/goharbor/harbor/releases/download/v2.15.5/harbor-offline-installer-v2.15.5.tgz


- Version: 2.15.5
- Assets:
  - `harbor-offline-installer-v2.15.5.tgz` (-, 783838458 bytes, sha256 `18f9d4c47ad603743591e814b6c32136532ba7670132a94f4d9661f0fe46882c`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=5):
  - `harbor/install.sh`
  - `harbor/prepare`
  - `harbor/common.sh`
  - `harbor/harbor.yml.tmpl`
  - `harbor/LICENSE (from online-installer tgz; offline tgz >500MB not downloaded)`
- bin: `null`
- extract_dir: `null`
- Official install: Official: Linux host with Docker 20.10.10+ and docker-compose; harbor-offline/online-installer.tgz, or Helm chart on Kubernetes.
- Install script notes: Online installer tgz contains harbor/install.sh, prepare, common.sh, harbor.yml.tmpl - a Linux Docker Compose stack. No Windows binary; offline tgz is 784MB of container images.
- Conclusion: **deprecated** - Moved to deprecated/: Linux/Docker server stack, no Windows program.
