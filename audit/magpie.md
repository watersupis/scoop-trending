# magpie

Upstream: https://github.com/yetone/magpie
## 2026-12-29 — split desktop magpie / magpie-cli (user-requested add; CLI was already in bucket as magpie)

### 证据链接

- 审计版本 release: https://github.com/yetone/magpie/releases/tag/v0.1.7984
- Windows 安装说明: https://github.com/yetone/magpie#quick-start
- 安装脚本: https://usemagpie.ai/install.sh (Linux/macOS; Windows is the release exe)
- 资产直链:
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-windows-amd64.exe
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-windows-arm64.exe
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-cli-windows-amd64.exe
  - https://github.com/yetone/magpie/releases/download/v0.1.7984/magpie-cli-windows-arm64.exe

- Version: 0.1.7984
- Assets (desktop both downloaded, PE machine 0x8664/0xaa64, sha256 matches digest):
  - `magpie-windows-amd64.exe` (64bit, 136695808 bytes, sha256 `feaa444595910fbf8e48b76dcd7ea5d9ad1ab865d72cb9b113c33c74ca262b9f`, hash_source: download)
  - `magpie-windows-arm64.exe` (arm64, 124236288 bytes, sha256 `10dd24023b1de9428a75709f5a4ad57460308ebd81eaa98ee9942c39eceb8eb3`, hash_source: download)
- File listing: bare PE executables, no archive contents
- bin: `magpie.exe` (renamed via #/magpie.exe); extract_dir: none; shortcut Magpie
- Official install: download app from usemagpie.ai, or install.sh (checksum-verified, ~/.local/bin, uninstall restores agent configs, settings ~/.config/magpie kept unless --purge; no hardcoded credentials). Gateway 127.0.0.1:3425.
- Conclusion: **fixed/split** — magpie is now the desktop build, terminal build moved to magpie-cli (audit/magpie-cli.md); both shim `magpie`, notes say do not co-install.

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/yetone/magpie/releases/tag/v0.1.7946
- Windows 安装说明: https://github.com/yetone/magpie#quick-start
- 安装脚本: https://usemagpie.ai/install.sh
- 资产直链:
  - https://github.com/yetone/magpie/releases/download/v0.1.7946/magpie-cli-windows-amd64.exe
  - https://github.com/yetone/magpie/releases/download/v0.1.7946/magpie-cli-windows-arm64.exe

- Version: 0.1.7946
- Conclusion: fixed
- Changes: Added notes (terminal/CLI build vs desktop exe, config location); assets/hashes/bin verified.
- Official install: Download the app from usemagpie.ai or `curl -fsSL https://usemagpie.ai/install.sh | sh`; Windows release assets include magpie-windows-amd64.exe (desktop) and magpie-cli-windows-<arch>.exe (terminal build, this package). Settings in ~/.config/magpie.
- Install script notes: Read install.sh: checksum-verified downloads, links magpie into ~/.local/bin, uninstall restores agent configs and keeps ~/.config/magpie unless --purge; no hardcoded credentials. CLI exe assets verified as PE executables for both arches; added notes that this is the terminal build and where settings live.
- Verified bin: `{"64bit": "magpie.exe", "arm64": "magpie.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| magpie-cli-windows-amd64.exe | 131247616 | a1a37789c18e24257571d15c3ff357a86277a22d39dae70cbc82f104b2d87099 | download |
| magpie-cli-windows-arm64.exe | 119077376 | 4d4f108e32749a44c6963a77de25bb9096da6a3b445ba51a90c2b3598baf52e3 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
magpie-cli-windows-amd64.exe (bare PE executable, no archive contents)
```

Asset `arm64` - 1 files total:

```text
magpie-cli-windows-arm64.exe (bare PE executable, no archive contents)
```
