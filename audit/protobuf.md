# protobuf

上游仓库：https://github.com/protocolbuffers/protobuf

## 2026-12-29 审核

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/protocolbuffers/protobuf/releases/tag/v37.1
- Windows 安装说明: https://protobuf.dev/installation/
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/protocolbuffers/protobuf/releases/download/v37.1/protoc-37.1-win64.zip
  - https://github.com/protocolbuffers/protobuf/releases/download/v37.1/protoc-37.1-win32.zip

- version: 37.1
- 资产：
  - `protoc-37.1-win64.zip` size=3697139 sha256=`45c8ba4bd45cee831504da9a1bd410e5c50e3a48bf658553de5586071e7640c0` hash_source=download
  - `protoc-37.1-win32.zip` size=3782669 sha256=`fdbf5398771e125725e8f3b1222226806afe4d5329a3dc11347367e177fc6937` hash_source=download
- 解包文件列表（顶层及 bin 所在层，截断）：
  - `protoc-37.1-win64.zip` total_files=27
    - `bin/`
    - `bin/protoc.exe`
    - `include/`
    - `include/google/`
    - `include/google/protobuf/`
    - `include/google/protobuf/any.proto`
    - `include/google/protobuf/api.proto`
    - `include/google/protobuf/c_sharp_features.proto`
    - `include/google/protobuf/compiler/`
    - `include/google/protobuf/compiler/plugin.proto`
    - `include/google/protobuf/cpp_features.proto`
    - `include/google/protobuf/cpp_file_options.proto`
    - `include/google/protobuf/cpp_options.proto`
    - `include/google/protobuf/descriptor.proto`
    - `include/google/protobuf/duration.proto`
    - `include/google/protobuf/empty.proto`
    - `include/google/protobuf/field_mask.proto`
    - `include/google/protobuf/go_features.proto`
    - `include/google/protobuf/java_features.proto`
    - `include/google/protobuf/json_enumvalue_options.proto`
  - `protoc-37.1-win32.zip` total_files=27
    - `bin/`
    - `bin/protoc.exe`
    - `include/`
    - `include/google/`
    - `include/google/protobuf/`
    - `include/google/protobuf/any.proto`
    - `include/google/protobuf/api.proto`
    - `include/google/protobuf/c_sharp_features.proto`
    - `include/google/protobuf/compiler/`
    - `include/google/protobuf/compiler/plugin.proto`
    - `include/google/protobuf/cpp_features.proto`
    - `include/google/protobuf/cpp_file_options.proto`
    - `include/google/protobuf/cpp_options.proto`
    - `include/google/protobuf/descriptor.proto`
    - `include/google/protobuf/duration.proto`
    - `include/google/protobuf/empty.proto`
    - `include/google/protobuf/field_mask.proto`
    - `include/google/protobuf/go_features.proto`
    - `include/google/protobuf/java_features.proto`
    - `include/google/protobuf/json_enumvalue_options.proto`
- 验证 bin: `["bin/protoc.exe", "bin/protoc.exe"]`
- extract_dir: `[]`
- 官方安装方式：protoc prebuilt zips per platform (protoc-<ver>-win64.zip / win32.zip) containing bin/protoc.exe and include/ protos; libraries via package managers/source.
- 安装脚本行为：Old asset protobuf-37.1.bazel.tar.gz is the source tree (4193 files, bin was appveyor.bat CI script). protoc zips need no installer; include dir used via -I.
- 结论：fixed。Switched to protoc-37.1-win64.zip (64bit) + win32.zip (32bit), bin bin/protoc.exe, autoupdate templates fixed. Both zips downloaded and listed, hashes verified.
