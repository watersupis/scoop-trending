# ComfyUI

Upstream: https://github.com/Comfy-Org/ComfyUI

## 2026-12-29 — split into GPU variants

`bucket/ComfyUI.json` was removed and split by GPU vendor (user decision 2026-12-29).
Scoop cannot detect the GPU, so pick manually:

- Nvidia: `bucket/ComfyUI-Nvidia.json`, report `audit/ComfyUI-Nvidia.md`
- AMD: `bucket/ComfyUI-AMD.json`, report `audit/ComfyUI-AMD.md`

This file is kept as an index; the pre-split audit history was carried into both variant reports.
