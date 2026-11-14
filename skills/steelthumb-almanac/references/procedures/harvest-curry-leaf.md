---
type: Procedure
title: Harvest curry leaves for fresh use
description: Field timing context and explicitly editorial small-scale leaf picking.
status: draft
sources:
- id: tnau-curry2016
  title: Tamil Nadu Agricultural University — Curry leaf, English; updated January 2016
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_curry%20leaf.html
- id: ifas-curry2026
  title: 'Ralph Mitchell, UF/IFAS Charlotte County — The reasoning for the seasoning: curry leaf; 2026-07-13'
  resource: https://blogs.ifas.ufl.edu/charlotteco/2026/07/13/the-reasoning-for-the-seasoning-curry-leaf/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: field
    kind: recommendation
    statement: TNAU places the first curry-leaf harvest ten to twelve months after field planting.
    applicability:
      conditions: TNAU field route; not seed age or indoor production.
    evidence:
    - source_id: tnau-curry2016
      relation: supports
      locator: Inter cultivation, final sentence
    quantity:
      property: time_from_field_planting_to_first_harvest
      unit: months
      min: 10
      max: 12
      basis: TNAU one-year-old nursery stock field route; no container transfer.
  - id: fresh
    kind: descriptive
    statement: The UF/IFAS Charlotte County account favours fresh curry leaves over dried leaves for aroma.
    applicability:
      conditions: Ralph Mitchell 2026 extension account; qualitative culinary preference, not a comparative
        sensory trial.
    evidence:
    - source_id: ifas-curry2026
      relation: supports
      locator: Paragraph discussing fruit and leaf use
  relations:
  - predicate: applies_to
    target: /crops/curry-leaf.md
---

# Harvest curry leaves for fresh use

Use botanically labeled [curry-leaf tree](../crops/curry-leaf.md) with healthy suitable foliage.

<a id="field"></a>
TNAU places the first curry-leaf harvest ten to twelve months after field planting.[^tnau-curry2016]

<a id="fresh"></a>
The UF/IFAS Charlotte County account favours fresh curry leaves over dried leaves for aroma.[^ifas-curry2026]

Editorial physical picking: snip or pinch a selected leafy portion cleanly and separate leaflets for the intended recipe. Start with a small picking that leaves substantial foliage, record the amount, and inspect regrowth before repeating. The inspected sources do not supply a validated removed fraction, retained branch height or commercial harvest cut; this is a disclosed home-use implementation, not a complete field harvesting specification.

The field interval does not determine readiness for a newly purchased small pot. Obtain plant-specific advice and defer substantial harvest when growth is weak. Use [field](establish-curry-leaf-tamil-nadu.md) or [protected-care](tend-curry-leaf-under-cover.md) checks when recovery is poor. Berry/seed consumption, preservation, medicinal use and comparative yield are outside this task. [Sources](../sources/curry-leaf-research.md).


[^tnau-curry2016]: [Tamil Nadu Agricultural University — Curry leaf, English; updated January 2016](https://agritech.tnau.ac.in/horticulture/horti_vegetables_curry%20leaf.html).
[^ifas-curry2026]: [Ralph Mitchell, UF/IFAS Charlotte County — The reasoning for the seasoning: curry leaf; 2026-07-13](https://blogs.ifas.ufl.edu/charlotteco/2026/07/13/the-reasoning-for-the-seasoning-curry-leaf/).
