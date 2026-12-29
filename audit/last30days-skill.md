# last30days-skill

Upstream: https://github.com/mvanhorn/last30days-skill

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/mvanhorn/last30days-skill/releases/tag/v5.1.2
- Windows 安装说明: https://github.com/mvanhorn/last30days-skill#install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/mvanhorn/last30days-skill/releases/download/v5.1.2/last30days-core-windows-amd64.exe

- Version: 5.1.2
- Conclusion: deprecated
- Changes: Moved to deprecated/ with notes giving the official skill/plugin install routes.
- Official install: Install as an agent skill/plugin: Claude Code `/plugin marketplace add mvanhorn/last30days-skill`, other hosts `npx skills add mvanhorn/last30days-skill -g`, claude.ai via last30days.skill upload, Claude Desktop via .mcpb bundle.
- Install script notes: The windows asset last30days-core-windows-amd64.exe is only the skill's helper engine: strings in the exe say 'last30days-core is a helper program for the last30days skill. It is not an installer. The skill downloads and runs its own copy when it needs one.' There is no standalone Windows program to shim; the skill files (SKILL.md/scripts) are not in the exe.
- Verified bin: `"last30days-skill.exe"`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| last30days-core-windows-amd64.exe | 2449408 | 3802a6e7e8a3193136cbf25f6831b93fe40109654c03ce5193c8acd4747bbfa8 | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 1 files total:

```text
last30days-core-windows-amd64.exe (bare PE executable, no archive contents)
```
