# horizon

Upstream: https://github.com/horizon-rust/horizon

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/horizon-rust/horizon/releases/tag/v0.2.97
- Windows 安装说明: https://playhorizon.dev/docs/install
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/horizon-rust/horizon/releases/download/v0.2.97/horizon-windows-x64.zip


- Version: 0.2.97
- Conclusion: fixed
- Changes: Added notes (Minecraft Java Edition requirement), shortcuts, and horizon-server/horizon-ctl bins (all verified in zip).
- Official install: Download the Horizon launcher zip from playhorizon.dev or GitHub releases; requires your own Minecraft: Java Edition (install 26.4.1 and start it once) - Horizon ships no Minecraft files.
- Install script notes: No install script; portable zip. Added notes about the Minecraft requirement and a Start Menu shortcut for the client.
- Verified bin: `["horizon-client.exe", "horizon-server.exe", "horizon-ctl.exe"]`
- Verified extract_dir: `"horizon-windows-x64"`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| horizon-windows-x64.zip | 31775574 | 29d3cef224aecdafea314cf6a3acb5caf8228edef9a3c5d73a0b4fe3b2696fca | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 881 files total, showing first 60:

```text
horizon-windows-x64/
horizon-windows-x64/crates/
horizon-windows-x64/crates/horizon-prepare/
horizon-windows-x64/crates/horizon-prepare/build.rs
horizon-windows-x64/crates/horizon-prepare/Cargo.toml
horizon-windows-x64/crates/horizon-prepare/output-versions.txt
horizon-windows-x64/crates/horizon-prepare/src/
horizon-windows-x64/crates/horizon-prepare/src/artifacts.rs
horizon-windows-x64/crates/horizon-prepare/src/exporters.rs
horizon-windows-x64/crates/horizon-prepare/src/files.rs
horizon-windows-x64/crates/horizon-prepare/src/inventory.rs
horizon-windows-x64/crates/horizon-prepare/src/java.rs
horizon-windows-x64/crates/horizon-prepare/src/lib.rs
horizon-windows-x64/crates/horizon-prepare/src/main.rs
horizon-windows-x64/crates/horizon-prepare/src/pyjson.rs
horizon-windows-x64/crates/horizon-prepare/src/sounds.rs
horizon-windows-x64/crates/horizon-prepare/src/survival.rs
horizon-windows-x64/crates/horizon-prepare/src/worker.rs
horizon-windows-x64/crates/horizon-prepare/tests/
horizon-windows-x64/crates/horizon-prepare/tests/java_selection.rs
horizon-windows-x64/crates/horizon-prepare/tests/support/
horizon-windows-x64/crates/horizon-prepare/tests/support/java_probe.rs
horizon-windows-x64/exporters/
horizon-windows-x64/exporters/client/
horizon-windows-x64/exporters/client/dev/
horizon-windows-x64/exporters/client/dev/horizonlab/
horizon-windows-x64/exporters/client/dev/horizonlab/parity/
horizon-windows-x64/exporters/client/dev/horizonlab/parity/PrepareWorker.class
horizon-windows-x64/exporters/client/dev/horizonlab/parity/VanillaBlockStateBindingOracle.class
horizon-windows-x64/exporters/client/dev/horizonlab/parity/VanillaCuboidModelOracle.class
horizon-windows-x64/exporters/client/dev/horizonlab/parity/VanillaEntityModelExporter.class
horizon-windows-x64/exporters/client/dev/horizonlab/parity/VanillaMobDataExporter$OneBlock.class
horizon-windows-x64/exporters/client/dev/horizonlab/parity/VanillaMobDataExporter.class
horizon-windows-x64/exporters/manifest.json
horizon-windows-x64/exporters/server/
horizon-windows-x64/exporters/server/dev/
horizon-windows-x64/exporters/server/dev/horizonlab/
horizon-windows-x64/exporters/server/dev/horizonlab/parity/
horizon-windows-x64/exporters/server/dev/horizonlab/parity/ParityData.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/PrepareWorker.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockBehaviourExporter.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$ClientWorld.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Data.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Flying.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Human.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Item.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Living.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Occupant.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Other.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Reptile.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Rules.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Server.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$ServerWorld.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Sources.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Stop.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Tnt.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle$Undead.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockLandingOracle.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockPropertiesOracle.class
horizon-windows-x64/exporters/server/dev/horizonlab/parity/VanillaBlockStateCodecOracle.class
```
