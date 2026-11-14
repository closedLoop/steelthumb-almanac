---
type: Procedure
title: Harvest an Ontario annual stevia crop
description: One terminal whole-crop cut, distinct from selective leaf picking.
status: draft
sources:
- id: ontario-stevia
  title: 'Ontario Ministry of Agriculture, Food and Rural Affairs — Specialty Cropportunities: Stevia,
    modified October 17, 2012'
  resource: https://omafra.gov.on.ca/CropOp/en/indus_misc/pharm/stev.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: annual
    kind: descriptive
    statement: The Ontario profile treats stevia as an annual because it does not overwinter there.
    applicability:
      conditions: Ontario regional profile, modified October 17, 2012; annual field crop.
    evidence:
    - source_id: ontario-stevia
      relation: supports
      locator: Production Life Cycle in Ontario; Special Notes
  - id: site
    kind: recommendation
    statement: Use well-drained soil and avoid saline growing conditions.
    applicability:
      conditions: Ontario regional profile, modified October 17, 2012; annual field crop.
    evidence:
    - source_id: ontario-stevia
      relation: supports
      locator: Soil type; Special requirements for growth habit
  - id: irrigation
    kind: descriptive
    statement: Irrigation can benefit the crop under Ontario growing conditions.
    applicability:
      conditions: Ontario regional profile, modified October 17, 2012; annual field crop.
    evidence:
    - source_id: ontario-stevia
      relation: supports
      locator: Irrigation requirements
  - id: cut
    kind: recommendation
    statement: For the single-harvest route, cut plants at ground level just before flowering.
    applicability:
      conditions: Ontario regional profile, modified October 17, 2012; annual field crop.
    evidence:
    - source_id: ontario-stevia
      relation: supports
      locator: Harvest Scheduling; Additional Harvest Notes
  relations:
  - predicate: applies_to
    target: /crops/stevia.md
---

# Harvest an Ontario annual stevia crop

Choose this route when the intended crop is an annual whole-plant harvest. Begin with identified transplants in a suitable field and have a drying or processing destination ready before cutting. Retain cultivar or seed source because flowering response affects harvest scheduling.

<a id="annual"></a>
The Ontario profile treats stevia as an annual because it does not overwinter there.[^ontario-stevia]

<a id="site"></a>
Use well-drained soil and avoid saline growing conditions.[^ontario-stevia]

<a id="irrigation"></a>
Irrigation can benefit the crop under Ontario growing conditions.[^ontario-stevia]

<a id="cut"></a>
For the single-harvest route, cut plants at ground level just before flowering.[^ontario-stevia]

Establishment can use the [existing supplier transplant route](grow-stevia-transplants.md) as an explicitly selected garden-scale adaptation. That route's spacing does not claim to reproduce Ontario commercial density. Check local frost risk and nursery readiness rather than treating the profile's historical May dates as universal across the province.

Editorial small-plot implementation: monitor flower development, select the pre-flowering crop and use clean cutting tools to sever stems near soil level without scooping soil into the harvested material. Keep the cut plants in clean vessels and transfer them promptly to the selected processing workflow. Record growth stage, date and lot. Hand cutting implements the stated ground-level action at small scale; the profile itself describes machine harvesting.

This is a terminal harvest plan. It does not promise another cut or surviving roots through winter. For repeated small leaf harvests instead, use the separately scoped [selective picking task](harvest-stevia-leaves.md).

## Check before increasing harvest scale

Inspect plants for lodging, feeding damage, leaf spots and abnormal growth. The source reports cutworms, Septoria and deer as important local concerns, but symptoms require diagnosis before choosing treatment. Record affected area and seek local advice; do not assume a reported pest elsewhere is present in this lot. Compare subsequent damage after an identified management change.

No complete drying or storage procedure is established here. The Ontario profile gives commercial processing settings without the measurement detail needed to reproduce a household endpoint; see [source limits](../sources/ontario-stevia-research.md). [Stevia](../crops/stevia.md).


[^ontario-stevia]: [Ontario Ministry of Agriculture, Food and Rural Affairs — Specialty Cropportunities: Stevia, modified October 17, 2012](https://omafra.gov.on.ca/CropOp/en/indus_misc/pharm/stev.html).
