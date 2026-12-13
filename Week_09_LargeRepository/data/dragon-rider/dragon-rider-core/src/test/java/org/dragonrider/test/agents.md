# Agent guidance: dragon-rider-core/src/test/java/org/dragonrider/test

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
Local Java package(s): `org.dragonrider.test`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `AbstractDragonRiderTest.java`, `AssertDragonRider.java`, `DefinedPermissionSecurityManager.java`, `DragonRider_autocreate_multithreaded_Test.java`, `DragonRiderInitializationTest.java`, `DragonRiderTest.java`, `FeatureTest.java`, `TestConstantsDragonRider.java`.

- [audit](audit/agents.md)
- [cache](cache/agents.md)
- [parser](parser/agents.md)
- [property](property/agents.md)
- [security](security/agents.md)
- [store](store/agents.md)
- [strategy](strategy/agents.md)
- [utils](utils/agents.md)
- [web](web/agents.md)
