# ComfyUI

Upstream: https://github.com/Comfy-Org/ComfyUI

## 2026-12-29 — split into GPU variants
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.50.0 （索引页，拆分至 ComfyUI-AMD / ComfyUI-Nvidia）
- Windows 安装说明: https://github.com/Comfy-Org/ComfyUI#installing
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Comfy-Org/ComfyUI/releases/download/v0.50.0/ComfyUI_windows_portable_amd.7z
  - https://github.com/Comfy-Org/ComfyUI/releases/download/v0.50.0/ComfyUI_windows_portable_nvidia.7z

`bucket/ComfyUI.json` was removed and split by GPU vendor (user decision 2026-12-29).
Scoop cannot detect the GPU, so pick manually:

- Nvidia: `bucket/ComfyUI-Nvidia.json`, report `audit/ComfyUI-Nvidia.md`
- AMD: `bucket/ComfyUI-AMD.json`, report `audit/ComfyUI-AMD.md`

This file is kept as an index; the pre-split audit history was carried into both variant reports.
