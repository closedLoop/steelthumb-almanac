---
type: Procedure
title: Plant okra in warm soil or protected pots
description: 'Two distinct entry routes: outdoor direct seed and young plants for protected pots.'
status: draft
sources:
- id: uga-okra
  title: Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)
  resource: https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/
- id: osu-okra
  title: Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)
  resource: https://extension.okstate.edu/fact-sheets/okra-production
- id: rhs-okra
  title: RHS Advice Team — How to grow okra
  resource: https://www.rhs.org.uk/vegetables/okra/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun and well-drained soil rich in organic matter.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Sites and Soils
  - id: warm-soil
    kind: recommendation
    statement: Georgia guidance waits for soil to reach at least 65 °F measured 4 inches deep before planting.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Sites and Soils
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degF
      value: 65
      basis: Measured at 4-inch soil depth; not air temperature.
  - id: sow
    kind: recommendation
    statement: In Georgia, sow 1 inch deep and 4–6 inches apart in rows 3 feet apart; thin several-inch-tall
      seedlings to 1.5–2 feet apart.
    applicability:
      conditions: Georgia home-garden okra; outdoor soil route, cultivar and local warm season must be
        selected.
    evidence:
    - source_id: uga-okra
      relation: supports
      locator: Planting
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Direct sowing; initial and final spacing are separate.
  - id: oklahoma-threshold
    kind: recommendation
    statement: Oklahoma guidance waits for at least 70 °F at planting depth for direct seeding.
    applicability:
      conditions: Oklahoma soil direct seeding; preserve separately from Georgia guidance.
    evidence:
    - source_id: osu-okra
      relation: supports
      locator: Planting
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degF
      value: 70
      basis: At actual planting depth.
  - id: pot
    kind: recommendation
    statement: In the UK protected route, plant one 10–15 cm tall seedling per pot at least 30 cm wide
      and deep, in peat-free multipurpose compost; retain its previous planting level and water in.
    applicability:
      conditions: RHS UK okra in protected pots; not a greenhouse engineering or universal cultivar specification.
    evidence:
    - source_id: rhs-okra
      relation: supports
      locator: Planting
    quantity:
      property: minimum_pot_dimension
      unit: cm
      value: 30
      basis: Both width and depth; one plant, not a plants-per-area optimum.
  relations:
  - predicate: applies_to
    target: /crops/okra.md
---

# Plant okra in warm soil or protected pots

Have labeled seed or young plants, a selected local growing season, water and a soil thermometer for direct sowing. For protected pots, have a sunny greenhouse/polytunnel position, drainage, suitable potting medium and room for support. The regional guide explains [why the calendars and temperatures differ](../guides/okra-regional-evidence.md).

<a id="site"></a>
Use full sun and well-drained soil rich in organic matter.[^uga-okra]

<a id="warm-soil"></a>
Georgia guidance waits for soil to reach at least 65 °F measured 4 inches deep before planting.[^uga-okra]

<a id="sow"></a>
In Georgia, sow 1 inch deep and 4–6 inches apart in rows 3 feet apart; thin several-inch-tall seedlings to 1.5–2 feet apart.[^uga-okra]

<a id="oklahoma-threshold"></a>
Oklahoma guidance waits for at least 70 °F at planting depth for direct seeding.[^osu-okra]

<a id="pot"></a>
In the UK protected route, plant one 10–15 cm tall seedling per pot at least 30 cm wide and deep, in peat-free multipurpose compost; retain its previous planting level and water in.[^rhs-okra]

## Execute the selected route

For direct seed, use the Georgia layout as a complete layout; the Oklahoma threshold is retained as a scoped alternative, not a reason to average temperatures. Keep local frost and cultivar suitability as selection inputs. Arrange irrigation before sowing: supplemental moisture may be needed during germination and establishment when rain is insufficient.[^osu-okra]

The protected route starts with an established young plant. RHS places final planting in late May or June in its UK context.[^rhs-okra] A greenhouse label alone does not establish a safe temperature profile. Check the actual cultivar label and observed conditions. A full nursery protocol and engineered heating/ventilation setpoints remain unresolved here; obtain those before starting that task.

Editorial follow-up: record emergence or establishment, inspect moisture and drainage when plants stall, and examine a failed seed position before resowing. Distinguish missing seed from decayed seed; unexplained repeated loss needs local diagnosis. Do not add fertilizer merely because establishment is slow.

For fabric containers, matching pot width and depth is only an adaptation; evaporation, stability and effective medium volume need checking. The source’s unspecified “standard growing bag” is not used to invent bag dimensions. Continue with [care](care-for-okra.md) and [harvest](harvest-okra.md). [Crop](../crops/okra.md).


[^uga-okra]: [Bob Westerfield — Home Garden Okra, UGA Circular 941 (2022 review)](https://fieldreport.caes.uga.edu/publications/C941/home-garden-okra/).
[^osu-okra]: [Brandenberger, Damicone, Shrefler and Rebek — Okra Production, OSU HLA-6025 (2018)](https://extension.okstate.edu/fact-sheets/okra-production).
[^rhs-okra]: [RHS Advice Team — How to grow okra](https://www.rhs.org.uk/vegetables/okra/grow-your-own).
