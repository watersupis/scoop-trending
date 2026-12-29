# cua

Upstream: [trycua/cua](https://github.com/trycua/cua)

## 2026-12-29

- Version: 0.36.8
- Assets:
  - `cua-cli-0.36.8-windows-x64.zip` (64bit, 105698897 bytes, sha256 `7b45734aff9c435d1cefe6f3f93da2c125bdfedc6e84dac93347f0c711f54bdc`, hash_source: asset_digest)
  - `cua-cli-0.36.8-windows-arm64.zip` (arm64, 97521518 bytes, sha256 `73041841b6f62350c97e1cf23ce5bb879686960063840659d4d2b4ef42e73377`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=3):
  - `cua.exe`
  - `cua-netgw.exe`
  - `cua-spacesd-linux-x86_64`
- bin: `{"64bit": "cua.exe", "arm64": "cua.exe"}`
- extract_dir: `{"64bit": null, "arm64": null}`
- Official install: Official: irm|iex installer; same cua-cli zip used here (rechecked after earlier deep audit).
- Install script notes: Installer copies cua.exe/cua-netgw.exe to %LOCALAPPDATA%\Programs\cua\bin and adds user PATH; config/telemetry under ~/.cua.
- Conclusion: **ok** - No change; listing (cua.exe, cua-netgw.exe, linux spacesd) and digests re-verified.
