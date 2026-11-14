# Bundle navigation audit

Codex, 2026-09-29, uncommitted working tree. Previous goal turn: progress (enoki collection). Audit scope is navigation across the current bundle, not research content or global completeness.

## Baseline and change

Before repair, 73 concept files lacked any direct index link. Examples included grain-maize drying, water-spinach sources, maize Indian Flour and several establishment/harvest procedures. Later append-only entries also appeared under the Sources heading despite being crops or procedures. The prior structural checker accepted this because valid local links alone do not prove exhaustive, type-correct navigation.

Rebuilt the catalog from all 1776 concept documents: 307 Crop, 107 Cultivar, 863 Procedure, 18 GrowingSystem, 4 MeasurementMethod, 155 Guide and 322 Source. Each has one canonical entry in its declared type section. Existing concept content, crop task navigation, research statuses and index frontmatter are retained. Old index-only grouped summaries are replaced by source-page titles/descriptions; readers follow crop hubs for maintained task routes.

Added `scripts/bundle_index.py`: default read-only comparison, explicit `--write`, alternate bundle path, stable sorting, path quoting, and failure for missing metadata or an unrecognized type. Frontmatter is preserved verbatim. No authoring skill, evidence schema or research score was changed. The script does not infer scientific or regional coverage from a file count.

## Validation

Repository and standalone-copy index checks PASS: 1776 concepts across seven types. Both structural bundle checks PASS: 1777 documents, 5840 claims and 11938 local references. Inventory PASS: 456 candidates, 307 profiles and 22 system queues. Behavioral fixtures verify metadata retention, Markdown/path escaping, idempotence, added-concept detection and unknown-type rejection. `git diff --check` PASS. Full OKF/PROV conformance, citation fidelity and reader usability beyond catalog organization are not established by this audit.
