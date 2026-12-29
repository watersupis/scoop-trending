# xerj

Upstream: https://github.com/xerj-org/xerj

## 2026-12-29 — fixed

- Version: 1.0.0-rc.95
- Assets:
  - `xerj-1.0.0-rc.95-x86_64-pc-windows-msvc.zip` (29711558 bytes) sha256 `23648a3b2e3965b60c4939876a1f3d43f1b9a609b61b3d406e752b8336220385` (hash_source: asset_digest)
  - `xerj-1.0.0-rc.95-aarch64-pc-windows-msvc.zip` (27506925 bytes) sha256 `9055c061c6c835a0000d651f31c7eda056fdbb223b6c87fe6d30aeefd2cbad79` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `xerj-1.0.0-rc.95-x86_64-pc-windows-msvc/xerj.exe`
  - `LICENSE`
  - `README.md`
  - total_files: 3
- Verified bin: xerj.exe
- Verified extract_dir: xerj-$version-<arch>-pc-windows-msvc
- Official install: irm xerj.org/get.ps1 | iex, or release zip.
- Install script notes: Single static binary; data in chosen --data-dir; optional ~90MB neural model downloaded by installer --with-model, not in zip.
- Conclusion: fixed. Verified extract_dir/bin; stripped sha256: prefixes; notes (data-dir, model download).
