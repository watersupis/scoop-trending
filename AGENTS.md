# AGENTS.md — scoop-trending 审核规则

本仓库是 Scoop bucket：`bucket/` 放可安装 manifest，`deprecated/` 放已下架的。
manifest 由 `auto_scoop.py` 从 GitHub Trending 自动生成，**生成器会写错，审核不能只看格式**。
lint/CI 通过只证明 JSON 合法，不证明装出来能用。2026-12-29 教训：`ai-memory.json`
的 64bit 指向 hooks 脚本包（bin 是 ps1），真程序被标成 32bit，lint 全绿但装出来没有 exe；
全 bucket 扫描又发现 deno/restic/turso/worktrunk 等 11 个同类错误。

## 每日审核（auto PR）

1. 下载 PR 里每个新增/更新 manifest 的资产（≤2GB，与生成器 auto_scoop.py 上限一致），实际解包验证，验证后删除下载。生成器已在 audit/<app>.md 草稿里记录文件列表/hash/证据链接的，版本与 hash 未变可据草稿核对、不必重新下载；对不上或需深查再下。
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

## 解读上游仓库与安装脚本（每个新增 manifest 必做）

只看 release 资产不够，必须读上游仓库，搞清这个软件在 Windows 上**应该怎么装**：

1. **读 README 的 Install/Windows 章节**和 release notes：官方推荐的安装方式是什么
   （便携 zip / 安装器 exe / MSI / `irm ... | iex` 脚本 / 包管理器），
   有没有 Windows 专属说明、已知限制、依赖（运行时、VC++、.NET、Python、Node 等）。
2. **找安装脚本并读全文**：仓库根目录和 release 资产里的 `install.ps1`、`install.sh`、
   `installer/`、`scripts/install*`、NSIS/Inno/WiX 配置（`.nsi`/`.iss`/`.wxs`）。
   逐项确认脚本具体做了什么：
   - 下载/解压到哪（`%LOCALAPPDATA%`、`Program Files`、用户目录）；
   - 写不写注册表、PATH、环境变量、开始菜单/桌面快捷方式、服务/计划任务；
   - 建哪些配置/数据目录（决定 manifest 的 `persist` 和 `notes`）；
   - 有没有联网下载额外组件、校验 hash、提权（admin）要求；
   - 卸载逻辑是什么（决定 `uninstaller` 怎么写）。
3. **把脚本行为翻译成 manifest 字段**，不要照抄脚本：
   - 脚本做的事 Scoop 能原生表达的，用 `bin`/`shortcuts`/`persist`/`env_set`/
     `env_add_path`/`installer.args`/`post_install`/`pre_uninstall` 表达；
   - 脚本里写死用户目录/PATH 的，改成 Scoop 的 shim/persist 机制，不要在
     `post_install` 里重复改 PATH；
   - 脚本要求管理员权限或写系统目录、Scoop 便携模式表达不了的 →
     `notes` 明说，或 deprecated 并写明原因；
   - 依赖运行时 → `depends`/`suggest` 写清，不要让用户装完才发现跑不起来。
4. **安全审查脚本内容**：硬编码 API key/凭据、下载未知来源二进制、
   `iex` 远程代码、关杀软/加白名单、改 hosts/代理 → 直接 deprecated 并报告，
   不要运行该脚本验证（先例：dsh-TUI 的 install.ps1 嵌硬编码 key）。
5. **核对脚本与资产是否一致**：脚本下载的文件名/版本/架构与 release 资产对得上吗？
   脚本引用的资产已改名或下线 → 以实际资产为准，并在报告注明。
6. 报告里每个新增 manifest 写一句：官方安装方式、脚本做了什么、manifest 怎么表达的。

## 全 bucket 定期扫描（至少每周一次，及生成器改动后）

扫 `bucket/*.json`，命中任一即逐个下载验证、修复或 deprecated：

- bin 以 `.ps1`/`.sh` 结尾；
- `32bit` URL 含 `x64`/`x86_64`/`amd64`；
- 任一架构 URL 含 `source`/`hooks`/`plugin`/`darwin`/`.app.`；
- bin 路径深度异常（在 `vendor/`、`tests/`、`scripts/` 等源码目录下）。

## 审核缓存（二次分析对比）

下载分析过的资产不要只删了事：每个 manifest 在审核缓存里留一份记录
（`~/workspace/goals/scoop-trending/hidden_files/audit-cache/<app>.json`），至少含：
version、上游 repo、资产文件名/大小/sha256（注明实测还是 asset digest）、
解包文件列表（顶层及 bin 所在层，过长截断并注明总数）、验证过的 bin 路径、
extract_dir、官方安装方式、安装脚本行为要点、审核结论、审核日期。

- 审核前先查缓存：version 与资产 hash 未变 → 复用结论，不重新下载；
- version/hash 变了 → 重新下载验证，更新缓存，并与旧记录对比
  （资产改名、bin 位置变化、新增/删除架构都要在报告里指出）；
- 缓存是审核依据的一部分，结论与缓存对不上时以重新下载验证为准。

## 修复原则

- 有正确 Windows 资产 → 改对 architecture/bin/hash/autoupdate 后提交；
- 没有 → deprecated + notes 说明，不留假 manifest；
- 每个文件一个 commit，message 写清错在哪、改成什么；
- 修完重新扫描确认零命中，再报告。

## 边界

- 只维护本仓库；PAT 只有本仓库 Contents/PR/Actions 权限，
  改 workflow 需要 Workflows 权限（仓库所有者手动加），不要绕。
- 不把 token/凭据写进仓库、日志或报告。

## 审核缓存（二次分析对比）

下载分析过的文件要把文件/文件名列表存下来，避免重复下载、便于二次对比
（2026-12-29 用户要求）。缓存目录（审核方本地，不进仓库）：
`~/workspace/goals/scoop-trending/hidden_files/audit-cache/<app>.json`，每 app 一条：

- app、version、upstream_repo；
- assets：文件名、大小、sha256、hash 来源（实测下载 / GitHub asset digest）；
- file_listing：解包文件列表（顶层及 bin 所在层，太长截断并注明总数）；
- 验证过的 bin 路径、extract_dir；
- 官方安装方式一句话、安装脚本行为要点；
- 审核结论（ok/fixed/deprecated）、审核日期、修复 commit。

审核前先查缓存：version 与资产 hash 没变 → 复用缓存结论，不重新下载；
变了 → 重新下载验证并更新缓存。

## 审核报告 audit/<app>.md（正式记录，按时间追加）

每个软件一份报告进仓库：`audit/<app>.md`（2026-12-29 用户要求）。
本地 audit-cache JSON 是机器可读副本，内容与报告一致；以仓库报告为准。

文件结构：

- 标题：软件名 + 上游 repo 链接；
- 按时间倒序（最新在上）追加审核记录，每次一条，含：日期、version、
  资产文件名/大小/sha256、解包文件列表（顶层及 bin 层，过长截断注明总数）、
  验证的 bin/extract_dir、官方安装方式、安装脚本行为要点、
  结论（ok/fixed/deprecated）与改了什么。

复审在同一文件顶部追加新记录，不覆盖旧记录，形成时间线对比。
audit 报告与 manifest 修复可同一 commit 或分开提交，但每个 app 的报告必须有。

### 证据链接（每条审核记录必填，2026-12-29 用户要求）

审核结论必须有可点击复核的证据，不许只有文字描述。每条记录含
「证据链接」段，至少包括：

- **审计版本 release 地址**：该 version 对应的具体 release 页面 URL
  （如 `https://github.com/<owner>/<repo>/releases/tag/<tag>`），
  不是 repo 首页、不是 releases 列表页；tag 拼法以资产直链里实际的
  tag 为准，提交前验证可达（HEAD 200 或 API 核对）。
- **Windows 安装说明链接**：上游 README 的 Install/Windows 章节锚点
  （`#install`、`#windows` 等，以实际标题为准）或官方文档的 Windows
  安装页；上游确实没有的，明确写「上游无 Windows 安装说明」，
  不许拿 repo 首页凑数。
- **安装脚本链接**（若有）：脚本在上游仓库内的路径链接
  （`https://github.com/<owner>/<repo>/blob/HEAD/install.ps1` 等），
  与报告里「安装脚本行为要点」对应；没有安装脚本的注明无。
- **资产直链**：本次验证的每个架构资产的完整下载 URL
  （与 manifest 里 url 一致），便于按 hash 复核。

非 GitHub 上游（官网下载等）同理：给该版本的官方下载/发布页 URL
和官方 Windows 安装文档 URL，没有的注明。
