# Agent guidance: dragon-rider-web/src/main/resources/views

## Scope and inheritance

Read [parent guidance](../agents.md) first. This file adds instructions for this directory and its descendants; read child guidance before editing there. Repository-wide instructions still apply.

## Editing guidance

Preserve resource names and classpath locations used by Java code and tests. Update consuming code or fixtures together with format changes; do not introduce local credentials or environment-specific paths.
Preserve template bindings, URLs, DOM identifiers, and browser behavior used by the web code. Identify bundled vendor files before editing; change application-owned sources and check affected rendered pages.

## Local contents

Files directly in this directory: `view-404.html`, `view-audit.html`, `view-features.html`, `view-featureUsage.html`, `view-header.html`, `view-home.html`, `view-infos.html`, `view-messages.html`, `view-modal-features.html`, `view-modal-home.html`, `view-modal-properties.html`, `view-navbar.html`, `view-properties.html`, `view-settings.html`, `view-timeSeries.html`.
