# deno

Upstream: [denoland/deno](https://github.com/denoland/deno)

## 2026-12-29

- Version: 2.9.10
- Assets:
  - `deno-x86_64-pc-windows-msvc.zip` (64bit, 44231544 bytes, sha256 `a450f28de01bcad49005eb4a1963883e871c19a0a1f642292882e5d079f3482d`, hash_source: asset_digest)
  - `deno-aarch64-pc-windows-msvc.zip` (arm64, 41973695 bytes, sha256 `e596785f62cff5b634258f31b09bb13dc4ed5d545e8a6daad387d48821ca009f`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=1):
  - `deno.exe`
- bin: `{"64bit": "deno.exe", "arm64": "deno.exe"}`
- extract_dir: `{"64bit": null, "arm64": null}`
- Official install: Official: install.ps1 irm|iex, Scoop, winget, etc. (rechecked after earlier deep audit).
- Install script notes: install.ps1 downloads the same windows-msvc zip to ~/.deno/bin and adds user PATH.
- Conclusion: **ok** - No change; single deno.exe per arch, digests re-verified.
