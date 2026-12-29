# Pixelle-Video

Upstream: https://github.com/AIDC-AI/Pixelle-Video

## 2026-12-29 — fixed
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/AIDC-AI/Pixelle-Video/releases/tag/v0.1.15
- Windows 安装说明: https://github.com/AIDC-AI/Pixelle-Video#-windows-一键整合包推荐-windows-用户使用
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/AIDC-AI/Pixelle-Video/releases/download/v0.1.15/Pixelle-Video-v0.1.15-win64.zip

- Version: 0.1.15
- Assets:
- `Pixelle-Video-v0.1.15-win64.zip` (398621192 bytes) sha256 `12f110ad26df1cda2cf3fdc5009c458c4a1b1e3091af23209f79ae3168ab00f3` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
- `Pixelle-Video-v0.1.15-win64/start.bat`
- `Pixelle-Video-v0.1.15-win64/README.txt`
- `Pixelle-Video-v0.1.15-win64/data/`
- `Pixelle-Video-v0.1.15-win64/output/`
- `Pixelle-Video-v0.1.15-win64/Pixelle-Video/ (source)`
- `Pixelle-Video-v0.1.15-win64/python/ (bundled Python, listing from zip local headers of partial download; hash via asset digest)`
- Verified bin: python/python311/Scripts/pixelle-video.exe
- Verified extract_dir: Pixelle-Video-v0.1.15-win64
- Official install: Windows one-click bundle zip: unzip, run start.bat, Web UI on localhost:8501; no Python/uv/ffmpeg install needed.
- Install script notes: start.bat launches bundled Python Web UI; config via Web UI, videos saved to output/. No registry/PATH writes.
- Conclusion: fixed. Added persist data/output and launch notes (start.bat/Web UI/API keys). extract_dir verified in zip listing, hash matches asset digest.
