# AGENTS.md — scoop-trending 审核规则

本仓库是 Scoop bucket：`bucket/` 放可安装 manifest，`deprecated/` 放已下架的。
manifest 由 `auto_scoop.py` 从 GitHub Trending 自动生成，**生成器会写错，审核不能只看格式**。
lint/CI 通过只证明 JSON 合法，不证明装出来能用。2026-12-29 教训：`ai-memory.json`
的 64bit 指向 hooks 脚本包（bin 是 ps1），真程序被标成 32bit，lint 全绿但装出来没有 exe；
全 bucket 扫描又发现 deno/restic/turso/worktrunk 等 11 个同类错误。

## 每日审核（auto PR）

1. 下载 PR 里每个新增/更新 manifest 的资产（≤500MB），实际解包验证，验证后删除下载。
2. **bin 必须是主程序本身**：解包后 bin 路径真实存在，且是该项目的 Windows 可执行文件
   （通常 .exe）。bin 是 `.ps1`/`.sh`/`.bat` 脚本、或指向仓库源码里的文件
   （`scripts/`、`doc/`、`tests/`、`templates/`、`vendor/` 下的脚本）→ 不合格。
3. **架构标注与资产一致**：
   - `32bit` 的 URL 含 `x86_64`/`amd64`/`x64`/`win64` → 标错，改 64bit 或删除该架构；
   - `64bit` 的 URL 是源码包（`source.tar.gz`、`*-src.*`、纯版本号 tarball）、
     hooks/plugin/addon 包、macOS 包（`.app.tar.gz`、darwin）→ 不合格。
4. URL 必须是上游 release 的 Windows 资产。没有 Windows 二进制（只有源码/脚本/
   其他平台包）→ 移到 `deprecated/` 并在 `notes` 写明原因，不要硬凑 bin。
5. `extract_dir` 与解包后真实目录一致；exe 在子目录时 bin 写相对路径，
   或用 `bin: [["路径/程序.exe", "别名"]]`。
6. `hash` 与下载文件实际 sha256 一致；`checkver`/`autoupdate` 的 URL 模板
   换上新版本号后能拼出真实资产名（架构、文件名后缀都对）。
7. 上游 `install.ps1`/`installer` 里若嵌硬编码 API key/凭据 → 直接 deprecated，
   不要运行该包（先例：dsh-TUI）。
8. 合并前等 CI（powershell + pwsh）双绿，且 lint/格式/过期字段检查通过；
   合并后删除 PR 分支。

## 全 bucket 定期扫描（至少每周一次，及生成器改动后）

扫 `bucket/*.json`，命中任一即逐个下载验证、修复或 deprecated：

- bin 以 `.ps1`/`.sh` 结尾；
- `32bit` URL 含 `x64`/`x86_64`/`amd64`；
- 任一架构 URL 含 `source`/`hooks`/`plugin`/`darwin`/`.app.`；
- bin 路径深度异常（在 `vendor/`、`tests/`、`scripts/` 等源码目录下）。

## 修复原则

- 有正确 Windows 资产 → 改对 architecture/bin/hash/autoupdate 后提交；
- 没有 → deprecated + notes 说明，不留假 manifest；
- 每个文件一个 commit，message 写清错在哪、改成什么；
- 修完重新扫描确认零命中，再报告。

## 边界

- 只维护本仓库；PAT 只有本仓库 Contents/PR/Actions 权限，
  改 workflow 需要 Workflows 权限（仓库所有者手动加），不要绕。
- 不把 token/凭据写进仓库、日志或报告。
