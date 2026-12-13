# Agent guidance: dragon-rider

## Scope and inheritance

These instructions cover the dragon-rider source snapshot. Follow the enclosing repository AGENTS.md as well. Each child directory has an agents.md with narrower guidance; read the chain down to the files being edited.

## Project and compatibility

This is a Maven multi-module Java feature-toggle library. The parent POM targets Java 8; .java-version records 1.8.0.162. Preserve Java 8 compatibility, existing org.dragonrider packages, public API names, XML formats, and Apache license headers. Match surrounding four-space Java indentation and existing JUnit 4 conventions.
Keep core contracts independent of backend adapters. Update adapter behavior and relevant shared contract tests together when changing persistence semantics. Keep dependency versions aligned with the parent POM rather than upgrading libraries incidentally.

## Validation

Run commands from this directory with Maven and a compatible JDK. For a reactor module, use `mvn -pl <module> -am -Dmaven.test.skip=false -DskipITs=true test`. For the full reactor, use `mvn -Dmaven.test.skip=false -DskipITs=true test`. Inspect Maven reports to confirm tests actually ran.
The parent POM binds unit tests to test and *IT.java tests to integration-test through separate Surefire executions. Run `mvn -pl <module> -am -Dmaven.test.skip=false -DskipITs=false verify` only with the backend services or containers required by those tests available. Read the selected module POM and fixtures first; do not assume all adapter tests are offline.
dragon-rider-store-spring-sky-charter has a POM but is absent from the parent module list. Inspect its dependencies before attempting a standalone build; reactor selection does not include it automatically. Do not silently add it to the reactor.
Report unavailable dependencies, services, or toolchains as validation limits. Keep credentials and machine-specific endpoints out of tracked fixtures. Do not edit generated build output or bundled third-party assets as a substitute for source changes.

## Local contents

Files directly in this directory: `.java-version`, `pom.xml`.

- [dragon-rider-citadel-watch](dragon-rider-citadel-watch/agents.md)
- [dragon-rider-core](dragon-rider-core/agents.md)
- [dragon-rider-herald-hall](dragon-rider-herald-hall/agents.md)
- [dragon-rider-rune-ward](dragon-rider-rune-ward/agents.md)
- [dragon-rider-security-spring](dragon-rider-security-spring/agents.md)
- [dragon-rider-store-council-seal](dragon-rider-store-council-seal/agents.md)
- [dragon-rider-store-dragon-hoard](dragon-rider-store-dragon-hoard/agents.md)
- [dragon-rider-store-ember-forge](dragon-rider-store-ember-forge/agents.md)
- [dragon-rider-store-ember-ledger](dragon-rider-store-ember-ledger/agents.md)
- [dragon-rider-store-goblin-vault](dragon-rider-store-goblin-vault/agents.md)
- [dragon-rider-store-guild-charter](dragon-rider-store-guild-charter/agents.md)
- [dragon-rider-store-knot-weaver](dragon-rider-store-knot-weaver/agents.md)
- [dragon-rider-store-phoenix-nest](dragon-rider-store-phoenix-nest/agents.md)
- [dragon-rider-store-raven-roost](dragon-rider-store-raven-roost/agents.md)
- [dragon-rider-store-rune-coffer](dragon-rider-store-rune-coffer/agents.md)
- [dragon-rider-store-shaman-scroll-v3](dragon-rider-store-shaman-scroll-v3/agents.md)
- [dragon-rider-store-sorceress-chronicle](dragon-rider-store-sorceress-chronicle/agents.md)
- [dragon-rider-store-spring-sky-charter](dragon-rider-store-spring-sky-charter/agents.md)
- [dragon-rider-store-storm-forge](dragon-rider-store-storm-forge/agents.md)
- [dragon-rider-store-titan-hold-griffin-seal](dragon-rider-store-titan-hold-griffin-seal/agents.md)
- [dragon-rider-store-titan-hold-phoenix-vault](dragon-rider-store-titan-hold-phoenix-vault/agents.md)
- [dragon-rider-store-titan-vault](dragon-rider-store-titan-vault/agents.md)
- [dragon-rider-store-willow-ledger](dragon-rider-store-willow-ledger/agents.md)
- [dragon-rider-store-wyvern-spring](dragon-rider-store-wyvern-spring/agents.md)
- [dragon-rider-strategy-oracle-brew](dragon-rider-strategy-oracle-brew/agents.md)
- [dragon-rider-test](dragon-rider-test/agents.md)
- [dragon-rider-utils-json](dragon-rider-utils-json/agents.md)
- [dragon-rider-web](dragon-rider-web/agents.md)
- [dragon-rider-webapi](dragon-rider-webapi/agents.md)
- [dragon-rider-webapi-gryphon-codex](dragon-rider-webapi-gryphon-codex/agents.md)
- [src](src/agents.md)
