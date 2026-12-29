# OpenFlux

Upstream: https://github.com/p1neappleXpress/OpenFlux

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/p1neappleXpress/OpenFlux/releases/tag/0.0.1
- Windows 安装说明: https://github.com/p1neappleXpress/OpenFlux#quickstart
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/p1neappleXpress/OpenFlux/releases/download/0.0.1/universal-bypass-tool-windows-386.exe
  - https://github.com/p1neappleXpress/OpenFlux/releases/download/0.0.1/universal-bypass-tool-windows-amd64.exe
  - https://github.com/p1neappleXpress/OpenFlux/releases/download/0.0.1/WinDivert.dll
  - https://github.com/p1neappleXpress/OpenFlux/releases/download/0.0.1/WinDivert64.sys
  - https://github.com/p1neappleXpress/OpenFlux/releases/download/0.0.1/universal-bypass-tool-windows-arm64.exe

- Version: 0.0.1
- Conclusion: fixed
- Assets:
  - `universal-bypass-tool-windows-386.exe` (32bit, 11904000 bytes, sha256 `ebfa0c524e69e454d40bf6cb17204766fcf525507db2cc78bc2ede727e1bad3b`, hash_source=asset_digest)
  - `universal-bypass-tool-windows-amd64.exe` (64bit, 12601344 bytes, sha256 `d53f340f0acad8342510f8f8232c0339185fe4f5c03105ff7db84c38849dd7b6`, hash_source=download)
  - `WinDivert.dll` (64bit, 47616 bytes, sha256 `c1e060ee19444a259b2162f8af0f3fe8c4428a1c6f694dce20de194ac8d7d9a2`, hash_source=download)
  - `WinDivert64.sys` (64bit, 94144 bytes, sha256 `8da085332782708d8767bcace5327a6ec7283c17cfb85e40b03cd2323a90ddc2`, hash_source=asset_digest)
  - `universal-bypass-tool-windows-arm64.exe` (arm64, 11622400 bytes, sha256 `3be8623aa41ff5a61fb43dd0bcba4714e2c3968b468c5df2ef0d14285946e821`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `universal-bypass-tool-windows-<arch>.exe single binary (+ WinDivert.dll/WinDivert64.sys for 64bit)`
- Verified bin: `[["OpenFlux.exe", "openflux"]]`
- Verified extract_dir: `null`
- Official install: Build from source (go build) or download release binaries; exit node on a VPS/PHP hosting, client SOCKS5 or full-tunnel.
- Install script notes: No Windows install script (build_all.sh etc. are build scripts; deploy/ is the VPS exit installer). Windows full-tunnel uses WinDivert (tunnel/l3/backend_windows.go) needing WinDivert.dll + WinDivert64.sys beside the exe and admin rights; SOCKS5 mode needs neither.
- Changes: License corrected to GPL-3.0-or-later, bin alias openflux, 64bit now also downloads WinDivert.dll/WinDivert64.sys sidecars (hashes from asset digests; upstream ships no 32bit/arm64 driver), notes (exit node required, SOCKS5 example, TUN admin).
- Commit: {"commit": "11e9a08e62d77e2684310caadac67373b583ad16"}
