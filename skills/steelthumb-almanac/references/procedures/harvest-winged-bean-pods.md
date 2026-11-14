---
type: Procedure
title: Harvest young winged-bean pods
description: Young-pod picking with mature seeds and roots kept as separate food tasks.
status: draft
sources:
- id: uf-wing
  title: UF/IFAS Gardening Solutions — Winged Bean, undated
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/winged-bean/
- id: bc-urizun
  title: Baker Creek — Winged Bean Seeds, Urizun Japanese, product AB125
  resource: https://www.rareseeds.com/bean-winged-urizun-japanese
- id: jircas-urizun
  title: JIRCAS — Winged bean cultivar Urizun, undated cultivar record
  resource: https://www.jircas.go.jp/ja/patent/plant/urizun
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: UF/IFAS recommends picking pods 2–4 inches long for snap-bean-style preparation.
    applicability:
      conditions: Young-pod route; cultivar and tenderness still matter.
    evidence:
    - source_id: uf-wing
      relation: supports
      locator: Pod harvest paragraph
    quantity:
      property: young_pod_length
      unit: in
      min: 2
      max: 4
      basis: Source harvest length, not mature pod length.
  - id: tender
    kind: recommendation
    statement: Select young, tender pods; older pods become fibrous.
    applicability:
      conditions: Urizun supplier description; stage adopted, conflicting calendar interval withheld.
    evidence:
    - source_id: bc-urizun
      relation: supports
      locator: FAQ, When should I harvest
  - id: urizun-stage
    kind: recommendation
    statement: JIRCAS gives young Urizun pods about 10–13 cm long, roughly 13 days after flowering, as
      the harvest stage.
    applicability:
      conditions: Original Japanese cultivar description; developmental stage controls picking.
    evidence:
    - source_id: jircas-urizun
      relation: supports
      locator: Characteristics, young pods bullet
    quantity:
      property: urizun_young_pod_length
      unit: cm
      min: 10
      max: 13
      basis: Young-pod harvest, not mature seed harvest.
  relations:
  - predicate: applies_to
    target: /crops/winged-bean.md
---

# Harvest young winged-bean pods

Inspect developing pods repeatedly and have a clean collection container ready. Choose by developmental stage rather than a promised date from sowing.

<a id="stage"></a>
UF/IFAS recommends picking pods 2–4 inches long for snap-bean-style preparation.[^uf-wing]

<a id="tender"></a>
Select young, tender pods; older pods become fibrous.[^bc-urizun]

Editorial sequence: identify ready pods, detach without pulling down the vine/support, keep damaged pods separate for assessment and revisit smaller pods later. Record cultivar, pod size and texture when evaluating whether the source length range suits the actual crop.

This task ends at pod collection. Full washing, cooking, cooling and preservation remain separate research needs; no shelf life or raw-food protocol is established. Dry brown pods are not the young-pod product. Mature seed cooking and root identification/harvest/preparation need specific evidence rather than an unrestricted claim that every part is edible. [Crop](../crops/winged-bean.md) · [Care](care-for-winged-bean.md).


[^uf-wing]: [UF/IFAS Gardening Solutions — Winged Bean, undated](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/winged-bean/).
[^bc-urizun]: [Baker Creek — Winged Bean Seeds, Urizun Japanese, product AB125](https://www.rareseeds.com/bean-winged-urizun-japanese).

[^jircas-urizun]: [JIRCAS — Winged bean cultivar Urizun, undated cultivar record](https://www.jircas.go.jp/ja/patent/plant/urizun).

## Japanese cultivar branch

This branch differs from the Florida length range above. Keep cultivar identity and local observations when choosing which description applies; do not average the ranges. It also differs slightly from the 1993 breeder report's approximate timing, which is retained in [Japanese source notes](../sources/winged-bean-japan-research.md).
<a id="urizun-stage"></a>
JIRCAS gives young Urizun pods about 10–13 cm long, roughly 13 days after flowering, as the harvest stage.[^jircas-urizun]
