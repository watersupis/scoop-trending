# ComfyUI-AMD

Upstream: https://github.com/Comfy-Org/ComfyUI

## 2026-12-29 — split
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.50.0
- Windows 安装说明: https://github.com/Comfy-Org/ComfyUI#installing
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/Comfy-Org/ComfyUI/releases/download/v0.50.0/ComfyUI_windows_portable_amd.7z

- Conclusion: fixed (split by GPU vendor, user decision 2026-12-29)
- Changes: `bucket/ComfyUI.json` (AMD build only) split into `bucket/ComfyUI-AMD.json` (this file, same asset/hash/bin) and `bucket/ComfyUI-Nvidia.json`; original manifest removed. Notes cross-reference each other (pick by GPU vendor).
- Version: 0.50.0
- Assets: `ComfyUI_windows_portable_amd.7z` (1587621825 bytes, sha256 `e225d57f159956f0625d7118ce92f6a370e01d71751b7440c55cb3ed8baf7563`, hash_source=asset_digest, unchanged from previous audit)
- Verified bin: `[["run_amd_gpu.bat", "comfyui"]]`, extract_dir `ComfyUI_windows_portable`
- Commits: cfaf5b2 (manifest), e101640 (remove original)

## 2026-12-29

- Version: 0.50.0
- Conclusion: fixed
- Assets:
  - `ComfyUI_windows_portable_amd.7z` (default, 1587621825 bytes, sha256 `e225d57f159956f0625d7118ce92f6a370e01d71751b7440c55cb3ed8baf7563`, hash_source=asset_digest)
- File listing (top level / bin layer):
  - `ComfyUI_windows_portable/`
  - `ComfyUI_windows_portable/run_amd_gpu.bat`
  - `ComfyUI_windows_portable/run_amd_gpu_enable_dynamic_vram.bat`
  - `ComfyUI_windows_portable/ComfyUI/`
  - `ComfyUI_windows_portable/python_embeded/`
  - `ComfyUI_windows_portable/update/ (structure from upstream .ci/windows_amd_base_files + docs; 1.5GB not downloaded)`
- Verified bin: `[["run_amd_gpu.bat", "comfyui"]]`
- Verified extract_dir: `"ComfyUI_windows_portable"`
- Official install: Comfy Desktop recommended; Windows Portable .7z per GPU vendor (nvidia/amd/intel, legacy cu126) unzip-and-run; comfy-cli pip; manual git+pip.
- Install script notes: Portable build (docs/installation.md + .ci/windows_amd_base_files): ComfyUI_windows_portable/{run_amd_gpu.bat, run_amd_gpu_enable_dynamic_vram.bat, ComfyUI/, python_embeded/, update/}. Embedded Python/PyTorch, checkpoints in ComfyUI\models\checkpoints, no registry/PATH/service.
- Changes: Manifest had no bin/extract_dir and silently chose the AMD build. Added extract_dir ComfyUI_windows_portable, bin run_amd_gpu.bat as comfyui, persist ComfyUI models/output/custom_nodes/user, notes (AMD variant, Nvidia/Intel should use matching vendor build, CPU-only command, 1.5GB hash verified via asset digest, not downloaded).
- Commit: {"commit": "6df0f8f2276f657fc31cd453a7a52d5eb4dd4de6"}
