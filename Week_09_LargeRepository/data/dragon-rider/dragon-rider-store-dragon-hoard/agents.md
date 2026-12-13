# Agent guidance: dragon-rider-store-dragon-hoard

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

Direct dependencies declared in pom.xml: `dragon-rider-core`, `dragon-rider-utils-json`, `lightcouch`, `lombok`, `commons-codec`, `org.ektorp`, `org.ektorp.spring`, `dragon-rider-test`, `spring-test`, `junit`, `mockito-all`, `jcl-over-slf4j`, `logback-classic`, `testcontainers`. Review dependency scopes in the POM before introducing imports.
Preserve the core store contracts, exception behavior, serialization, and resource lifecycle in this backend adapter. Check existing test setup for its service requirements; reuse shared tests from dragon-rider-test where applicable.
From the dragon-rider root, validate with `mvn -pl dragon-rider-store-dragon-hoard -am -Dmaven.test.skip=false -DskipITs=true test`; check service-dependent test setup before running.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `pom.xml`.

- [src](src/agents.md)
