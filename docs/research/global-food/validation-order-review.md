# Validation order review

Codex, 2027-01-01; working tree after `d7235c7`. Workflow review only; no crop assertions, schemas, registry status, historical reviews or evidence snapshots changed.

The preceding rampion work repaired an ASCII fragment pointing to an accented Québec heading. Inspection confirmed that the existing bundle checker already checks ordinary heading fragments and explicit HTML anchors. A temporary minimal bundle reproduced rejection of the absent ASCII fragment, acceptance after adding the explicit anchor, and acceptance of the percent-encoded accented heading fragment. No checker defect was reproduced. The previous concurrent edit/check sequence cannot establish exactly which file version that run inspected.

The [build-crop-knowledge skill](../../../.agents/skills/build-crop-knowledge/SKILL.md) now requires completed edits and generation before final checks and standalone copying, settled inputs throughout checks, and a rerun when a correction overlaps validation. Independent read-only checks may still run together. This follows from the checker's sequential file reads; it introduces no new schema, tooling or approval gate.

## Validation and limits

The focused three-case experiment passed. Repository and independent temporary-copy structural checks passed: **3236 documents, 10370 claims, 19938 local references**. Eight route-map records and snapshots passed unchanged. The relative skill link resolves; `git diff --check` passed. The new skill paragraph contains no links or metadata changes.

Research, source fidelity and gardener task usefulness were not rescored: this is a workflow clarification, not fresh crop research. No new horticultural source was inspected and no global route was completed. Full OKF/PROV conformance, browser fragment rendering and field outcomes were not tested. Existing historical reviews remain intact.
