# Agent guidance: dragon-rider-citadel-watch

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

This project provides MBEANs to work upon features through CITADELWATCH.
Direct dependencies declared in pom.xml: `dragon-rider-core`, `spring-context`, `junit`, `dragon-rider-test`, `jcl-over-slf4j`, `logback-classic`, `spring-test`. Review dependency scopes in the POM before introducing imports.
Keep integration-specific behavior within this module and use the core public contracts. Match the library versions and test conventions declared in its POM.
From the dragon-rider root, validate with `mvn -pl dragon-rider-citadel-watch -am -Dmaven.test.skip=false -DskipITs=true test`; check service-dependent test setup before running.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `pom.xml`, `README.md`.

- [src](src/agents.md)
