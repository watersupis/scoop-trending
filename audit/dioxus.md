# dioxus

Upstream: [DioxusLabs/dioxus](https://github.com/DioxusLabs/dioxus)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/DioxusLabs/dioxus/releases/tag/v0.7.12
- Windows 安装说明: https://dioxuslabs.com/learn/0.7/getting_started/#windows
- 安装脚本: https://dioxuslabs.com/install.sh
- 资产直链:
  - https://github.com/DioxusLabs/dioxus/releases/download/v0.7.12/dx-aarch64-pc-windows-msvc.zip
  - https://github.com/DioxusLabs/dioxus/releases/download/v0.7.12/dx-x86_64-pc-windows-msvc.zip


- Version: 0.7.12
- Assets:
  - `dx-aarch64-pc-windows-msvc.zip` (arm64, 28169862 bytes, sha256 `39ccc00f383be099434aec2b349895afad9e1772e2563b3d01b9c67d9d01a7d0`, hash_source: asset_digest)
  - `dx-x86_64-pc-windows-msvc.zip` (64bit, 29909300 bytes, sha256 `62a57606ada63ede602ff42261f0912e55c02a6c48139e77f9bdac1921b33716`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=1):
  - `dx.exe`
- bin: `{"arm64": "dx.exe", "64bit": "dx.exe"}`
- extract_dir: `{"arm64": null, "64bit": null}`
- Official install: Dioxus is a Rust framework (cargo dependency); the dx CLI installs via install.sh/cargo-binstall/cargo install dioxus-cli, release zip used here.
- Install script notes: No Windows installer; dx.exe is the CLI. Building apps needs a Rust toolchain (rustup) and platform targets.
- Conclusion: **fixed** - Added suggest Rust (rustup) and notes.
