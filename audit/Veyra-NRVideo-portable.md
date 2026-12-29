# Veyra-NRVideo-portable

Upstream: https://github.com/Likely7/Veyra-NRVideo

## 2026-12-29 — split into GPU variants

### 证据链接（2026-12-29 回填）

- 审计版本 release: release 页未确认（索引页无单独审计版本，拆分后见 Veyra-AMD / Veyra-Nvidia 报告）: https://github.com/Likely7/Veyra-NRVideo/releases
- Windows 安装说明: https://github.com/Likely7/Veyra-NRVideo#install-and-upgrade
- 安装脚本: 无安装脚本
- 资产直链:
  - 无（索引页，资产见 Veyra-AMD / Veyra-Nvidia 报告）


`bucket/Veyra-NRVideo-portable.json` was removed and split by GPU vendor (user decision 2026-12-29):

- Nvidia: `bucket/Veyra-Nvidia.json`, report `audit/Veyra-Nvidia.md`
- AMD: `bucket/Veyra-AMD.json`, report `audit/Veyra-AMD.md`

This file is kept as an index; the pre-split audit history was carried into both variant reports.
