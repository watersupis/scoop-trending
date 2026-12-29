# LMCache

Upstream: https://github.com/LMCache/LMCache

## 2026-12-29
### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/LMCache/LMCache/releases/tag/v0.5.9
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/LMCache/LMCache/releases/download/v0.5.9/lmcache-0.5.9.tar.gz

- Version: 0.5.9
- Conclusion: deprecated
- Assets:
  - `lmcache-0.5.9.tar.gz` (default, 9439501 bytes, sha256 `226a729050a9163575af938a7bdd1feca174e3f4f5dfac2b3b3ba7925a71000b`, hash_source=download)
- File listing (top level / bin layer, truncated, total_files=3000):
  - `lmcache-0.5.9/ (sdist source tree, downloaded and listed: 3000 entries, no .exe; docs/make.bat was the old bin)`
- Verified bin: `null`
- Verified extract_dir: `"lmcache-0.5.9"`
- Official install: pip install lmcache (Linux + CUDA/vLLM stack, docs.lmcache.ai).
- Install script notes: setup.py source package; release assets are the sdist tar.gz plus Linux wheels only.
- Changes: Moved bucket/LMCache.json to deprecated/LMCache.json: no Windows binary exists, old bin pointed at docs/make.bat in the source tree. Notes give the official pip install route.
- Commit: {"deprecated_put": "db4785db61cb6f11129b99d64a47988d01aa7bf3", "bucket_delete": "92e3ea04644fcd4129565c6feb43802dc1d6897e"}
