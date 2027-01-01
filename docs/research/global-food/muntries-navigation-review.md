# Muntries navigation reconciliation and skill feedback

Codex, 2027-01-01; working tree after `0f65636`. Previous turn made progress on contextual layouts. This pass searches all ten muntries concepts and reads their relevant current gap/navigation text, then compares it with the maintained planting, layout and harvest tasks. It is not a fresh horticultural source review or full collection rubric assessment.

## Findings and repairs

- The [ground-planting task](../../../skills/steelthumb-almanac/references/procedures/plant-muntries-ground.md) still said physical fruit collection lacked evidence. Replaced that stale statement with the existing hand-harvest task, retaining local readiness and storage limitations.
- The [main source record](../../../skills/steelthumb-almanac/references/sources/muntries-research.md) still described spacing only as missing. Linked the contextual layout examples and retained local transfer, root handling, seasonal and management gaps.
- Propagation, pollination, root-handling and measured postharvest gaps remain open. Existing task links were inspected; no missing parameter was invented or transferred from an unrelated route.

## Current decision coverage

| Decision | Current owner / evidence state | Remaining work |
| --- | --- | --- |
| Identity and stock | [Crop](../../../skills/steelthumb-almanac/references/crops/muntries.md) | Actual clone/provenance inputs |
| Cuttings | [Preparation](../../../skills/steelthumb-almanac/references/procedures/prepare-muntries-cuttings.md) and [trial interpretation](../../../skills/steelthumb-almanac/references/guides/muntries-propagation-evidence.md) | Complete rooting/hardening and seed route |
| Planting | Ground-planting task above | Nursery root handling, season and local establishment inputs |
| Layout | [Irrigated-trellis examples](../../../skills/steelthumb-almanac/references/guides/muntries-irrigated-layout.md) | Stock/site/access transfer; other systems |
| Training | [Trellis task](../../../skills/steelthumb-almanac/references/procedures/train-muntries-trellis.md) | Structure, loads and detailed pruning |
| Fruit set | [Pollination guide](../../../skills/steelthumb-almanac/references/guides/muntries-pollination.md) | Compatible donor plan and local observations |
| Collection | [Hand harvest](../../../skills/steelthumb-almanac/references/procedures/harvest-muntries.md) | Selection-specific readiness and detachment details |
| Handling / storage | Explicitly unresolved in source and task | Measured handling, storage and preservation endpoints |

This table is navigation, not a suitability matrix, efficacy score or route completion claim. All broader climate/system coverage remains unassessed.

## Skill feedback applied

Updated [build-crop-knowledge](../../../.agents/skills/build-crop-knowledge/SKILL.md) and its [authoring reference](../../../.agents/skills/build-crop-knowledge/references/authoring.md#reconcile-existing-gaps-after-an-extension). The observed failure was a stale absence claim in a sibling task after adding its new owner. The new instruction requires searching related current gap text, matching repairs to the actual supported scope, preserving partial gaps and retaining historical review snapshots. It explicitly separates navigation repair from source, rubric and outcome review. No new approval gate, ontology field or validation script was introduced.

The existing research instructions remain applicable. Their source-inspection and honest-gap requirements did not need replacement; this adds a concrete maintenance step demonstrated by the repair above.

## Validation scope

All ten concept paths are included in the link scan. The two edited concept frontmatters, including claim statements, quantities and evidence, must remain identical to the parent revision. Historical reviews, registry status and route-map snapshots remain unchanged. Research and usefulness rubric dimensions are NR for this navigation-only pass; no new /100 score is claimed.

Repository and independent standalone-copy checks passed: **3223 documents, 10334 claims, 19862 local references**. All 60 local file links across the ten concepts and this review resolve. Both edited concept frontmatters compare equal to the parent revision; the new skill section and its link resolve. Registry regeneration passed with 551 candidates, 539 profiles and 22 system queues, without changing the registry or generated target view. All eight route-map records/snapshots and `git diff --check` passed. No source-fidelity, new rubric score, full conformance or global completion claim follows from these checks.
