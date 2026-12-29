# dbt-core

Upstream: [dbt-labs/dbt-core](https://github.com/dbt-labs/dbt-core)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/dbt-labs/dbt/releases/tag/v1.11.11
- Windows 安装说明: https://github.com/dbt-labs/dbt-core#getting-started
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/dbt-labs/dbt-core/releases/download/v1.11.11/dbt_core-1.11.11.tar.gz


- Version: 1.11.11
- Assets:
  - `dbt_core-1.11.11.tar.gz` (-, 973079 bytes, sha256 `e53cfccc8c9c13a082e518bf80cf3bb33c2f1fdc3cab48ec822ef93737eccb81`, hash_source: asset_digest)
- File listing (top level / bin level; total_files=2):
  - `dbt_core-1.11.11-py3-none-any.whl`
  - `dbt_core-1.11.11.tar.gz (sdist: dbt/ package + dbt/docs/make.bat)`
- bin: `null`
- extract_dir: `"dbt_core-1.11.11"`
- Official install: Official: pip/uv install dbt-core (plus an adapter such as dbt-duckdb); docs.getdbt.com install guide. Needs Python.
- Install script notes: Release assets are only a Python wheel and sdist tar.gz; old bin was dbt/docs/make.bat inside the sdist. No Windows executable.
- Conclusion: **deprecated** - Moved to deprecated/: Python package, no Windows binary; install via pip/uv.
