# Agent guidance: dragon-rider-core/src/main/java/org/dragonrider/audit/repository

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains production Java sources. Preserve public signatures and package structure unless the task requires an API change. Add behavior-focused regression coverage in the owning module test tree for changed behavior.
Local Java package(s): `org.dragonrider.audit.repository`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `AbstractEventRepository.java`, `EventRepository.java`, `InMemoryEventRepository.java`, `package-info.java`, `SettlementLedger.java`.
