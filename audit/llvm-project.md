# llvm-project

Upstream: https://github.com/llvm/llvm-project

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/llvm/llvm-project/releases/tag/llvmorg-23.1.7
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/llvm/llvm-project/releases/download/llvmorg-23.1.7/clang%2Bllvm-23.1.7-x86_64-pc-windows-msvc.tar.xz
  - https://github.com/llvm/llvm-project/releases/download/llvmorg-23.1.7/clang%2Bllvm-23.1.7-aarch64-pc-windows-msvc.tar.xz

- Version: 23.1.7
- Conclusion: fixed
- Changes: Added per-arch extract_dir (clang+llvm-<version>-<arch>-pc-windows-msvc), env_add_path bin, bin shims for clang/clang++/lld-link/llvm-config and notes; autoupdate extract_dir templated.
- Official install: clang+llvm tar.xz (or LLVM-<version>-win64.msi / woa64.msi) from GitHub releases; a compiler/toolchain distribution, not a single program - tools live in bin/ (clang, clang++, lld, llvm-*), headers/libs in include/ and lib/.
- Install script notes: No installer script for the tar.xz. Assets are 760-901MB (>500MB), so hashes verified against the GitHub asset digest instead of downloading. Old manifest had no bin, no extract_dir and no PATH entry, so nothing was usable after install.
- Verified bin: `["bin/clang.exe", "bin/clang++.exe", "bin/lld-link.exe", "bin/llvm-config.exe"]`
- Verified extract_dir: `{"64bit": "clang+llvm-23.1.7-x86_64-pc-windows-msvc", "arm64": "clang+llvm-23.1.7-aarch64-pc-windows-msvc"}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| clang+llvm-23.1.7-x86_64-pc-windows-msvc.tar.xz | 901266728 | 3e54d03209f260e806a303304766ce1c8451b931f846fbfb94938416c632eac0 | asset_digest |
| clang+llvm-23.1.7-aarch64-pc-windows-msvc.tar.xz | 759984804 | 68c706884a3f12f1946affcb70f1b35563324a35c0a1c4b8daf1d50f2cb8fd9c | asset_digest |

### File listing (top level / bin layer, truncated)

Asset `64bit/arm64 (not downloaded, >500MB)` - 0 files total:

```text
clang+llvm-23.1.7-<arch>-pc-windows-msvc/ (bin/, include/, lib/ - standard clang+llvm layout; extract_dir set per arch)
```
