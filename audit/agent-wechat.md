# agent-wechat

Upstream: https://github.com/thisnick/agent-wechat

## 2026-12-30

### 证据链接

- 审计版本 release: https://github.com/thisnick/agent-wechat/releases/tag/v4.18.0
- Windows 安装说明: 上游无 Windows 专属安装说明；README Get started / CLI and HTTP API: https://github.com/thisnick/agent-wechat#cli-and-http-api （桌面端安装器与 CLI 二进制均在 GitHub Releases）
- 安装脚本: 无安装脚本（仓库根目录与 scripts/ 已查，无 install.ps1）
- 资产直链:
  - https://github.com/thisnick/agent-wechat/releases/download/v4.18.0/wx-v4.18.0-win32-x64.exe
  - https://github.com/thisnick/agent-wechat/releases/download/v4.18.0/wx-v4.18.0-win32-arm64.exe

- Version: 4.18.0
- Conclusion: fixed
- Assets:
  - `wx-v4.18.0-win32-x64.exe` (64bit, 119003648 bytes, sha256 `bce79a187d720d166bc4861c4581c83a9aba9798d2aff44a3945fa45913f53fd`, hash_source=downloaded, 实测与 manifest 一致)
  - `wx-v4.18.0-win32-arm64.exe` (arm64, 95742976 bytes, sha256 `370fb2009aa4492b93c144abf2294073e92114c63691f3efb4fc8bb6b507db28`, hash_source=downloaded, 实测与 manifest 一致)
- File listing (single-file exe, no archive):
  - `wx-v4.18.0-win32-x64.exe`: PE32+ executable (console) x86-64
  - `wx-v4.18.0-win32-arm64.exe`: PE32+ executable (console) Aarch64
  - 字符串含 `wx serve` / `wx auth login` / `wx daemon start` 等 CLI 用法，非安装器（无 NSIS/Inno 标记）
- Verified bin: `[["agent-wechat.exe", "wx"]]`（资产经 #/agent-wechat.exe 稳定改名，官方命令名为 wx）
- Verified extract_dir: `null`
- Official install: 桌面端从 GitHub Releases 下安装器（捆绑 UI + wx CLI + FFmpeg）；CLI 官方路线为 npm 全局安装 @agent-wechat/cli 后运行 wx，或直接用 release 的原生 wx 二进制。本 manifest 取原生 wx 二进制（CLI/HTTP API），不是桌面端。
- Install script notes: 无 install.ps1。二进制内提示语音/视频媒体需要 PATH 上有 FFmpeg（ffmpeg/ffprobe），故 manifest 加 suggest ffmpeg。无硬编码凭据。
- Changes: 生成器把 bin 写成 agent-wechat.exe（与官方命令 wx 不符）、description 暗示含桌面端。改为 bin 别名 wx 并移到顶层，description/notes 明说仅 CLI/HTTP API、桌面端另下安装器、FFmpeg 依赖与非官方客户端账号风险，suggest ffmpeg。架构标注（win32-x64→64bit、win32-arm64→arm64）与 PE 实际架构一致，hash 实测一致，未改。
