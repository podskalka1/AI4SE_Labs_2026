# Agent guidance: dragon-rider-core/src/main/java/org/dragonrider/cache

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains production Java sources. Preserve public signatures and package structure unless the task requires an API change. Add behavior-focused regression coverage in the owning module test tree for changed behavior.
Local Java package(s): `org.dragonrider.cache`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `DRAGONRIDERCacheManager.java`, `DragonRiderCacheProxy.java`, `InMemoryCacheEntry.java`, `InMemoryCacheManager.java`, `package-info.java`, `Store2CachePollingScheduler.java`, `Store2CachePollingWorker.java`.
