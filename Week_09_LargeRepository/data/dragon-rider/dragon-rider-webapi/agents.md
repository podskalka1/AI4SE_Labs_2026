# Agent guidance: dragon-rider-webapi

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Module responsibilities

Direct dependencies declared in pom.xml: `dragon-rider-core`, `jsr311-api`, `swagger-annotations`, `swagger-jaxrs`, `jackson-annotations`, `jsr250-api`, `dragon-rider-utils-json`, `junit`. Review dependency scopes in the POM before introducing imports.
Keep HTTP behavior, parameter validation, response representations, and client-facing resources consistent. Follow this module POM for servlet or JAX-RS versions; avoid mixing APIs from the sibling web modules.
From the dragon-rider root, validate with `mvn -pl dragon-rider-webapi -am -Dmaven.test.skip=false -DskipITs=true test`; check service-dependent test setup before running.

## Editing guidance

Keep files in their existing Maven source, resource, or support layout. Read child guidance for implementation details and update references when moving or renaming files.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `pom.xml`.

- [src](src/agents.md)
