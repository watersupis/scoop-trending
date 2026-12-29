# pytorch

上游仓库：https://github.com/pytorch/pytorch

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/pytorch/pytorch/releases/tag/v2.16.0
- Windows 安装说明: https://github.com/pytorch/pytorch#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/pytorch/pytorch/releases/download/v2.16.0/pytorch-v2.16.0.tar.gz

- version: 2.16.0
- 资产：
  - `pytorch-v2.16.0.tar.gz` size=833712763 sha256=`946cc8ab1c15a156f9721e0e6a627fce099284cce883aefe8d152706dccbb098` hash_source=asset_digest
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `pytorch-v2.16.0.tar.gz` total_files=1
    - `(tar.gz not fully downloaded; hash via asset digest)`
- 验证 bin: `["third_party/VulkanMemoryAllocator/bin/VmaSample_Release_vs2022.exe"]`
- extract_dir: `["pytorch-v2.16.0"]`
- 官方安装方式：pip install torch (CPU/CUDA wheels from pytorch.org index) or conda; source build needs Python 3.11+, VS Build Tools, CUDA/cuDNN.
- 安装脚本行为：GitHub release v2.16.0 publishes only source tarballs pytorch-v2.16.0.tar.gz (833MB) and torch-2.16.0.tar.gz (806MB); no Windows binary. Old bin pointed at third_party/VulkanMemoryAllocator sample exe inside the source tree.
- 结论：deprecated。Deprecated with official pip install instructions in notes. Hash of source tarball verified via asset digest (>500MB, not downloaded).
