# kimi-cli

Upstream: https://github.com/MoonshotAI/kimi-cli

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/MoonshotAI/kimi-cli/releases/tag/1.52.0
- Windows 安装说明: https://moonshotai.github.io/kimi-cli/en/guides/getting-started.html
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/MoonshotAI/kimi-cli/releases/download/1.52.0/kimi-1.52.0-x86_64-pc-windows-msvc-onedir.zip
  - https://github.com/MoonshotAI/kimi-cli/releases/download/1.52.0/kimi-1.52.0-aarch64-pc-windows-msvc-onedir.zip

- Version: 1.52.0
- Conclusion: fixed
- Changes: Added notes: archived upstream, migrate to kimi-code, kimi shim conflict.
- Official install: Legacy Python Kimi CLI - upstream repo is archived and superseded by Kimi Code CLI (MoonshotAI/kimi-code); migration guide at moonshotai.github.io/kimi-code. Old installs are no longer supported upstream.
- Install script notes: Onedir zip contains kimi.exe plus its runtime files under kimi/. Binary still installs, but upstream says it will stop working; added notes directing users to kimi-code. Both kimi-cli and kimi-code shim `kimi`, so they cannot be installed side by side without a shim conflict.
- Verified bin: `{"arm64": "kimi.exe", "64bit": "kimi.exe"}`
- Verified extract_dir: `{"arm64": "kimi", "64bit": "kimi"}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| kimi-1.52.0-x86_64-pc-windows-msvc-onedir.zip | 73776124 | 7c424b7ce9a2918091c1d37738c90b410d766107de7e46039922e7ffd5c3d09a | download |
| kimi-1.52.0-aarch64-pc-windows-msvc-onedir.zip | 69592605 | cb727cafd48e1b5dc4ab80614dd95b24df46e57d2241f4f017362a53ca8b1c3a | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 3016 files total, showing first 60:

```text
kimi/kimi.exe
kimi/_internal/api-ms-win-core-console-l1-1-0.dll
kimi/_internal/api-ms-win-core-datetime-l1-1-0.dll
kimi/_internal/api-ms-win-core-debug-l1-1-0.dll
kimi/_internal/api-ms-win-core-errorhandling-l1-1-0.dll
kimi/_internal/api-ms-win-core-fibers-l1-1-0.dll
kimi/_internal/api-ms-win-core-fibers-l1-1-1.dll
kimi/_internal/api-ms-win-core-file-l1-1-0.dll
kimi/_internal/api-ms-win-core-file-l1-2-0.dll
kimi/_internal/api-ms-win-core-file-l2-1-0.dll
kimi/_internal/api-ms-win-core-handle-l1-1-0.dll
kimi/_internal/api-ms-win-core-heap-l1-1-0.dll
kimi/_internal/api-ms-win-core-interlocked-l1-1-0.dll
kimi/_internal/api-ms-win-core-kernel32-legacy-l1-1-1.dll
kimi/_internal/api-ms-win-core-libraryloader-l1-1-0.dll
kimi/_internal/api-ms-win-core-localization-l1-2-0.dll
kimi/_internal/api-ms-win-core-memory-l1-1-0.dll
kimi/_internal/api-ms-win-core-namedpipe-l1-1-0.dll
kimi/_internal/api-ms-win-core-processenvironment-l1-1-0.dll
kimi/_internal/api-ms-win-core-processthreads-l1-1-0.dll
kimi/_internal/api-ms-win-core-processthreads-l1-1-1.dll
kimi/_internal/api-ms-win-core-profile-l1-1-0.dll
kimi/_internal/api-ms-win-core-rtlsupport-l1-1-0.dll
kimi/_internal/api-ms-win-core-string-l1-1-0.dll
kimi/_internal/api-ms-win-core-synch-l1-1-0.dll
kimi/_internal/api-ms-win-core-synch-l1-2-0.dll
kimi/_internal/api-ms-win-core-sysinfo-l1-1-0.dll
kimi/_internal/api-ms-win-core-sysinfo-l1-2-0.dll
kimi/_internal/api-ms-win-core-timezone-l1-1-0.dll
kimi/_internal/api-ms-win-core-util-l1-1-0.dll
kimi/_internal/api-ms-win-crt-conio-l1-1-0.dll
kimi/_internal/api-ms-win-crt-convert-l1-1-0.dll
kimi/_internal/api-ms-win-crt-environment-l1-1-0.dll
kimi/_internal/api-ms-win-crt-filesystem-l1-1-0.dll
kimi/_internal/api-ms-win-crt-heap-l1-1-0.dll
kimi/_internal/api-ms-win-crt-locale-l1-1-0.dll
kimi/_internal/api-ms-win-crt-math-l1-1-0.dll
kimi/_internal/api-ms-win-crt-multibyte-l1-1-0.dll
kimi/_internal/api-ms-win-crt-process-l1-1-0.dll
kimi/_internal/api-ms-win-crt-runtime-l1-1-0.dll
kimi/_internal/api-ms-win-crt-stdio-l1-1-0.dll
kimi/_internal/api-ms-win-crt-string-l1-1-0.dll
kimi/_internal/api-ms-win-crt-time-l1-1-0.dll
kimi/_internal/api-ms-win-crt-utility-l1-1-0.dll
kimi/_internal/base_library.zip
kimi/_internal/libcrypto-3.dll
kimi/_internal/libffi-8.dll
kimi/_internal/libssl-3.dll
kimi/_internal/pyexpat.pyd
kimi/_internal/python3.dll
kimi/_internal/python314.dll
kimi/_internal/select.pyd
kimi/_internal/ucrtbase.dll
kimi/_internal/unicodedata.pyd
kimi/_internal/VCRUNTIME140.dll
kimi/_internal/VCRUNTIME140_1.dll
kimi/_internal/_asyncio.pyd
kimi/_internal/_bz2.pyd
kimi/_internal/_cffi_backend.cp314-win_amd64.pyd
kimi/_internal/_ctypes.pyd
```

Asset `arm64` - 3009 files total, showing first 60:

```text
kimi/kimi.exe
kimi/_internal/api-ms-win-core-console-l1-1-0.dll
kimi/_internal/api-ms-win-core-datetime-l1-1-0.dll
kimi/_internal/api-ms-win-core-debug-l1-1-0.dll
kimi/_internal/api-ms-win-core-errorhandling-l1-1-0.dll
kimi/_internal/api-ms-win-core-fibers-l1-1-0.dll
kimi/_internal/api-ms-win-core-fibers-l1-1-1.dll
kimi/_internal/api-ms-win-core-file-l1-1-0.dll
kimi/_internal/api-ms-win-core-file-l1-2-0.dll
kimi/_internal/api-ms-win-core-handle-l1-1-0.dll
kimi/_internal/api-ms-win-core-heap-l1-1-0.dll
kimi/_internal/api-ms-win-core-interlocked-l1-1-0.dll
kimi/_internal/api-ms-win-core-libraryloader-l1-1-0.dll
kimi/_internal/api-ms-win-core-localization-l1-2-0.dll
kimi/_internal/api-ms-win-core-memory-l1-1-0.dll
kimi/_internal/api-ms-win-core-namedpipe-l1-1-0.dll
kimi/_internal/api-ms-win-core-processenvironment-l1-1-0.dll
kimi/_internal/api-ms-win-core-processthreads-l1-1-0.dll
kimi/_internal/api-ms-win-core-processthreads-l1-1-1.dll
kimi/_internal/api-ms-win-core-profile-l1-1-0.dll
kimi/_internal/api-ms-win-core-rtlsupport-l1-1-0.dll
kimi/_internal/api-ms-win-core-string-l1-1-0.dll
kimi/_internal/api-ms-win-core-synch-l1-1-0.dll
kimi/_internal/api-ms-win-core-synch-l1-2-0.dll
kimi/_internal/api-ms-win-core-sysinfo-l1-1-0.dll
kimi/_internal/api-ms-win-core-timezone-l1-1-0.dll
kimi/_internal/api-ms-win-core-util-l1-1-0.dll
kimi/_internal/api-ms-win-crt-conio-l1-1-0.dll
kimi/_internal/api-ms-win-crt-convert-l1-1-0.dll
kimi/_internal/api-ms-win-crt-environment-l1-1-0.dll
kimi/_internal/api-ms-win-crt-filesystem-l1-1-0.dll
kimi/_internal/api-ms-win-crt-heap-l1-1-0.dll
kimi/_internal/api-ms-win-crt-locale-l1-1-0.dll
kimi/_internal/api-ms-win-crt-math-l1-1-0.dll
kimi/_internal/api-ms-win-crt-multibyte-l1-1-0.dll
kimi/_internal/api-ms-win-crt-process-l1-1-0.dll
kimi/_internal/api-ms-win-crt-runtime-l1-1-0.dll
kimi/_internal/api-ms-win-crt-stdio-l1-1-0.dll
kimi/_internal/api-ms-win-crt-string-l1-1-0.dll
kimi/_internal/api-ms-win-crt-time-l1-1-0.dll
kimi/_internal/api-ms-win-crt-utility-l1-1-0.dll
kimi/_internal/base_library.zip
kimi/_internal/libcrypto-3-arm64.dll
kimi/_internal/libffi-8.dll
kimi/_internal/libssl-3-arm64.dll
kimi/_internal/pyexpat.pyd
kimi/_internal/python3.dll
kimi/_internal/python314.dll
kimi/_internal/select.pyd
kimi/_internal/ucrtbase.dll
kimi/_internal/unicodedata.pyd
kimi/_internal/VCRUNTIME140.dll
kimi/_internal/_asyncio.pyd
kimi/_internal/_bz2.pyd
kimi/_internal/_cffi_backend.cp314-win_arm64.pyd
kimi/_internal/_ctypes.pyd
kimi/_internal/_decimal.pyd
kimi/_internal/_elementtree.pyd
kimi/_internal/_hashlib.pyd
kimi/_internal/_lzma.pyd
```
