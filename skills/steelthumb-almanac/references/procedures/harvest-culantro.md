---
type: Procedure
title: Harvest culantro leaves or established rosettes
description: Separate household leaf picking from a Puerto Rican commercial regrowth route.
status: draft
sources:
- id: uf-culantro
  title: UF/IFAS Gardening Solutions — Culantro
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/culantro/
- id: upr-recao-2001
  title: Luis Reinaldo Santiago Santos — La producción de recao o culantro en Puerto Rico, Publication
    162, December 2001
  resource: https://www.uprm.edu/hortalizasygranosbasicos/wp-content/uploads/sites/330/2025/06/CONJUNTO-RECAO-162-copy.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: home-pick
    kind: recommendation
    statement: For home use, UF/IFAS describes taking older basal culantro leaves while allowing younger
      leaves to mature.
    applicability:
      conditions: Culantro (Eryngium foetidum), UF/IFAS Florida home-garden guidance.
    evidence:
    - source_id: uf-culantro
      relation: supports
      locator: Planting and Care, harvest paragraph
  - id: field-readiness
    kind: recommendation
    statement: For repeated whole-rosette harvest, the 2001 Puerto Rican manual advises establishing the
      crop for 3–4 months before the first cut.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-2001
      relation: supports
      locator: Ciclo de cultivo vegetativo, printed pp. 9–10 (PDF pp. 16–17)
    quantity:
      property: initial_establishment_interval
      unit: month
      min: 3
      max: 4
      basis: Source says from siembra; seed sowing versus field transplant event not fully resolved.
  - id: field-cut
    kind: recommendation
    statement: For commercial rosette harvest, cut ½–1 inch above soil, leaving roots, and separate leaves
      from flower spikes.
    applicability:
      conditions: Recao (Eryngium foetidum) in Puerto Rican production guidance; local conditions and
        planting material retained.
    evidence:
    - source_id: upr-recao-2001
      relation: supports
      locator: Cosecha y postcosecha, printed p. 40 (PDF p. 47)
    quantity:
      property: cut_height
      unit: in
      min: 0.5
      max: 1
      basis: Above soil level, established field crop; not a seedling picking instruction.
  relations:
  - predicate: applies_to
    target: /crops/culantro.md
---

# Harvest culantro leaves or established rosettes

Choose one harvest purpose and inspect plant condition before cutting. Use labeled culinary stock and clean scissors or a knife; tool choice is editorial implementation. Keep flowering management separate from leaf removal.

<a id="home-pick"></a>
For home use, UF/IFAS describes taking older basal culantro leaves while allowing younger leaves to mature.[^uf-culantro]

<a id="field-readiness"></a>
For repeated whole-rosette harvest, the 2001 Puerto Rican manual advises establishing the crop for 3–4 months before the first cut.[^upr-recao-2001]

<a id="field-cut"></a>
For commercial rosette harvest, cut ½–1 inch above soil, leaving roots, and separate leaves from flower spikes.[^upr-recao-2001]

For household picking, snip selected healthy outer leaves near their bases without cutting the central young leaves; that physical implementation follows the source's leaf selection, but no numeric removal fraction or minimum age is established. Observe subsequent leaf production before taking more.

For a retained commercial stand, the older manual's establishment delay is consequential. Because its starting event is not completely resolved, confirm sowing/transplant records and local readiness advice before scheduling a first whole-rosette cut. Do not convert the home source's “at any time” wording into permission to shear unestablished plants. The manual's lifecycle section gives a half-inch stem remainder, while its harvest section gives the half-to-one-inch range retained above. Neither is a root harvest.

Record cutting date, height or leaves removed, plant condition and later regrowth. Remove nonmarketable residues from the crop area as the manual directs.[^upr-recao-2001] Repeated-cut intervals are not a guarantee under different climates. If recovery is poor, stop cutting and [review moisture, flowering and damage](care-for-culantro.md). Washing, cold chain, preservation, flower products and comparative yields need their own evidence; no postharvest tank protocol is supplied.

[Crop](../crops/culantro.md) · [Sources and source differences](../sources/culantro-research.md).


[^uf-culantro]: [UF/IFAS Gardening Solutions — Culantro](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/culantro/).
[^upr-recao-2001]: [Luis Reinaldo Santiago Santos — La producción de recao o culantro en Puerto Rico, Publication 162, December 2001](https://www.uprm.edu/hortalizasygranosbasicos/wp-content/uploads/sites/330/2025/06/CONJUNTO-RECAO-162-copy.pdf).
