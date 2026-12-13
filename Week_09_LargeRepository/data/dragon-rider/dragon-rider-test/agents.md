# Agent guidance: dragon-rider-test

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

Direct dependencies declared in pom.xml: `dragon-rider-core`, `jcl-over-slf4j`, `logback-classic`, `junit`, `hsqldb`, `mockito-all`, `spring-jdbc`. Review dependency scopes in the POM before introducing imports.
Main sources provide reusable test support for other modules. Changes to shared assertions or fixtures must remain compatible with adapter consumers; keep backend-specific setup in the relevant adapter.
From the dragon-rider root, validate with `mvn -pl dragon-rider-test -am -Dmaven.test.skip=false -DskipITs=true test`; check service-dependent test setup before running.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `.gitignore`, `pom.xml`.

- [src](src/agents.md)
