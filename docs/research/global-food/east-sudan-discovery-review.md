# East Sudan inventory reconciliation

Codex author review, 2026-12-31, working tree after `e5791da`. Previous turn was **progress**; clean worktree verified. This pass addresses the global objective's requirement to reconcile candidate breadth against regional inventories. It does not turn inventory membership into a cultivation or food-use recommendation.

## Source and inspection

Source ID: `east-sudan-fps-2025`. [Food Plants of East Sudan, version 1, February 2025](https://www.accessagriculture.org/sites/default/files/2026-01/Food%20Plants%20of%20East%20Sudan_English.pdf), Food Plant Solutions/Food Plants International, associated with WHH's eastern Sudan project. Read the preface, publication metadata and species-entry headings in the original 57-page PDF. Read the newly identified candidates' use/cultivation passages for research triage only. The source is an indicative selection, not an exhaustive national inventory or record of every community's foods.

The [crosswalk](east-sudan-discovery.csv) records all **34 identifiable species-entry headings**, with PDF and printed page locators. The numbered but otherwise blank PDF page 20 was rendered and visually checked; it was not filled with an invented entry. Continuation pages are not additional taxa. Nutrient tables, comparisons, medical statements and generalized preparation advice are not adopted. No source images or substantial text are redistributed.

## Registry decisions

The crosswalk has **24 existing-target mappings, 3 purpose reviews and 7 new candidates**. Mapping means research ownership, not completed identity verification or suitability. Source taxon strings are retained as printed; nomenclatural normalization requires its own inspected evidence.

Seven candidates were absent both by registry ID/name search and a scientific-name search across crop hubs. They are now queued with no invented profile or route-review link. The added Capsicum target was detected during reconciliation after the initial six-candidate scan; it is not merged into another pepper species merely because vernacular names overlap. All candidates remain globally unassessed.

Purpose reviews:

- The existing lupin hub needs explicit low-alkaloid stock and preparation evidence before any regional food route can be inherited.
- The okra profile does not automatically cover its leaf-purpose placement in this inventory.
- The broad winter-squash hub is the provisional research owner for the source's leaf-purpose squash entry. Existing mature-fruit procedures and the separate pumpkin hub do not validate leaf harvest or preparation.

The new dryland tree/shrub candidates need propagation, mature-space, water, harvest and actual home-growing feasibility evidence. The new cucurbit candidates need independent identity and food-part/processing review before any food instructions. Generic cucumber or ivy-gourd recipes cannot fill those gaps. These are research questions, not allegations that an unexamined plant is unsuitable.

## Research sequence

1. Begin with `grewia-tenax`: recover regional propagation and fruit-use sources, establish identity, and author one practical supported route under the existing build-crop-knowledge rubric.
2. Follow with the remaining dryland fruit candidates, preserving species and food-part differences.
3. Resolve the three existing-purpose gaps and the new pepper identity/seed-lot route.
4. Investigate the two cucurbits' cultivation and processing feasibility before writing recommendations; keep unresolved or unsupported uses explicit.
5. Reconcile another regional inventory next. This guide cannot close Sudan, northeast Africa, or the global candidate list.

## Validation meaning

`check_regional_discovery.py` checks columns, nonempty locators, duplicate source entries, target joins and mapping-state vocabulary. It does not parse the PDF, verify botanical identity, assess edible parts, score routes or prove an inventory exhaustive. The 34-entry count comes from manual source inspection, not a target count imposed by the checker. No OKF schema or installable concept was changed in this pass.

Cultivation rubric: **not assessed for new candidates**; no growing route was authored. Discovery quality gate: original artifact inspected, explicit locators, join decisions and missing evidence recorded. No numeric crop-rubric score is inferred from inventory presence.

Checks completed: registry generation/validation passed (**506 candidates, 487 linked profiles, 22 system queues**); discovery checker passed (**34 joins: 24 existing, 7 new, 3 purpose-review**); CLI help and `git diff --check` passed. Reviewed all seven new records for queued/unassessed state and blank profile/review links. Confirmed the three purpose gaps appear in their existing targets' next actions. Relative review/crosswalk links resolve. Bundle structure was not rerun because installable content is unchanged; latest bundle checks remain those of the preceding content increment.
