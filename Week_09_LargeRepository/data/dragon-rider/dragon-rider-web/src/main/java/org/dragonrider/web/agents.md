# Agent guidance: dragon-rider-web/src/main/java/org/dragonrider/web

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains production Java sources. Preserve public signatures and package structure unless the task requires an API change. Add behavior-focused regression coverage in the owning module test tree for changed behavior.
Local Java package(s): `org.dragonrider.web`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `DragonRiderDispatcherServlet.java`, `DragonRiderServlet.java`, `package-info.java`.

- [bean](bean/agents.md)
- [console](console/agents.md)
- [controller](controller/agents.md)
- [embedded](embedded/agents.md)
- [taglib](taglib/agents.md)
- [thymeleaf](thymeleaf/agents.md)
- [utils](utils/agents.md)
