# Agent guidance: dragon-rider-test/src/main/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

Preserve resource names and classpath locations used by Java code and tests. Update consuming code or fixtures together with format changes; do not introduce local credentials or environment-specific paths.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `logback.xml`, `logback-test.xml`, `test-dragon-rider-features.xml`.
