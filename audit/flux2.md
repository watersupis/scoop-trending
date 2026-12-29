# flux2

Upstream: [fluxcd/flux2](https://github.com/fluxcd/flux2)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/fluxcd/flux2/releases/tag/v2.10.2
- Windows 安装说明: https://fluxcd.io/flux/installation/
- 安装脚本: https://github.com/fluxcd/flux2/blob/HEAD/install/flux.sh
- 资产直链:
  - https://github.com/fluxcd/flux2/releases/download/v2.10.2/flux_2.10.2_windows_amd64.zip
  - https://github.com/fluxcd/flux2/releases/download/v2.10.2/flux_2.10.2_windows_386.zip
  - https://github.com/fluxcd/flux2/releases/download/v2.10.2/flux_2.10.2_windows_arm64.zip


- Version: 2.10.2
- Assets:
  - `flux_2.10.2_windows_amd64.zip` (64bit, 26880143 bytes, sha256 `8e2fdf1fa83045fc0fda14ea0cbb22f335c56ef42713c147b45ee8e76817775f`, hash_source: asset_digest)
  - `flux_2.10.2_windows_386.zip` (32bit, 25681623 bytes, sha256 `778b70a1617b3fd21de9b3e9d46076d638483e68c1be5b8ebb45d0463f003e90`, hash_source: asset_digest)
  - `flux_2.10.2_windows_arm64.zip` (arm64, 23560238 bytes, sha256 `0b4332443a3c8b8d27742b4a89ff07214c0f4566beafd6ffb4f0638ceafb84a3`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=1):
  - `flux.exe`
- bin: `{"64bit": "flux.exe", "32bit": "flux.exe", "arm64": "flux.exe"}`
- extract_dir: `{"64bit": null, "32bit": null, "arm64": null}`
- Official install: Official: flux CLI via Homebrew/Chocolatey/Scoop or release zip; install script is for Linux/macOS.
- Install script notes: Release zip contains single flux.exe per arch. Needs a Kubernetes cluster/kubectl context to be useful.
- Conclusion: **fixed** - Added missing 64bit (windows_amd64) - only 32bit/arm64 were present; added suggest kubectl + notes.
