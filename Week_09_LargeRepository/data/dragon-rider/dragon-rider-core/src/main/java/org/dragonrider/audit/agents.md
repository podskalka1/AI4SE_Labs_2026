# Agent guidance: dragon-rider-core/src/main/java/org/dragonrider/audit

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains production Java sources. Preserve public signatures and package structure unless the task requires an API change. Add behavior-focused regression coverage in the owning module test tree for changed behavior.
Local Java package(s): `org.dragonrider.audit`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `Event.java`, `EventBuilder.java`, `EventConstants.java`, `EventPublisher.java`, `EventQueryDefinition.java`, `EventRejectedExecutionHandler.java`, `EventSeries.java`, `EventWorker.java`, `MutableHitCount.java`, `package-info.java`, `PublisherThreadFactory.java`.

- [chart](chart/agents.md)
- [proxy](proxy/agents.md)
- [repository](repository/agents.md)
