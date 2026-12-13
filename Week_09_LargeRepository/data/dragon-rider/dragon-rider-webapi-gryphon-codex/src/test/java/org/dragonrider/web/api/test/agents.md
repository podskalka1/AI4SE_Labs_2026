# Agent guidance: dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
Local Java package(s): `org.dragonrider.web.api.test`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `ApiKeyBeanTest.java`, `Base64EncodingTest.java`, `JacksonMarshallingTest.java`, `SampleDragonRiderJersey2Application.java`.

- [embedded](embedded/agents.md)
- [filter](filter/agents.md)
- [it](it/agents.md)
