# codex

## 2026-12-29 (package switch)

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/openai/codex/releases/tag/rust-v0.180.0
- Windows 安装说明: https://github.com/openai/codex#installing-and-running-codex-cli
- 安装脚本: https://chatgpt.com/codex/install.ps1
- 资产直链:
  - https://github.com/openai/codex/releases/download/rust-v0.180.0/codex-package-aarch64-pc-windows-msvc.tar.gz
  - https://github.com/openai/codex/releases/download/rust-v0.180.0/codex-package-x86_64-pc-windows-msvc.tar.gz


- Version: 0.180.0
- Conclusion: **fixed** - switched from single exe to official codex-package tar.gz (user decision) so all helpers ship; bin now `bin\codex.exe`.
- Assets (downloaded, sha256 measured):
  - `codex-package-x86_64-pc-windows-msvc.tar.gz` (64bit, 209374184 bytes, sha256 `d2a45511115ca306fe7827d55e202af3ac25a200962a6ac4cdbb35a621dcfa8b`, hash_source: download)
  - `codex-package-aarch64-pc-windows-msvc.tar.gz` (arm64, 193367123 bytes, sha256 `9cffd269f31e71f7910ce3f1517a272a931cd9a57fedc087a6e31dbae67130bd`, hash_source: download)
- File listing (52 entries, no wrapper dir; top/bin layer):
  - `bin/codex.exe`, `bin/codex-code-mode-host.exe`, `bin/codex-exec-server.exe`
  - `codex-package.json` (layoutVersion 1, entrypoint bin/codex.exe)
  - `codex-path/rg.exe`
  - `codex-resources/codex-command-runner.exe`, `codex-resources/codex-windows-sandbox-setup.exe`
  - `codex-resources/voice/` (codex-voice-host.exe + GStreamer DLLs, licenses, manifests)
- bin: `bin\codex.exe` (both arch); extract_dir: none (package root is install root)
- Official install: irm https://chatgpt.com/codex/install.ps1 | iex installs this same package layout under %LOCALAPPDATA%\Programs\OpenAI\Codex and edits user PATH; Scoop shim replaces PATH edit. Config/auth under ~/.codex (CODEX_HOME).
- autoupdate templates updated to codex-package-<arch>-pc-windows-msvc.tar.gz; checkver unchanged (rust-v<version>).

Upstream: [openai/codex](https://github.com/openai/codex)

## 2026-12-29

- Version: 0.180.0
- Assets:
  - `codex-aarch64-pc-windows-msvc.exe` (arm64, 348007728 bytes, sha256 `f2e2da1d579b6e5793345761d3344b82fabd907974ce3bc8e5764f2c80ea6e8b`, hash_source: asset_digest)
  - `codex-x86_64-pc-windows-msvc.exe` (64bit, 412357936 bytes, sha256 `1ced3037c27ab68bd7e53e7ef5801293fea743ec7474b6318d2788c8d0bbf9a2`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=2):
  - `codex-aarch64-pc-windows-msvc.exe (bare PE)`
  - `codex-x86_64-pc-windows-msvc.exe (bare PE, MZ header verified)`
- bin: `{"arm64": "codex.exe", "64bit": "codex.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Official Windows: irm https://chatgpt.com/codex/install.ps1 | iex, npm i -g @openai/codex, or the release binary (README: 'you likely want' codex-<arch>-pc-windows-msvc).
- Install script notes: install.ps1 installs a package layout under %LOCALAPPDATA%\Programs\OpenAI\Codex (bin\codex.exe + code-mode-host, codex-resources\command-runner/sandbox-setup/rg), edits user PATH; config/auth under ~/.codex (CODEX_HOME). Single-exe Scoop install lacks helper binaries.
- Conclusion: **fixed** - 64bit pointed at codex-code-mode-host-x86_64-pc-windows-msvc.exe (a helper, not Codex); fixed to codex-x86_64-pc-windows-msvc.exe with matching hash; added notes.
