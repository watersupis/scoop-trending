# logto

Upstream: https://github.com/logto-io/logto

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/logto-io/logto/releases/tag/v1.47.0
- Windows 安装说明: 上游无 Windows 安装说明
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/logto-io/logto/releases/download/v1.47.0/logto.tar.gz

- Version: 1.47.0
- Conclusion: deprecated
- Changes: Moved to deprecated/ with notes giving Docker/npm+PostgreSQL official routes.
- Official install: Logto Cloud, Docker Compose, or `npm init @logto` with Node.js + PostgreSQL (docs.logto.io OSS guide); Helm chart for Kubernetes.
- Install script notes: The only release asset is logto.tar.gz, a Node.js server bundle (bin was pointing at node_modules/.pnpm/nodemon/.../windows-kill.exe inside it). No Windows executable exists; running it needs Node + PostgreSQL + DB seeding, not expressible as a Scoop portable package.
- Verified bin: `"node_modules/.pnpm/nodemon@3.1.7/node_modules/nodemon/bin/windows-kill.exe"`
- Verified extract_dir: `"logto"`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| logto.tar.gz | 288240654 | d9fe120152898da9ec7982997b5665b1c5f17fc36d5e98ea6a7bc3a17506b1cb | download |

### File listing (top level / bin layer, truncated)

Asset `tar` - 159430 files total, showing first 60:

```text
logto
logto/.dockerignore
logto/assets
logto/assets/showcase-logto-auth-sdks.gif
logto/assets/logto-features.png
logto/assets/showcase-logto-multi-tenancy.gif
logto/assets/showcase-logto-sign-in-exeperience.gif
logto/package.json
logto/vite.shared.config.ts
logto/build-manifest.json
logto/LICENSE
logto/.zap
logto/.zap/rules.conf
logto/Dockerfile.integration
logto/commitlint.config.ts
logto/renovate.json
logto/tsup.shared.config.ts
logto/render.yaml
logto/.gitpod.yml
logto/AWESOME.md
logto/AGENTS.md
logto/README.md
logto/Dockerfile
logto/end-user-flows
logto/end-user-flows/consent-flow.md
logto/end-user-flows/forgot-password-flow.md
logto/end-user-flows/submit-gates.md
logto/end-user-flows/sign-in-flow.md
logto/end-user-flows/register-flow.md
logto/packages
logto/packages/tunnel
logto/packages/tunnel/bin
logto/packages/tunnel/bin/index.js
logto/packages/tunnel/package.json
logto/packages/tunnel/lib
logto/packages/tunnel/lib/commands
logto/packages/tunnel/lib/commands/tunnel
logto/packages/tunnel/lib/commands/tunnel/utils.js
logto/packages/tunnel/lib/commands/tunnel/types.js
logto/packages/tunnel/lib/commands/tunnel/utils.test.js
logto/packages/tunnel/lib/commands/tunnel/utils.d.ts
logto/packages/tunnel/lib/commands/tunnel/index.d.ts
logto/packages/tunnel/lib/commands/tunnel/index.js
logto/packages/tunnel/lib/commands/tunnel/types.d.ts
logto/packages/tunnel/lib/commands/tunnel/utils.test.d.ts
logto/packages/tunnel/lib/commands/deploy
logto/packages/tunnel/lib/commands/deploy/utils.js
logto/packages/tunnel/lib/commands/deploy/types.js
logto/packages/tunnel/lib/commands/deploy/utils.d.ts
logto/packages/tunnel/lib/commands/deploy/index.d.ts
logto/packages/tunnel/lib/commands/deploy/index.js
logto/packages/tunnel/lib/commands/deploy/types.d.ts
logto/packages/tunnel/lib/utils.js
logto/packages/tunnel/lib/package-json.js
logto/packages/tunnel/lib/package-json.d.ts
logto/packages/tunnel/lib/utils.d.ts
logto/packages/tunnel/lib/index.d.ts
logto/packages/tunnel/lib/index.js
logto/packages/tunnel/src
logto/packages/tunnel/src/commands
```
