# Agent guidance: dragon-rider-store-sorceress-chronicle/src/main/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

Preserve resource names and classpath locations used by Java code and tests. Update consuming code or fixtures together with format changes; do not introduce local credentials or environment-specific paths.
SQL files define backend schema or fixtures. Preserve dialect-specific syntax and align schema changes with queries, mappings, and database tests.

## Local contents

Files directly in this directory: `ddl-create.-cql.sql`.
