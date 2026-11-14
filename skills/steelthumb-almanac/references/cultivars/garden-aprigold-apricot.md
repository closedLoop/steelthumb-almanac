---
type: Cultivar
title: Garden Aprigold apricot
description: Named compact apricot selection with UK container guidance.
status: draft
sources:
- id: rhs-aprigold
  title: RHS — Prunus armeniaca Garden Aprigold plant profile
  resource: https://www.rhs.org.uk/plants/175410/prunus-armeniaca-garden-aprigold-f/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: compact
    kind: descriptive
    statement: RHS describes Garden Aprigold as naturally compact, self-fertile and suitable for containers.
    applicability:
      conditions: Named RHS selection under UK conditions; advisory description, not inspected compatibility
        trial.
    evidence:
    - source_id: rhs-aprigold
      relation: supports
      locator: Opening description
  - id: size
    kind: descriptive
    statement: RHS lists height and spread of 1–1.5 m.
    applicability:
      conditions: Garden Aprigold in the RHS profile; actual rootstock/environment may affect growth.
    evidence:
    - source_id: rhs-aprigold
      relation: supports
      locator: Size
    quantity:
      property: plant_height
      unit: m
      min: 1
      max: 1.5
      basis: RHS listed height; spread also 1–1.5 m. Not years to first fruit.
  - id: pruning
    kind: recommendation
    statement: Garden Aprigold needs minimal pruning; do any necessary pruning in summer.
    applicability:
      conditions: UK named cultivar; structural cut selection not supplied.
    evidence:
    - source_id: rhs-aprigold
      relation: supports
      locator: Pruning
  relations:
  - predicate: cultivar_of
    target: /crops/apricot.md
---

# Garden Aprigold apricot

<a id="compact"></a>
RHS describes Garden Aprigold as naturally compact, self-fertile and suitable for containers.[^rhs-aprigold]

<a id="size"></a>
RHS lists height and spread of 1–1.5 m.[^rhs-aprigold]

<a id="pruning"></a>
Garden Aprigold needs minimal pruning; do any necessary pruning in summer.[^rhs-aprigold]

The RHS lists Aprigold as a synonym, but marks formal name status unresolved. Keep the supplied cultivar and rootstock label; this page does not assert registration or verify that every similarly named nursery item is identical.[^rhs-aprigold]

This is an [apricot](../crops/apricot.md) selection. Its named self-fertility description is more specific than the general RHS statement about all apricots; no independent compatibility experiment for this selection was inspected. [Cultivar compatibility guidance](../guides/apricot-pollination-compatibility.md) remains relevant if stock identity is unclear.

Use [container decisions](../guides/apricot-container-care-uk.md), [blossom protection](../procedures/protect-apricot-blossom-uk.md), [hand pollination](../procedures/hand-pollinate-apricot-uk.md) and [harvest handling](../procedures/harvest-apricots.md). Harvest by the linked ripeness cues rather than treating the profile's UK calendar as universal.

Nursery planting level, pot depth, rootstock, local chilling response and measured winter limits remain unresolved. The source's time-to-mature-size label is not a promise of time to first fruit. [Source record](../sources/apricot-container-research.md).


[^rhs-aprigold]: [RHS — Prunus armeniaca Garden Aprigold plant profile](https://www.rhs.org.uk/plants/175410/prunus-armeniaca-garden-aprigold-f/details).
