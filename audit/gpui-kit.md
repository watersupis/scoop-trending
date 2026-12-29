# gpui-kit

Upstream: [longbridge/gpui-kit](https://github.com/longbridge/gpui-kit)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/longbridge/gpui-kit/releases/tag/v1.2.0
- Windows 安装说明: https://github.com/longbridge/gpui-kit/blob/HEAD/website/docs/installation.md
- 安装脚本: https://github.com/longbridge/gpui-kit/blob/HEAD/script/install-window.ps1
- 资产直链:
  - https://github.com/longbridge/gpui-kit/releases/download/v1.2.0/gpui-shell-x86_64-pc-windows-msvc.zip


- Version: 1.2.0
- Assets:
  - `gpui-shell-x86_64-pc-windows-msvc.zip` (-, 26508716 bytes, sha256 `e56bb5379ad7ee9bfa73d50b7168c31775a518edd75b33cdbb209f55cde96d88`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=4):
  - `gpui-shell-x86_64-pc-windows-msvc/`
  - `gpui-shell-x86_64-pc-windows-msvc/gpui-shell.exe`
  - `gpui-shell-x86_64-pc-windows-msvc/LICENSE-APACHE`
  - `gpui-shell-x86_64-pc-windows-msvc/README.md`
- bin: `"gpui-shell.exe"`
- extract_dir: `"gpui-shell-x86_64-pc-windows-msvc"`
- Official install: GPUI Kit is a Rust component library (cargo dependency, gpui-kit.com); gpui-shell is its JS-extensible host application, shipped as release zip.
- Install script notes: No Windows installer (install.sh for Unix); zip contains gpui-shell.exe + LICENSE/README. Building apps needs Rust.
- Conclusion: **fixed** - Added shortcut and notes (shell host vs library).
