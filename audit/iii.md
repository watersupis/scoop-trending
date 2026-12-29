# iii

Upstream: https://github.com/iii-hq/iii

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/iii-hq/iii/releases/tag/iii/v0.28.2
- Windows 安装说明: https://iii.dev/docs/install
- 安装脚本: https://iii.dev/registry/install/iii/latest.ps1
- 资产直链:
  - https://github.com/iii-hq/iii/releases/download/iii/v0.28.2/iii-x86_64-pc-windows-msvc.zip
  - https://github.com/iii-hq/iii/releases/download/iii/v0.28.2/iii-aarch64-pc-windows-msvc.zip
  - https://github.com/iii-hq/iii/releases/download/iii/v0.28.2/iii-i686-pc-windows-msvc.zip

- Version: 0.28.2
- Conclusion: fixed
- Changes: Added missing 64bit (x86_64-pc-windows-msvc) architecture; license unknown -> Elastic-2.0 (engine/CLI per README).
- Official install: Windows: `irm https://iii.dev/registry/install/iii/latest.ps1 | iex`; the installer downloads the per-arch zip, verifies SHA-256, installs under the user profile, prepends it to the user PATH and prompts to set up a first project.
- Install script notes: Read iii.ps1 (0.28.2): pinned artifacts for aarch64/i686/x86_64-pc-windows-msvc with sha256, user PATH edit only, no admin/registry beyond PATH, no hardcoded credentials. Scoop shim replaces PATH edit. Manifest was missing the x86_64 (64bit) build - most Windows PCs could not install it.
- Verified bin: `{"64bit": "iii.exe", "arm64": "iii.exe", "32bit": "iii.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| iii-x86_64-pc-windows-msvc.zip | 16712541 | c001083b530e0e77c222bb791c91896d220afb4b817f2b05a3ab64277f17d465 | download |
| iii-aarch64-pc-windows-msvc.zip | 15599818 | 3280a0b26d02b4ec7d28e09eec96b0912aa873b9e464ca93ce9b044921ea21f2 | download |
| iii-i686-pc-windows-msvc.zip | 14905400 | 86c97255f11360fb6c6fcaad8a8527379f23027efbf6cd662b15d02a204a1035 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
iii.exe
```

Asset `arm64` - 1 files total:

```text
iii.exe
```

Asset `32bit` - 1 files total:

```text
iii.exe
```
