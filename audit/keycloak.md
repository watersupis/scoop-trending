# keycloak

Upstream: https://github.com/keycloak/keycloak

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/keycloak/keycloak/releases/tag/26.8.4
- Windows 安装说明: https://www.keycloak.org/downloads.html
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/keycloak/keycloak/releases/download/26.8.4/keycloak-26.8.4.zip

- Version: 26.8.4
- Conclusion: fixed
- Changes: Switched tar.gz -> zip distribution; added suggest JDK, notes (kc.bat start-dev, JAVA_HOME) and persist conf/data.
- Official install: Download the distribution zip/tar.gz from keycloak.org/downloads or GitHub releases, unzip and run `bin\kc.bat start-dev`; or Docker quay.io/keycloak/keycloak. Requires a JDK (Java 21+ for Keycloak 26).
- Install script notes: kc.bat is the official launcher (not a stray script): it locates Java via JAVA_HOME/PATH and runs the Quarkus server from lib/. Old manifest had no JDK dependency declared and used the tar.gz; switched to the zip distribution, added suggest JDK and notes, persist conf/data so config and the embedded DB survive updates.
- Verified bin: `"bin/kc.bat"`
- Verified extract_dir: `"keycloak-26.8.4"`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| keycloak-26.8.4.zip | 174090487 | 4e9aad1a4beed29335f2b4e0880cbf63409c9e87ec99ae2de89a44870e88b1d0 | download |

### File listing (top level / bin layer, truncated)

Asset `zip` - 517 files total, showing first 60:

```text
keycloak-26.8.4/
keycloak-26.8.4/conf/
keycloak-26.8.4/themes/
keycloak-26.8.4/bin/
keycloak-26.8.4/bin/client/
keycloak-26.8.4/bin/client/lib/
keycloak-26.8.4/providers/
keycloak-26.8.4/lib/
keycloak-26.8.4/lib/app/
keycloak-26.8.4/lib/lib/
keycloak-26.8.4/lib/lib/main/
keycloak-26.8.4/lib/lib/boot/
keycloak-26.8.4/lib/lib/deployment/
keycloak-26.8.4/lib/quarkus/
keycloak-26.8.4/conf/truststores/
keycloak-26.8.4/version.txt
keycloak-26.8.4/bin/federation-sssd-setup.sh
keycloak-26.8.4/bin/kc.bat
keycloak-26.8.4/bin/kc.sh
keycloak-26.8.4/bin/kcadm.bat
keycloak-26.8.4/lib/lib/main/org.infinispan.infinispan-commons-16.0.15.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.reactive.smallrye-mutiny-vertx-bridge-common-3.23.1.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.reactive.smallrye-reactive-converter-api-3.0.3.jar
keycloak-26.8.4/lib/lib/main/org.hibernate.orm.hibernate-graalvm-7.4.17.Final.jar
keycloak-26.8.4/lib/lib/main/net.java.dev.jna.jna-5.8.0.jar
keycloak-26.8.4/lib/lib/main/io.vertx.vertx-web-client-4.5.36.jar
keycloak-26.8.4/lib/lib/main/org.glassfish.jaxb.txw2-4.0.9.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.reactive.smallrye-mutiny-vertx-core-3.23.1.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-micrometer-3.40.2.jar
keycloak-26.8.4/lib/lib/main/io.opentelemetry.opentelemetry-exporter-otlp-1.62.0.jar
keycloak-26.8.4/lib/lib/main/io.netty.netty-resolver-4.1.140.Final.jar
keycloak-26.8.4/lib/lib/main/org.apache.santuario.xmlsec-3.0.6.jar
keycloak-26.8.4/lib/lib/main/io.vertx.vertx-codegen-4.5.36.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.config.smallrye-config-common-3.17.2.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-datasource-common-3.40.2.jar
keycloak-26.8.4/lib/lib/main/org.wildfly.security.wildfly-elytron-credential-2.9.4.Final.jar
keycloak-26.8.4/lib/lib/main/com.apicatalog.titanium-json-ld-1.3.3.jar
keycloak-26.8.4/lib/lib/main/jakarta.inject.jakarta.inject-api-2.0.1.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-jdbc-h2-3.40.2.jar
keycloak-26.8.4/lib/lib/main/io.opentelemetry.opentelemetry-context-1.62.0.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-rest-3.40.2.jar
keycloak-26.8.4/lib/lib/main/org.keycloak.keycloak-server-spi-private-26.8.4.jar
keycloak-26.8.4/lib/lib/main/org.jctools.jctools-core-4.0.5.jar
keycloak-26.8.4/lib/lib/main/org.wildfly.security.wildfly-elytron-sasl-digest-2.9.4.Final.jar
keycloak-26.8.4/lib/lib/main/org.keycloak.keycloak-ssf-core-26.8.4.jar
keycloak-26.8.4/lib/lib/main/com.microsoft.sqlserver.mssql-jdbc-13.6.2.jre11.jar
keycloak-26.8.4/lib/lib/main/jakarta.transaction.jakarta.transaction-api-2.0.1.jar
keycloak-26.8.4/lib/lib/main/org.hibernate.validator.hibernate-validator-9.1.5.Final.jar
keycloak-26.8.4/lib/lib/main/org.ow2.asm.asm-analysis-9.11.1.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-vertx-3.40.2.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-rest-jackson-3.40.2.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.smallrye-context-propagation-storage-2.3.0.jar
keycloak-26.8.4/lib/lib/main/org.jboss.narayana.jta.narayana-jta-7.3.4.Final.jar
keycloak-26.8.4/lib/lib/main/com.fasterxml.jackson.core.jackson-databind-2.21.8.jar
keycloak-26.8.4/lib/lib/main/io.vertx.vertx-bridge-common-4.5.36.jar
keycloak-26.8.4/lib/lib/main/org.ow2.asm.asm-tree-9.11.1.jar
keycloak-26.8.4/lib/lib/main/org.osgi.org.osgi.util.function-1.0.0.jar
keycloak-26.8.4/lib/lib/main/io.netty.netty-transport-classes-epoll-4.1.140.Final.jar
keycloak-26.8.4/lib/lib/main/io.quarkus.quarkus-netty-3.40.2.jar
keycloak-26.8.4/lib/lib/main/io.smallrye.smallrye-health-api-4.3.0.jar
```
