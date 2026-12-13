# Agent guidance: dragon-rider-core

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

Direct dependencies declared in pom.xml: `junit`, `hsqldb`, `commons-dbcp`, `mockito-all`, `spring-jdbc`, `jackson-databind`. Review dependency scopes in the POM before introducing imports.
This module owns the public API and common contracts. Trace callers across adapter and web modules before changing interfaces, defaults, feature evaluation, property conversion, or audit behavior.
From the dragon-rider root, validate with `mvn -pl dragon-rider-core -am -Dmaven.test.skip=false -DskipITs=true test`; check service-dependent test setup before running.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `.gitignore`, `pom.xml`.

- [src](src/agents.md)
