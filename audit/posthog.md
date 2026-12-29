# posthog

上游仓库：https://github.com/PostHog/posthog

## 2026-12-29 审核

- version: 0.20.2
- 资产：
  - `posthog-cli-x86_64-pc-windows-msvc.zip` size=11890480 sha256=`8d3b6be6ac57a9e5d50367392bc1caeec078af0aa9df3d4a7ed77d1d1af04109` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `posthog-cli-x86_64-pc-windows-msvc.zip` total_files=7
    - `CHANGELOG.md`
    - `lib/`
    - `lib/.gitignore`
    - `lib/posthog-api-cli.mjs`
    - `LICENSE`
    - `posthog-cli.exe`
    - `README.md`
- 验证 bin: `["posthog-cli.exe"]`
- extract_dir: `[]`
- 官方安装方式：posthog-cli release binaries / installer script / npm; the PostHog platform itself is self-hosted via Docker on Ubuntu or PostHog Cloud.
- 安装脚本行为：cargo-dist installer.ps1 in release; zip contains posthog-cli.exe + lib/posthog-api-cli.mjs. No Windows arm64 build.
- 结论：fixed。Description corrected from the PostHog platform to posthog-cli (what the asset actually is); notes on auth/config. Downloaded zip, posthog-cli.exe present, hash matches.
