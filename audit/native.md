# native

Upstream: https://github.com/vercel-labs/native

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/vercel-labs/native/releases/tag/v0.11.1
- Windows 安装说明: https://native-sdk.dev/docs/quick-start
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/vercel-labs/native/releases/download/v0.11.1/native-sdk-win32-x64.exe
  - https://github.com/vercel-labs/native/releases/download/v0.11.1/native-sdk-win32-arm64.exe

- Version: 0.11.1
- Conclusion: fixed
- Changes: Added suggest (Node.js 24+, Zig) and notes; assets/hashes/bin verified.
- Official install: Install the CLI with Node.js 24+: `npm install -g @native-sdk/cli`, then `native init/dev/build`. The release exe is the same CLI as a standalone binary. It uses a Zig toolchain from PATH or offers to download the pinned version.
- Install script notes: No installer script for the exe; verified PE executables for x64/arm64. Added suggest nodejs + zig and notes, since TypeScript-core projects need Node and native builds need Zig.
- Verified bin: `{"64bit": "native.exe", "arm64": "native.exe"}`
- Verified extract_dir: `{}`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| native-sdk-win32-x64.exe | 3823104 | 6510ef4ed6762a723bc3f2d297985fbae5d40f0afd05f970a918c38c395974a6 | download |
| native-sdk-win32-arm64.exe | 3452928 | 28a3733c124b2102b43598228146bf407bea8c60a985d63eb92b5ed08f15db47 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
native-sdk-win32-x64.exe (bare PE executable, no archive contents)
```

Asset `arm64` - 1 files total:

```text
native-sdk-win32-arm64.exe (bare PE executable, no archive contents)
```
