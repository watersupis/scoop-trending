# googletest

Upstream: [google/googletest](https://github.com/google/googletest)

## 2026-12-29

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/google/googletest/releases/tag/v1.18.0
- Windows 安装说明: https://github.com/google/googletest#getting-started
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/google/googletest/releases/download/v1.18.0/googletest-1.18.0.tar.gz


- Version: 1.18.0
- Assets:
  - `googletest-1.18.0.tar.gz` (-, 894741 bytes, sha256 `6e3191c1455468b3fc35a417fb565c1c5071aee1b7e7f85e30cf48a98d37d8b5`, hash_source: download)
- File listing (top level / bin level, truncated; total_files=283):
  - `googletest-1.18.0/CMakeLists.txt`
  - `googletest-1.18.0/googletest/`
  - `googletest-1.18.0/googlemock/`
  - `googletest-1.18.0/ci/windows-presubmit.bat`
- bin: `null`
- extract_dir: `"googletest-1.18.0"`
- Official install: C++ testing library: integrate via CMake FetchContent/add_subdirectory, vcpkg or Conan; build from source.
- Install script notes: Release asset is only the source tarball googletest-1.18.0.tar.gz (283 files, CMake/Bazel); old bin was ci/windows-presubmit.bat. No Windows program.
- Conclusion: **deprecated** - Moved to deprecated/: library source only, no Windows binary.
