---
type: Procedure
title: Establish small cardamom and investigate clump decline
description: Malabar-type field setup with distinct protected-growing limits.
status: draft
sources:
- id: iisr-cardamom
  title: ICAR-IISR — Cardamom, Extension Pamphlet 2022/01, March 2022
  resource: https://spices.res.in/storage/app/public/pdfs/CARDAMOM/1ENG-2022.pdf
- id: nparks-cardamom
  title: NParks — Elettaria cardamomum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648
- id: rhs-cardamom
  title: RHS — Cardamom, synonym record Amomum cardamomum
  resource: https://www.rhs.org.uk/plants/186714/amomum-cardamomum-l-non-auct/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: Use a planting unit with a grown tiller, rhizome portion and developing shoot.
    applicability:
      conditions: Vegetative southern-Indian field route; not a seed nursery.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 8 — Planting
  - id: site
    kind: recommendation
    statement: Cardamom favors partial shade and fertile loam kept evenly moist.
    applicability:
      conditions: General site guidance; drainage remains necessary.
    evidence:
    - source_id: nparks-cardamom
      relation: supports
      locator: Cultivation
  - id: layout
    kind: recommendation
    statement: For Malabar types, IISR specifies 45 × 45 × 45 cm pits and includes 2 × 2 m spacing.
    applicability:
      conditions: Selected Malabar pit option; not Mysore/Vazhukka or clonal nursery spacing.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 9 — Planting paragraph and Cultivars/Spacing table
    quantity:
      property: plant_spacing
      unit: m
      value: 2
      basis: Selected 2 × 2 m square layout; pit dimensions 45 cm on each axis.
  - id: placement
    kind: recommendation
    statement: Avoid deep planting; stake if needed against wind and mulch the plant base.
    applicability:
      conditions: Pit preparation depth is not burial depth.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 9 — Planting, paragraph beginning While planting
  - id: rot
    kind: descriptive
    statement: Yellowing, drooping and brittle collars with soft, foul-smelling rhizomes warrant a clump-rot
      investigation.
    applicability:
      conditions: Signs are suggestive; laboratory or local assessment may be needed.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 15 — Rhizome rot, Symptoms
  - id: rot-response
    kind: recommendation
    statement: Provide drainage and remove severely affected clumps.
    applicability:
      conditions: Response to severe rhizome rot, not every yellow leaf.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 15 — Rhizome rot, Management
  - id: protected
    kind: recommendation
    statement: RHS recommends fertile peat-free loam-based compost with leaf mould or bark, filtered light
      and high humidity under glass.
    applicability:
      conditions: UK foliage cultivation; not a complete fruiting protocol.
    evidence:
    - source_id: rhs-cardamom
      relation: supports
      locator: Cultivation
  relations:
  - predicate: applies_to
    target: /crops/cardamom.md
---

# Establish small cardamom and investigate clump decline

Choose the regional outdoor route only where the site can support a long-lived shaded tropical clump. Have healthy labeled stock, drained soil, appropriate shade, compost, water, mulch and a local soil-based nutrient plan. Prepare support and irrigation before planting.

<a id="material"></a>
Use a planting unit with a grown tiller, rhizome portion and developing shoot.[^iisr-cardamom]

<a id="site"></a>
Cardamom favors partial shade and fertile loam kept evenly moist.[^nparks-cardamom]

<a id="layout"></a>
For Malabar types, IISR specifies 45 × 45 × 45 cm pits and includes 2 × 2 m spacing.[^iisr-cardamom]

<a id="placement"></a>
Avoid deep planting; stake if needed against wind and mulch the plant base.[^iisr-cardamom]

Editorial implementation: prepare the selected pits and amended backfill, keep the rhizome near its established level rather than burying it at the pit bottom, settle the roots and water. Label source, selection and planting date. The IISR route normally starts with the monsoon; delay low-lying-site planting until heavy rains cease. Exact local timing remains a grower input rather than a worldwide month rule.[^iisr-cardamom]

Keep weeds from crowding establishing clumps and inspect soil moisture and drainage throughout growth. Choose amendment and fertilizer amounts from a local soil assessment and the actual product. This draft does not convert plantation nutrient rates into pot doses. Record which nutrient program was used; the missing program limits commercial-route completeness.

## Distinguish decline

<a id="rot"></a>
Yellowing, drooping and brittle collars with soft, foul-smelling rhizomes warrant a clump-rot investigation.[^iisr-cardamom]

<a id="rot-response"></a>
Provide drainage and remove severely affected clumps.[^iisr-cardamom]

Check whether the root zone is dry, saturated or adequately moist, and distinguish collar/rhizome decay from yellowing without decay. Document affected clumps and avoid propagating suspect stock. Improve water movement where it stagnates; refer persistent decline, mosaics or unexplained lesions for local diagnosis. Record whether neighboring and replacement shoots remain healthy after intervention. These checks are editorial implementation, not confirmation of a particular fungus.

## Protected growing

<a id="protected"></a>
RHS recommends fertile peat-free loam-based compost with leaf mould or bark, filtered light and high humidity under glass.[^rhs-cardamom]

Use an established rooted plant and select a container that drains; final pot dimensions, feeding and flowering/pollination control need additional evidence. Growing foliage in this arrangement does not establish spice production. For failure to fruit, first distinguish no flowers from flowers without capsules and record plant age, light, temperature, stock identity and pollinator access. Obtain crop-specific reproductive guidance before adjusting many inputs or claiming a hand-pollination method.

[Harvest capsules](harvest-small-cardamom-capsules.md) · [Small-cardamom hub](../crops/cardamom.md).


[^iisr-cardamom]: [ICAR-IISR — Cardamom, Extension Pamphlet 2022/01, March 2022](https://spices.res.in/storage/app/public/pdfs/CARDAMOM/1ENG-2022.pdf).
[^nparks-cardamom]: [NParks — Elettaria cardamomum](https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648).
[^rhs-cardamom]: [RHS — Cardamom, synonym record Amomum cardamomum](https://www.rhs.org.uk/plants/186714/amomum-cardamomum-l-non-auct/details).
