---
type: Procedure
title: Assess and harvest oca tubers
description: Late-season harvest decisions without a universal calendar or post-frost delay.
status: draft
sources:
- id: go-oca
  title: Garden Organic — Oca growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-oca
- id: cultivariable-oca
  title: Cultivariable — Oca (Oxalis tuberosa), growing guide
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-oca/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: short-days
    kind: descriptive
    statement: Oca forms tubers as days shorten.
    applicability:
      conditions: Seasonal mechanism in the UK guide; no universal threshold or cultivar-neutral date.
    evidence:
    - source_id: go-oca
      relation: supports
      locator: How to sow oca, first paragraph
  - id: cold
    kind: recommendation
    statement: Balance allowing foliage to die back with the risk of tuber damage in very cold soil.
    applicability:
      conditions: UK outdoor harvest decision; soil freezing can preclude waiting for complete dieback.
    evidence:
    - source_id: go-oca
      relation: supports
      locator: Harvesting and use, first paragraph
  - id: delay
    kind: descriptive
    statement: Cultivariable does not consistently find a worthwhile benefit from delaying harvest after
      frost kills the foliage.
    applicability:
      conditions: Author’s Pacific Northwest experience; not a controlled global trial.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Harvest, frost-relative timing discussion
  relations:
  - predicate: applies_to
    target: /crops/oca.md
---

# Assess and harvest oca tubers

Retain [oca](../crops/oca.md) cultivar, planting date and recent weather records. Have a suitable digging tool, labeled trays and a local food or planting-stock postharvest plan. Use the [growing route](plant-care-oca-maritime.md) to review the actual crop history.

<a id="short-days"></a>
Oca forms tubers as days shorten.[^go-oca]

<a id="cold"></a>
Balance allowing foliage to die back with the risk of tuber damage in very cold soil.[^go-oca]

<a id="delay"></a>
Cultivariable does not consistently find a worthwhile benefit from delaying harvest after frost kills the foliage.[^cultivariable-oca]

This initial branch follows temperate-maritime guidance. The [INIA Andean route](harvest-oca-andes.md) advises against waiting for fully dry stems because of local weevil risk; do not merge those readiness rules.

## Harvest and assess

Editorial physical sequence: inspect a sample plant, loosen soil around and beneath its tuber-bearing area, lift gently, and search the loosened soil for detached tubers. Keep digging tools away from exposed tubers and avoid pulling solely by the stems. Record tuber size, damage, foliage state and frost history before deciding whether to harvest the remainder. These practical handling steps are editorial implementation of the sources' lifting/digging guidance.

Small tubers do not by themselves prove poor stock or disease. Compare the short-day growing opportunity, early frost and harvest timing first. If damaging soil cold is imminent, waiting for a larger yield may sacrifice the existing crop; no fixed post-frost waiting period is prescribed here. Do not interpret a source's calendar month as transferable across hemispheres or climates.

Separate damaged or decaying material for assessment and retain cultivar/batch labels. This procedure does not supply a storage duration, preservation process or food preparation method. Resolve those tasks for the intended use before holding or consuming the harvest. No nutritional or medical benefit is inferred from tuber appearance.

[Source conflict and inspection scope](../sources/oca-research.md).


[^go-oca]: [Garden Organic — Oca growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-oca).
[^cultivariable-oca]: [Cultivariable — Oca (Oxalis tuberosa), growing guide](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-oca/).
