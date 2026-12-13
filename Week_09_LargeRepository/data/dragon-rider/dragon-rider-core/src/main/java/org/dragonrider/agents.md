# Agent guidance: dragon-rider-core/src/main/java/org/dragonrider

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains production Java sources. Preserve public signatures and package structure unless the task requires an API change. Add behavior-focused regression coverage in the owning module test tree for changed behavior.
Local Java package(s): `org.dragonrider`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `DragonRider.java`, `package-info.java`.

- [audit](audit/agents.md)
- [cache](cache/agents.md)
- [conf](conf/agents.md)
- [core](core/agents.md)
- [exception](exception/agents.md)
- [mapper](mapper/agents.md)
- [property](property/agents.md)
- [security](security/agents.md)
- [store](store/agents.md)
- [strategy](strategy/agents.md)
- [utils](utils/agents.md)
- [web](web/agents.md)
