# Agent guidance: dragon-rider-core/src/test/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

This subtree contains tests or test fixtures. Cover observable behavior and failure cases using existing JUnit 4 patterns. Keep fixtures deterministic; inspect service setup before assuming a test can run offline. *IT.java belongs to the integration-test execution.
SQL files define backend schema or fixtures. Preserve dialect-specific syntax and align schema changes with queries, mappings, and database tests.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.

## Local contents

Files directly in this directory: `applicationContext.xml`, `ddl-prefix-data.sql`, `ddl-prefix-schema.sql`, `dragon-rider.xml`, `dragon-rider-parser-all.xml`, `dragon-rider-parser-features.xml`, `dragon-rider-parser-properties.xml`, `ff-invalidstore.sql`, `ff-store.sql`, `logback.xml`, `named-schema-ddl.sql`, `schemanamed-ff-store.sql`, `test-clientFilterStrategy.xml`, `test-expressionFlipStategy-ok.xml`, `test-feature-ko1.xml`, `test-feature-ko2.xml`, `test-feature-ko3.xml`, `test-feature-ko4.xml`, `test-feature-ko5.xml`, `test-feature-ko6.xml`, `test-feature-ko7.xml`, `test-featureXmlParserTest-import-export.xml`, `test-featureXmlParserTest-ko-enablerequired.xml`, `test-featureXmlParserTest-ko-uidrequired.xml`, `test-featureXmlParserTest-ok.xml`, `test-ponderationStrategy-ko.xml`, `test-ponderationStrategy-ok.xml`, `test-property1.xml`, `test-property2.xml`, `test-property3.xml`, `test-property4.xml`, `test-property5.xml`, `test-releaseDateStrategyTest-ok.xml`, `test-serverFilterStrategy.xml`, `test-strategy-officehour.xml`.
