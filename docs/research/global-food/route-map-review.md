# Global route-navigation tooling review

Codex contributor review, 2027-01-01, working tree after `52c7db8`. The previous turn made progress on Swedish Como dill. This increment addresses the ability to find and maintain scoped regional/system evidence across the growing corpus; it adds no horticultural assertions or completeness status.

## Finding and change

The authoritative registry has 545 candidate names/purposes and 533 linked profiles. The coverage file defines climate, region/cultural and system queues, but previously no validated join connected those queues to individual scoped reviews. Crop-level status and one latest-review pointer cannot identify every route or distinguish a partial environment task from an end-to-end growing method.

Added the [mapping contract](route-evidence.md), [editable map](route-evidence.yaml), [generated navigation](route-evidence-map.md), [validator/renderer](../../../scripts/route_evidence_map.py) and [tests](../../../scripts/test_route_evidence_map.py). The map uses existing target/axis IDs and review-owned assessment. It does not introduce new OKF fields, change target statuses, or duplicate their next-action inventory.

Two pilot mappings were manually reconciled with current review scope and selected concept identities/links: pea indoor environment and Swedish Como ground guidance. The map records the six-claim boundary of each review and names unestablished decisions. Fourteen selected concepts and two reviews have byte snapshots. These file lists include dependencies, not blanket re-certification of their claims. No fresh horticultural passage review is claimed for unchanged dependency files. Source fidelity remains the responsibility of the linked reviews.

Pea's general indoor setting is tagged with controlled light/substrate tray and controlled indoor environment; no source-office geography is assigned. Como has an outdoor-ground and Nordic source-context tag but no inferred outdoor climate. Its scope explicitly excludes all-Sweden validation and whole-Nordic cultural representation. This pilot does not exhaust existing mapped opportunities: 543 candidate names/purposes currently have no map record, which does not mean they lack knowledge.

## Validation and limitations

Twelve unit tests passed. They cover stale review/concept snapshots; unknown targets and each context axis; duplicate records/concepts; empty required joins; absolute/traversal/wrong-area paths; symlink escape; invalid date/digest; forbidden completion-status fields; empty-map interpretation; and stale generated-output detection/regeneration. The renderer preserves partial-scope warnings, explicit unassigned context, zero mapping counts and table escaping.

The real map validates and its generated output matches. Target queries checked a mapped pea target and an unmapped cassava target. Registry validation passes unchanged: 545 candidates, 533 profiles, 22 system queues. Local links in the new mapping documents, generated map and modified skill reference resolve. `git diff --check` passed. No bundle concepts changed, so the prior bundle checks are not rerun or presented as a fresh conformance audit for this tooling-only increment.

Hashes detect local byte changes, not evidence truth, remote changes or complete transitive dependency coverage. The script deliberately cannot refresh them automatically. Manual context assignment and review quality remain essential; valid joins do not certify accurate mapping. No suitability percentage, global completion label or field outcome is produced. Existing research reviews remain the assessment owners.

## Skill reflection and next work

Extended the build-crop-knowledge research reference with the review-backed mapping workflow. Its earlier batch guidance already preserved scoped decisions; the concrete gap at corpus scale was discoverability and stale-reference detection without a second crop-status inventory. The new paragraph links the project convention, requires manual scope inspection, rejects country-to-climate inference, and separates hashes/navigation from fidelity.

Next backfill existing reviews after inspecting each actual route, then use substantive missing decisions to prioritize research while continuing regional crop discovery. Completing map coverage would not complete the original global food-almanac objective. All global coverage states remain unassessed.

Follow-up: [water-system mapping and CISH evidence review](water-route-map-review.md) adds three scoped lettuce mappings and records why a newly retrieved dilution reference does not complete the aeroponic recipe.
