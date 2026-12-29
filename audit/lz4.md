# lz4

Upstream: https://github.com/lz4/lz4

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/lz4/lz4/releases/tag/v1.11.0
- Windows 安装说明: https://github.com/lz4/lz4#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/lz4/lz4/releases/download/v1.11.0/lz4_win64_v1_11_0.zip
  - https://github.com/lz4/lz4/releases/download/v1.11.0/lz4_win32_v1_11_0.zip

- Version: 1.11.0
- Conclusion: fixed
- Changes: 64bit asset source tarball -> lz4_win64 zip; bin lz4.exe both arches; autoupdate uses $underscoreVersion.
- Official install: Windows binaries lz4_win64_v<version>.zip / lz4_win32_v<version>.zip from GitHub releases; source tarball is for building.
- Install script notes: Old 64bit entry pointed at the source tarball lz4-1.11.0.tar.gz with bin build/VS2022/_build.bat (a build script in the source tree), and the 32bit autoupdate URL hardcoded v1_11_0. Fixed 64bit to the win64 zip and templated both autoupdate URLs with $underscoreVersion.
- Verified bin: `{"64bit": "lz4.exe", "32bit": "lz4.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| lz4_win64_v1_11_0.zip | 335745 | 02969870683aff32a4eb0ce2d3d84fddcd590818378ccdf66a1c79e03118fbac | download |
| lz4_win32_v1_11_0.zip | 304694 | 791ad842bb8d4163a62731f546597d8a43f70d6c53ca9542e09302bce5371441 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 5 files total:

```text
COPYING
LICENSE-lib
lz4.exe
NEWS
README.md
```

Asset `32bit` - 5 files total:

```text
COPYING
LICENSE-lib
lz4.exe
NEWS
README.md
```
