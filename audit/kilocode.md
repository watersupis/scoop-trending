# kilocode

Upstream: https://github.com/Kilo-Org/kilocode

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Kilo-Org/kilocode/releases/tag/v7.2.1
- Windows 安装说明: https://github.com/Kilo-Org/kilocode#installation
- 安装脚本: https://kilo.ai/cli/install
- 资产直链:
  - https://github.com/Kilo-Org/kilocode/releases/download/v7.2.1/kilo-windows-x64.zip
  - https://github.com/Kilo-Org/kilocode/releases/download/v7.2.1/kilo-windows-arm64.zip

- Version: 7.2.1
- Conclusion: fixed
- Changes: 64bit asset changed kilo-windows-x64-baseline.zip -> kilo-windows-x64.zip (hash updated); arm64 unchanged.
- Official install: CLI via `npm install -g @kilocode/cli`, curl installer, Homebrew, or the release zip. README asset table: Windows (most PCs) = kilo-windows-x64.zip; x64-baseline is only for older CPUs without AVX.
- Install script notes: Read kilo install script: installs kilo to ~/.kilo/bin and edits PATH (registry on Windows), no credentials. Manifest used the baseline (no-AVX) build as the default 64bit build.
- Verified bin: `{"64bit": "kilo.exe", "arm64": "kilo.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| kilo-windows-x64.zip | 48219656 | c9f530be73d00db85567fe77a82c56d70d17d099e4b74edd51937a7802c5115d | download |
| kilo-windows-arm64.zip | 46331500 | ff574d11ac99ae9f5eccf8e612cbdab39680e01b456f4c2cfd5d96831ae89bb4 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
kilo.exe
```

Asset `arm64` - 1 files total:

```text
kilo.exe
```
