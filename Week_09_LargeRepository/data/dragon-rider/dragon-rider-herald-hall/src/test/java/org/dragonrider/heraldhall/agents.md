# Agent guidance: dragon-rider-herald-hall/src/test/java/org/dragonrider/heraldhall

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
Local Java package(s): `org.dragonrider.heraldhall`. Keep package declarations aligned with the directory layout.

## Local contents

Files directly in this directory: `AbstractCommandLineTest.java`, `AnsiTerminalTest.java`, `ParserTest.java`, `TestConnected.java`, `TestNotConnected.java`.
