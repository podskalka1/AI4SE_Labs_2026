# Agent guidance: dragon-rider-store-willow-ledger/src/test/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
SQL files define backend schema or fixtures. Preserve dialect-specific syntax and align schema changes with queries, mappings, and database tests.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `applicationContext-jdbc-test.xml`, `ddl-prefix-data.sql`, `ddl-prefix-schema.sql`, `ff-store.sql`, `schemanamed-ff-store.sql`.
