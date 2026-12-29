# codex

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
