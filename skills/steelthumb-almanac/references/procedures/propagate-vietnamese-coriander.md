---
type: Procedure
title: Propagate and establish Vietnamese coriander
description: Stem-tip nursery propagation followed by a separate field layout.
status: draft
sources:
- id: nparks-laksa
  title: NParks — Persicaria odorata, species record updated January 2026
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3207
- id: rhs-vietnamese-coriander
  title: RHS — Persicaria odorata
  resource: https://www.rhs.org.uk/plants/118209/persicaria-odorata/details
- id: prosea-rau-ram
  title: L.P.A. Oyen and Dzuong Duc Huyen — Persicaria odorata, PROSEA account on Pl@ntUse
  resource: https://plantuse.plantnet.org/en/index.php?title=Persicaria_odorata_(PROSEA)&oldid=330092
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cutting
    kind: recommendation
    statement: Take tips of mature rau-ram stems with 4–6 internodes, about 8–10 cm long.
    applicability:
      conditions: Rau ram (Persicaria odorata), PROSEA regional handbook account; warm, humid cutting/field
        context.
    evidence:
    - source_id: prosea-rau-ram
      relation: supports
      locator: Propagation and planting
    quantity:
      property: cutting_length
      unit: cm
      min: 8
      max: 10
      basis: Tip of mature stem; 4–6 internodes retained in statement.
  - id: nursery
    kind: recommendation
    statement: Set cuttings obliquely in a raised nursery bed of light, well-manured soil, 5–6 cm apart
      in rows 10–15 cm apart, and water well.
    applicability:
      conditions: Rau ram (Persicaria odorata), PROSEA regional handbook account; warm, humid cutting/field
        context.
    evidence:
    - source_id: prosea-rau-ram
      relation: supports
      locator: Propagation and planting
    quantity:
      property: nursery_cutting_spacing
      unit: cm
      min: 5
      max: 6
      basis: Between cuttings; nursery row spacing 10–15 cm, not final field layout.
  - id: field
    kind: recommendation
    statement: After propagation, PROSEA describes field planting at about 20 × 20 cm.
    applicability:
      conditions: Rau ram (Persicaria odorata), PROSEA regional handbook account; warm, humid cutting/field
        context.
    evidence:
    - source_id: prosea-rau-ram
      relation: supports
      locator: Propagation and planting
    quantity:
      property: field_spacing
      unit: cm
      value: 20
      basis: Approximate between-plant and between-row spacing.
  relations:
  - predicate: applies_to
    target: /crops/vietnamese-coriander.md
---

# Propagate and establish Vietnamese coriander

Obtain a labeled Persicaria odorata parent or rooted nursery plants. Have a clean cutting tool, moist nursery bed and irrigation. Start with known stock rather than identifying a wild knotweed by common name. For handling, see the [crop note](../crops/vietnamese-coriander.md#handling).

<a id="cutting"></a>
Take tips of mature rau-ram stems with 4–6 internodes, about 8–10 cm long.[^prosea-rau-ram]

<a id="nursery"></a>
Set cuttings obliquely in a raised nursery bed of light, well-manured soil, 5–6 cm apart in rows 10–15 cm apart, and water well.[^prosea-rau-ram]

<a id="field"></a>
After propagation, PROSEA describes field planting at about 20 × 20 cm.[^prosea-rau-ram]

## Rooting and transfer decisions

The handbook reports rooting beginning within several days in warmth and humidity; that is not proof that a cutting is ready for transplant. Inspect for a coherent rooted plant and new growth before moving it. This readiness check is editorial implementation; the source does not specify root length, insertion depth, leaf stripping, transplant age or a numeric temperature/humidity target. Obtain local nursery instructions where those settings are required. Purchased rooted stock bypasses the cutting stage.

For field transfer, retain the nursery growing level, firm gently and water in as disclosed editorial implementation. Protect roots during transfer and observe subsequent growth. Nursery and field spacings must not be combined into one density. Manure maturity, nutrient content and incorporation rate are unspecified in the handbook; resolve suitable prepared medium or local soil/compost advice rather than guessing an application rate.

The UK RHS offers summer semi-ripe cuttings in soil or water, but does not provide a full numeric rooting protocol.[^rhs-vietnamese-coriander] The authored nursery-bed method is the PROSEA branch; no hybrid water-rooting-to-field recipe is asserted. Pot depth/count and winter nursery controls remain incomplete. Continue [care and picking](care-and-harvest-vietnamese-coriander.md).

[Crop](../crops/vietnamese-coriander.md) · [Sources](../sources/vietnamese-coriander-research.md).


[^nparks-laksa]: [NParks — Persicaria odorata, species record updated January 2026](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3207).
[^rhs-vietnamese-coriander]: [RHS — Persicaria odorata](https://www.rhs.org.uk/plants/118209/persicaria-odorata/details).
[^prosea-rau-ram]: [L.P.A. Oyen and Dzuong Duc Huyen — Persicaria odorata, PROSEA account on Pl@ntUse](https://plantuse.plantnet.org/en/index.php?title=Persicaria_odorata_(PROSEA)&oldid=330092).
