---
type: Guide
title: Kenyan cabbage establishment inputs
description: Nursery geometry, transplant age basis and field layout with missing operational details.
status: draft
sources:
- id: shep-cabbage-2019
  title: MOALF, AFA/HCD and JICA — SHEP PLUS Cabbage Production, revised 2019, version 6
  resource: https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery
    kind: descriptive
    statement: SHEP specifies a 1 m wide nursery bed with drills 10–20 cm apart, thin sowing and light
      soil cover.
    applicability:
      conditions: SHEP PLUS 2019 Kenyan field guidance; descriptive planning inputs, not a complete transplant
        procedure or bag/soilless layout.
    evidence:
    - source_id: shep-cabbage-2019
      relation: supports
      locator: Section 3.2, slide 13/33, PDF p. 198
  - id: age
    kind: descriptive
    statement: SHEP places transplanting at 30 days after germination and recommends early morning or
      late evening.
    applicability:
      conditions: SHEP PLUS 2019 Kenyan field guidance; descriptive planning inputs, not a complete transplant
        procedure or bag/soilless layout.
    evidence:
    - source_id: shep-cabbage-2019
      relation: supports
      locator: Section 3.3.1, slide 14/33, PDF p. 200
  - id: layout
    kind: descriptive
    statement: SHEP gives 60 cm between rows and 45–60 cm between plants, depending on variety.
    applicability:
      conditions: SHEP PLUS 2019 Kenyan field guidance; descriptive planning inputs, not a complete transplant
        procedure or bag/soilless layout.
    evidence:
    - source_id: shep-cabbage-2019
      relation: supports
      locator: Section 3.3.2, slide 14/33, PDF p. 200
---

# Kenyan cabbage establishment inputs

Use these inputs to discuss a local [heading cabbage](../crops/cabbage.md) plan. They do not supply all decisions needed to sow or transplant.

<a id="nursery"></a>
SHEP specifies a 1 m wide nursery bed with drills 10–20 cm apart, thin sowing and light soil cover.[^shep-cabbage-2019]

<a id="age"></a>
SHEP places transplanting at 30 days after germination and recommends early morning or late evening.[^shep-cabbage-2019]

<a id="layout"></a>
SHEP gives 60 cm between rows and 45–60 cm between plants, depending on variety.[^shep-cabbage-2019]

## Resolve the missing inputs

Identify the actual cultivar and select its position within the spacing range. Germination is the age origin; do not replace it with sowing date or average the stage with the Kyoto true-leaf guidance. The source’s nursery cover is qualitative, and no planting depth is inferred from the drill geometry.

Before sowing, resolve prepared nursery medium, covering depth, seed quantity and watering. The nursery paragraph unusually says to water after “transplanting”; this guide does not silently rewrite that as sowing. Before moving plants, resolve readiness under local conditions, placement depth, soil-test-based nutrition and establishment watering. The separate [African handling task](../procedures/handle-cabbage-transplants-africa.md) now supplies lifting, upright placement and initial watering with explicit source boundaries. [Hardening](../procedures/harden-cabbage-kenya.md) supplies the transition task only.

The [source ledger](../sources/cabbage-kenya-research.md#dap-conflict) records conflicting fertilizer bases; no dose is adopted. The sample market-demand calendar is not a national planting calendar. [Harvest and packing](../procedures/harvest-cabbage-kenya.md) is separately scoped. Containers, aquaponics, hydroponics and aeroponics remain unassessed.

[^shep-cabbage-2019]: [MOALF, AFA/HCD and JICA — SHEP PLUS Cabbage Production, revised 2019, version 6](https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf).
