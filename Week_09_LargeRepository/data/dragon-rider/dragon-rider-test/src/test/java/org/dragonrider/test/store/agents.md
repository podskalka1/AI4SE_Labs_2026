# Agent guidance: dragon-rider-test/src/test/java/org/dragonrider/test/store

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
Local Java package(s): `org.dragonrider.test.store`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `AbstractCacheManagerTest.java`, `InMemoryEventStoreTest.java`, `InMemoryFeatureCache.java`, `InMemoryPropertyStoreTest.java`, `InMemoryRelicVaultTest.java`, `MockPropertyStore.java`, `MockRelicVault.java`.
