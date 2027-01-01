---
type: Cultivar
title: PMV-3 pearl millet
description: Zimbabwe planting-material identity with separately attributed maturity estimates.
status: draft
sources:
- id: zss-pearl
  title: Zimbabwe Super Seeds — Pearl Millet Seed Varieties; publication date unspecified
  resource: https://zimsuperseeds.co.zw/seeds/pearl-millet
- id: agritex-2008
  title: AGRITEX — Farm Management Handbook, Section C Crop Production (April 2008);
    compiled by S. Chikobvu, edited by F. Gamu and S. Mangena
  resource: https://news.pindula.co.zw/wp-content/uploads/2023/02/Zimbabwe-Farm-Management-Handbook-Agritex.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: listing
    kind: descriptive
    statement: Zimbabwe Super Seeds lists PMV-3 among its pearl-millet varieties.
    applicability:
      conditions: Supplier catalog inspected 2026-12-31; listing does not establish inventory or seed-lot identity.
    evidence:
    - source_id: zss-pearl
      relation: supports
      locator: Pearl millet product data, varieties array, PMV-3 entry
  - id: supplier-maturity
    kind: descriptive
    statement: The supplier gives PMV-3 a maturity estimate of 80–90 days.
    applicability:
      conditions: Zimbabwe supplier description; starting event, maturity endpoint and trial conditions unspecified.
    evidence:
    - source_id: zss-pearl
      relation: supports
      locator: Pearl millet product data, PMV-3 description
    quantity:
      property: reported_maturity_interval
      unit: day
      min: 80
      max: 90
      basis: Supplier estimate; not explicitly measured from sowing or emergence, nor defined as storage dryness.
  - id: agritex-maturity
    kind: descriptive
    statement: AGRITEX's 2008 PMV-3 account gives 85–90 days to maturity.
    applicability:
      conditions: Historical Zimbabwe extension account; trial environment and starting event unspecified.
    evidence:
    - source_id: agritex-2008
      relation: supports
      locator: Printed p. 38 (PDF page 38), Millet — Varieties — PMV-3 prose
    quantity:
      property: reported_maturity_interval
      unit: day
      min: 85
      max: 90
      basis: Historical extension estimate; not a measured household harvest or drying deadline.
  relations:
  - predicate: cultivar_of
    target: /crops/pearl-millet.md
---

# PMV-3 pearl millet

This entry identifies a named option within [pearl millet](../crops/pearl-millet.md). Obtain a labeled food-grain seed lot and confirm its origin, treatment, germination information and local suitability before planting. The spelling PMV-3 is preserved from the inspected sources; this page is not a seed authentication test.

<a id="listing"></a>
Zimbabwe Super Seeds lists PMV-3 among its pearl-millet varieties.[^zss-pearl]

<a id="supplier-maturity"></a>
The supplier gives PMV-3 a maturity estimate of 80–90 days.[^zss-pearl]

<a id="agritex-maturity"></a>
AGRITEX's 2008 PMV-3 account gives 85–90 days to maturity.[^agritex-2008]

## Use the estimates carefully

These two inspected estimates overlap but are not identical. A further cultivar table in Dube et al. still requires visual verification; this comparison is not exhaustive. Neither passage defines the timing origin or operational maturity endpoint. Do not average them, silently label them “days from sowing,” or substitute them for the [grain maturity and drying checks](../procedures/harvest-pearl-millet.md). Supplier stock and local performance require current confirmation; a catalog entry is not a promise of availability.

| Decision | Next step |
| --- | --- |
| Planting material | Match the seed label to the named cultivar and retain lot documentation. |
| Establishment | Choose a complete regional method from [planting guidance](../procedures/plant-pearl-millet.md); the LFSP row method is general pearl-millet advice, not a PMV-3 trial. |
| Care and problems | Use [crop care and investigation](../procedures/care-for-pearl-millet.md), retaining regional limits. |
| Harvest | Inspect grain and head condition; calendar estimates do not verify moisture. |
| Unresolved | Ask the supplier or local extension service for timing definitions, local-season evidence, seed-lot inputs and processing suitability. |

No comparative yield ranking, disease-resistance rating, short-season guarantee or controlled-system performance is established here. The existing Zimbabwe layouts are not automatically cultivar-specific. No grower observation or outcome is asserted.

[Source inspection](../sources/pearl-millet-research.md#pmv3-review).

[^zss-pearl]: [Zimbabwe Super Seeds — Pearl Millet Seed Varieties](https://zimsuperseeds.co.zw/seeds/pearl-millet); product data in the JavaScript asset loaded by the original page, inspected 2026-12-31.
[^agritex-2008]: [AGRITEX — Farm Management Handbook, Section C Crop Production (April 2008)](https://news.pindula.co.zw/wp-content/uploads/2023/02/Zimbabwe-Farm-Management-Handbook-Agritex.pdf), compiled by S. Chikobvu, edited by F. Gamu and S. Mangena; Millet, PMV-3.
