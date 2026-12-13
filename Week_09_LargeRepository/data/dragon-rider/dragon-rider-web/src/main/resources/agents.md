# Agent guidance: dragon-rider-web/src/main/resources

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

Preserve resource names and classpath locations used by Java code and tests. Update consuming code or fixtures together with format changes; do not introduce local credentials or environment-specific paths.
For XML or schema edits, preserve namespaces and validate against the consuming parser, Spring configuration, or schema tests as appropriate.
Preserve template bindings, URLs, DOM identifiers, and browser behavior used by the web code. Identify bundled vendor files before editing; change application-owned sources and check affected rendered pages.

## Local contents

Files directly in this directory: `dragon-rider.xml`, `dragon-rider-embedded.css`, `dragon-rider-embedded.js`, `dragon-rider-messages.properties`, `dragon-rider-messages_de.properties`, `dragon-rider-messages_en.properties`, `dragon-rider-messages_es.properties`, `dragon-rider-messages_fr.properties`, `dragon-rider-messages_ja.properties`, `dragon-rider-messages_pt_BR.properties`, `dragon-rider-monitoring.html`, `dragon-rider-template.html`, `jetty.xml`.

- [META-INF](META-INF/agents.md)
- [static](static/agents.md)
- [views](views/agents.md)
