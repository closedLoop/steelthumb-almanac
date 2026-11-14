---
type: Procedure
title: Plant and care for Aji Rico peppers
description: Ground establishment from hardened stock, support, moisture and a scoped failure check.
status: draft
sources:
- id: aas-aji-rico
  title: All-America Selections — Pepper Aji Rico F1, 2017 winner
  resource: https://all-americaselections.org/product/pepper-aji-rico/
- id: panam-aji-rico
  title: PanAmerican Seed — Aji Rico F1 GrowerFacts, revision printed 11/01/23
  resource: https://www.panamseed.com/utility/CultureSheetPDF.aspx?pagename=culture.aspx&txtphid=048300001026180&type=Veg
- id: rhs-chilli
  title: RHS Advice Team — How to grow chilli peppers
  resource: https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout
    kind: recommendation
    statement: Plant Aji Rico in full sun with 2–3 feet between plants.
    applicability:
      conditions: Named cultivar outdoor ground route.
    evidence:
    - source_id: aas-aji-rico
      relation: supports
      locator: Planting & Care — Garden Spacing; How to Grow
    quantity:
      property: plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Between plants; no separate row geometry supplied.
  - id: ready
    kind: recommendation
    statement: AAS advises frost-free transplanting after night temperatures exceed 45°F.
    applicability:
      conditions: Aji Rico source threshold, not an optimum or a guarantee for cool climates.
    evidence:
    - source_id: aas-aji-rico
      relation: supports
      locator: How to Grow
    quantity:
      property: minimum_night_temperature
      unit: degF
      value: 45
      basis: Outdoor night air must be above threshold; frost risk also absent.
  - id: support
    kind: recommendation
    statement: Provide support for Aji Rico’s large plant habit; the breeder favors in-ground production.
    applicability:
      conditions: Named breeder guidance; no comparative yield magnitude adopted.
    evidence:
    - source_id: panam-aji-rico
      relation: supports
      locator: PDF page 1 introductory bullets; page 2 Finishing Key Tips
  - id: depth
    kind: recommendation
    statement: Set chilli transplants at their previous growing level.
    applicability:
      conditions: General RHS chilli method applied to own-root Aji Rico, an editorial cross-source combination.
    evidence:
    - source_id: rhs-chilli
      relation: supports
      locator: Planting
  - id: moisture
    kind: recommendation
    statement: Keep the root zone evenly moist; drying may cause flower-bud loss.
    applicability:
      conditions: General chilli care applied to Aji Rico; no universal irrigation volume.
    evidence:
    - source_id: rhs-chilli
      relation: supports
      locator: Plant Care — Watering
  - id: feed
    kind: recommendation
    statement: AAS advises regular watering and feeding with a complete fertilizer.
    applicability:
      conditions: Aji Rico; source supplies neither a product rate nor a precise interval.
    evidence:
    - source_id: aas-aji-rico
      relation: supports
      locator: How to Grow
  relations:
  - predicate: applies_to
    target: /crops/capsicum-baccatum-peppers.md
---

# Plant and care for Aji Rico peppers

Start with healthy, hardened, own-root Aji Rico plants from the [Capsicum baccatum collection](../crops/capsicum-baccatum-peppers.md), a fertile, drained bed, water, stakes/canes and soft ties. Obtain the current fertilizer label and a soil-based nutrient recommendation before feeding. Seed raising and a full hardening protocol are prerequisites still requiring separate instructions.

<a id="layout"></a>
Plant Aji Rico in full sun with 2–3 feet between plants.[^aas-aji-rico]

<a id="ready"></a>
AAS advises frost-free transplanting after night temperatures exceed 45°F.[^aas-aji-rico]

<a id="support"></a>
Provide support for Aji Rico’s large plant habit; the breeder favors in-ground production.[^panam-aji-rico]

<a id="depth"></a>
Set chilli transplants at their previous growing level.[^rhs-chilli]

<a id="moisture"></a>
Keep the root zone evenly moist; drying may cause flower-bud loss.[^rhs-chilli]

<a id="feed"></a>
AAS advises regular watering and feeding with a complete fertilizer.[^aas-aji-rico]

Choose the planting date from local conditions; the AAS threshold is not a target nursery or greenhouse temperature. RHS general UK guidance uses a warmer night gate, so do not transfer the AAS minimum into a universal cool-weather recommendation. Make room for the rootball without burying the stem; settle the soil and water. Place support to carry the growing stems and tie without constriction. Check ties and branch load as fruit develops.

The AAS structured field says staking is unnecessary, while its own prose says it is required. The breeder’s repeated support recommendation is the basis for the supported branch here. AAS also marks containers “No”; no complete container route is claimed.

## Investigate and follow up

Editorial sequence: distinguish no flowers from buds falling or existing fruit ripening slowly. Record cultivar, planting date, night conditions and root-zone moisture. For drying, restore even moisture and observe subsequent flowers. For wet-soil wilt, check drainage and roots before watering again. Inspect leaves and stems for damage; persistent wilt or lesions require local diagnosis. Do not prescribe extra fertilizer from flower loss alone.

Check new growth after transplanting, inspect moisture regularly and adjust for weather rather than fixed volumes. Soil-test and product-specific fertilizer rates remain required inputs; no nutrient-solution recipe is supplied. Continue to [harvest](harvest-aji-rico.md). [Source boundaries](../sources/capsicum-baccatum-research.md).


[^aas-aji-rico]: [All-America Selections — Pepper Aji Rico F1, 2017 winner](https://all-americaselections.org/product/pepper-aji-rico/).
[^panam-aji-rico]: [PanAmerican Seed — Aji Rico F1 GrowerFacts, revision printed 11/01/23](https://www.panamseed.com/utility/CultureSheetPDF.aspx?pagename=culture.aspx&txtphid=048300001026180&type=Veg).
[^rhs-chilli]: [RHS Advice Team — How to grow chilli peppers](https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own).
