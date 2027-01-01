---
type: Procedure
title: Direct-sow rampion using Québec supplier guidance
description: Surface sowing, moisture observation and thinning with distinct row and
  plant spacing.
status: draft
sources:
- id: lsdp-rampion
  title: La Société des Plantes — raiponce bio, Campanula rapunculus; Kamouraska,
    Québec; undated product page
  resource: https://www.lasocietedesplantes.com/produits/raiponce/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Broadcast sand-mixed seed in May–June; press onto the surface without
      covering.
    applicability:
      conditions: Québec supplier directions; confirm actual stock and local season.
    evidence:
    - source_id: lsdp-rampion
      relation: supports
      locator: Description
  - id: water
    kind: recommendation
    statement: Water frequently.
    applicability:
      conditions: Québec supplier directions; confirm actual stock and local season.
    evidence:
    - source_id: lsdp-rampion
      relation: supports
      locator: Description
  - id: emergence
    kind: descriptive
    statement: Expect slow, irregular germination.
    applicability:
      conditions: Québec supplier directions; confirm actual stock and local season.
    evidence:
    - source_id: lsdp-rampion
      relation: supports
      locator: Description
  - id: plants
    kind: recommendation
    statement: Thin to 20 cm between plants.
    applicability:
      conditions: Québec supplier directions; confirm actual stock and local season.
    evidence:
    - source_id: lsdp-rampion
      relation: supports
      locator: Description
    quantity:
      property: plant_spacing
      value: 20
      unit: cm
      basis: Retained plants after thinning in the named supplier route.
  - id: rows
    kind: recommendation
    statement: Keep rows 25–30 cm apart.
    applicability:
      conditions: Québec supplier directions; confirm actual stock and local season.
    evidence:
    - source_id: lsdp-rampion
      relation: supports
      locator: Description
    quantity:
      property: row_spacing
      min: 25
      max: 30
      unit: cm
      basis: Between rows, distinct from retained plant spacing.
  relations:
  - predicate: applies_to
    target: /crops/rampion.md
---

# Direct-sow rampion using Québec supplier guidance

## Before sowing

Use identified [rampion](../crops/rampion.md) seed and retain its supplier/lot directions. Choose this outdoor route with local confirmation of the season, a prepared weed-free bed, fine sand, row markers and water access. Site suitability and a soil-based nutrient plan remain local inputs. Do not substitute the indoor nursery pot arrangement for the food-crop layout below.

## Sow and establish the stand

1. <a id="rows"></a>Keep rows 25–30 cm apart.[^lsdp-rampion] Mark the row areas as an editorial implementation of the supplier's layout. No row width or seed mass per area is specified.
2. <a id="sow"></a>Broadcast sand-mixed seed in May–June; press onto the surface without covering.[^lsdp-rampion] Spread the mixture lightly over the marked row areas. This combines the source's broadcast action with its row layout; the supplier does not specify the arrangement more precisely. No seed-to-sand ratio or buried drill depth is invented.
3. <a id="water"></a>Water frequently.[^lsdp-rampion] Observe the seedbed during establishment and agree on a local watering method that maintains the intended surface conditions without washing seed out of position. Volume and frequency in days are unresolved; this observation check is editorial.
4. <a id="emergence"></a>Expect slow, irregular germination.[^lsdp-rampion] Record emergence over time rather than apply the indoor supplier's interval as a deadline for this route. If little emerges, review burial, moisture history and seed-lot instructions with the supplier before resowing.
5. <a id="plants"></a>Thin to 20 cm between plants.[^lsdp-rampion] Thin only once seedlings can be distinguished from weeds and handled; select and retain plants carefully. The source does not establish a numbered leaf stage or thinning date. Record the final stand and any damage, and check surviving plants after the operation.

## Follow-up and limits

If seedlings disappear or collapse, distinguish failure to emerge from damage after emergence. Inspect the affected area and recent water/handling history, then seek a local assessment rather than assume a nutrient deficiency. Record the advised change and subsequent stand condition separately.

The supplier's product test conditions and description temperatures are different fields, not interchangeable crop settings. This procedure does not select a universal germination optimum from them. Continue only with a locally resolved aftercare and root/leaf harvest plan. Thinnings are not automatically food-ready merely because thinning was performed.

[Regional comparisons](../guides/rampion-regional-decisions.md) preserve the other layouts; [source notes](../sources/rampion-research.md#quebec-direct-sowing-follow-up) document the inspected French text and translation limits. Food readiness, physical lifting, washing and storage remain incomplete. No supplied field outcome or mature controlled-system route is claimed.

[^lsdp-rampion]: [La Société des Plantes — raiponce bio, Campanula rapunculus; Kamouraska, Québec; undated product page](https://www.lasocietedesplantes.com/produits/raiponce/).
