# Agent guidance: dragon-rider-rune-ward/src/test/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `applicationContext-dragon-rider-placeholder.xml`, `applicationContext-dragon-rider-rune-ward-test.xml`, `applicationContext-no-annotation.xml`, `dragon-rider-test.xml`, `springctx-dragonridertags-1.xml`, `springctx-dragonridertags-2.xml`, `springctx-dragonridertags-3.xml`.
