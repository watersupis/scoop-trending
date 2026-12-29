# Scoop Trending Bucket

[中文说明](README.zh-CN.md)

A [Scoop](https://scoop.sh) bucket that tracks popular Windows-friendly projects from [GitHub Trending](https://github.com/trending) and turns their latest releases into installable Scoop manifests — with download verification and a public audit trail for every package.

**Current contents (2026-12-29): 149 installable manifests in `bucket/`, 221 retired manifests in `deprecated/`, and 169 audit reports in `audit/`.**

## Usage

Add the bucket:

```powershell
scoop bucket add trending https://github.com/watersupis/scoop-trending
```

Install an app:

```powershell
scoop install trending/<app-name>
```

Search available apps:

```powershell
scoop search trending/
```

Update installed apps:

```powershell
scoop update *
```

## How packages get in

1. **Discovery** — `auto_scoop.py` scans GitHub Trending (daily, weekly, and monthly) every day. There is no per-run cap (`MAX_APPS=0`); anything already in `bucket/` or `deprecated/` is skipped.
2. **Download verification** — the generator downloads each candidate's Windows release asset (up to 2 GB), unpacks it, and confirms a credible main executable exists. Architecture labels must match explicit markers in the asset name; assets with no architecture marker, no Windows binary, or an unlistable archive are not generated at all.
3. **Audit draft** — every generated manifest comes with an `audit/<app>.md` draft recording the asset name/size/SHA-256, the unpacked file listing, the chosen `bin`, and evidence links (the exact release page and asset URLs), so reviewers don't need to re-download to check it.
4. **Human/AI review** — before merging, each new manifest is reviewed against [`AGENTS.md`](AGENTS.md): the upstream README's Windows install section and any install scripts (`install.ps1`, NSIS/Inno/WiX configs) are read in full, and their behavior (install location, registry/PATH changes, config directories, admin requirements, dependencies) is translated into manifest fields (`bin`, `shortcuts`, `persist`, `env_set`, `depends`/`suggest`, …). Scripts containing hardcoded credentials or unknown downloads get the package deprecated instead.
5. **Audit report** — the final `audit/<app>.md` keeps a chronological record per app: version, asset hashes, file listing, verified `bin`/`extract_dir`, official install method, install-script behavior, conclusion, and clickable evidence links (release page, Windows install docs, install script, asset URLs). If upstream has no Windows install documentation, the report says so explicitly.

Packages with no usable Windows binary (source-only, macOS/Linux-only, installer-only apps that need services/drivers/admin) are moved to `deprecated/` with a `notes` field explaining why and pointing to the official install method, instead of shipping a manifest that installs a setup wizard as if it were the app.

## Automation

Four GitHub Actions workflows keep the bucket running:

| Workflow | Trigger | What it does |
| --- | --- | --- |
| **CI** (`ci.yml`) | push / PR / manual | Scoop schema lint on Windows PowerShell + PowerShell Core, plus a manifest red-line scan (`bin/scan-manifests.py`) that fails on script `bin`s, mislabeled architectures, and source/hooks/macOS asset URLs. Read-only; audit/docs-only pushes skip it. |
| **Daily Update** (`daily-update.yml`) | daily 00:00 UTC | Merges yesterday's auto-update PR only when all its CI checks are green (dispatching CI first if the bot PR has none), then scans Trending, generates and self-scans new manifests (red-line hits are dropped before the PR), and opens today's PR for review. |
| **Excavator** (`excavator.yml`) | every 4 hours | Bumps existing manifests to the latest upstream version/hash via `checkver`/`autoupdate`, then re-runs the red-line scan; a bad update is rolled back automatically and an issue is opened. |
| **Scoop Bot** (`scoop-bot.yml`) | issue/PR events | Handles `/verify` comments, `verify`-labeled issues (hash checks), and PR manifest validation. |

All workflows pin actions to commit SHAs, set timeouts, use concurrency groups, and request only the permissions they need.

## Configuration

The main settings live in [`.github/workflows/daily-update.yml`](.github/workflows/daily-update.yml).

| Variable | Default | Description |
| --- | --- | --- |
| `MAX_APPS` | `0` | Maximum number of new manifests per run (0 = no cap). |
| `UPDATE_BRANCH_PREFIX` | `scoop-update-` | Prefix for daily update branches. |
| `GITHUB_TOKEN` | Provided by GitHub Actions | Used for GitHub API requests and PR operations. |

Filtering rules, asset selection, version normalization, download verification, and audit-draft generation live in [`auto_scoop.py`](auto_scoop.py). Review rules live in [`AGENTS.md`](AGENTS.md).

## Project layout

```text
scoop-trending/
├── .github/workflows/    # CI, daily update, excavator, scoop bot
├── audit/                # per-app audit reports with evidence links
├── bin/                  # red-line scanner and Scoop bucket test entrypoint
├── bucket/               # installable Scoop manifests
├── deprecated/           # retired manifests, with reasons in notes
├── AGENTS.md             # audit rules every new manifest is reviewed against
├── auto_scoop.py         # Trending scanner, verifier, manifest generator
├── Scoop-Bucket.Tests.ps1
└── README.md
```

## Manifest notes

- Existing manifests are never overwritten by the generator; version bumps go through Excavator.
- Generated JSON ends with a newline for Scoop style checks.
- GitHub release tags such as `iii/v0.17.0` are normalized to Scoop-safe versions such as `0.17.0`.
- Architecture is expressed with Scoop's `architecture` field (`64bit` / `32bit` / `arm64`), so one manifest serves x64 and Windows-on-ARM machines. Variants Scoop cannot detect (e.g. GPU vendor) are split into separate manifests such as `ComfyUI-Nvidia` / `ComfyUI-AMD`.

## Contributing / feedback

Issues and pull requests are welcome:

- **Request a package** or **report a broken manifest** via an issue — include the upstream repo link and, for breakage, the `scoop install` output.
- Comment `/verify` on an issue to trigger an automated hash/manifest check.
- Pull requests should keep manifests valid against Scoop's schema, pass CI (lint + red-line scan), and include or update the app's `audit/<app>.md` report with evidence links, per [`AGENTS.md`](AGENTS.md).

## 中文简介

本仓库是一个 Scoop bucket：每天扫描 GitHub Trending，把热门项目的 Windows release 做成可安装的 Scoop manifest。生成器会实际下载资产（上限 2GB）解包验证主程序和架构标注，并同步写 `audit/<app>.md` 审计草稿（文件列表、hash、证据链接）；合并前按 [`AGENTS.md`](AGENTS.md) 审核——读上游 Windows 安装说明和安装脚本全文，把脚本行为翻译成 manifest 字段。没有可用 Windows 二进制的包移到 `deprecated/` 并在 notes 说明原因和官方安装方式。四个 workflow：CI（lint + 红线扫描）、Daily Update（每日生成 + CI 全绿才合并昨天的 PR）、Excavator（每 4 小时更新版本，坏更新自动回滚开 issue）、Scoop Bot（/verify 等 issue/PR 处理）。使用方法见上方 Usage。

## License

The scripts and configuration in this repository are released into the public domain under the [Unlicense](LICENSE). Application names, trademarks, and copyrights belong to their respective owners.
