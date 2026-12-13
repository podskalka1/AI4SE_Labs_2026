# Agent guidance: dragon-rider-store-spring-sky-charter

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

Direct dependencies declared in pom.xml: `dragon-rider-spring-boot-starter`, `dragon-rider-utils-json`, `spring-cloud-config-server`, `junit`, `commons-logging`, `dragon-rider-test`, `jcl-over-slf4j`, `logback-classic`, `spring-test`. Review dependency scopes in the POM before introducing imports.
Preserve the core store contracts, exception behavior, serialization, and resource lifecycle in this backend adapter. Check existing test setup for its service requirements; reuse shared tests from dragon-rider-test where applicable.
This module is outside the root reactor. Inspect its parent and dependency availability before using `mvn -f dragon-rider-store-spring-sky-charter/pom.xml -Dmaven.test.skip=false -DskipITs=true test` from the dragon-rider root.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `.springBeans`, `pom.xml`.

- [src](src/agents.md)
