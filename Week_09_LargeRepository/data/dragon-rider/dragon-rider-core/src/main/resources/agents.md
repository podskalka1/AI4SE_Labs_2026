# Agent guidance: dragon-rider-core/src/main/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

Preserve resource names and classpath locations used by Java code and tests. Update consuming code or fixtures together with format changes; do not introduce local credentials or environment-specific paths.
SQL files define backend schema or fixtures. Preserve dialect-specific syntax and align schema changes with queries, mappings, and database tests.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `dragon-rider-1.2.0.xsd`, `dragon-rider-1.3.0.xsd`, `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd`, `schema-ddl.sql`, `schema-ddl-db2.sql`, `schema-drop.sql`.
