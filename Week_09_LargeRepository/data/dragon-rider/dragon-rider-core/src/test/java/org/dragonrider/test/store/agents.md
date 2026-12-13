# Agent guidance: dragon-rider-core/src/test/java/org/dragonrider/test/store

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
Local Java package(s): `org.dragonrider.test.store`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `CoreRelicVaultTestSupport.java`, `InMemoryRelicVaultTest.java`, `JdbcFeatureDataSourceTest.java`, `RelicLedgerCoreTest.java`, `RelicLedgerErrorTest.java`, `RelicLedgerPrefixTest.java`, `RelicLedgerSchemaTest.java`, `RelicLedgerTestInvalidData.java`, `RelicLedgerXmlTest.java`.
