---
type: Procedure
title: Sow prairie turnip in a garden bed
description: Spring seed treatment and outdoor placement from NRCS guidance, with local water
  and aftercare gaps.
status: draft
sources:
- id: nrcs-prairie2025
  title: USDA NRCS Bismarck Plant Materials Center — Prairie Turnip Propagation; May 2025
  resource: https://www.nrcs.usda.gov/plantmaterials/ndpmcbr14229.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spring
    kind: descriptive
    statement: For spring sowing, NRCS recommends scarifying seed.
    applicability:
      conditions: Bismarck propagation guidance; local spring date and seed-lot suitability
        unresolved.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Field Seeding
  - id: coat
    kind: descriptive
    statement: Keep the coat intact with visible scratches.
    applicability:
      conditions: NRCS visual endpoint for mechanical scarification; no abrasion count or
        grit specified.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Seed treatment
  - id: damage
    kind: descriptive
    statement: Exposed pale inner tissue or a broken seed indicates excessive scarification.
    applicability:
      conditions: Assessment of treatment damage, not a germination or viability test.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Seed treatment
  - id: depth
    kind: descriptive
    statement: Plant approximately 0.5 inch deep in a firm seedbed.
    applicability:
      conditions: Spring field/garden route.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Field Seeding
    quantity:
      property: sowing_depth
      value: 0.5
      unit: inch
      basis: Approximate seed depth in a firm seedbed; spring sowing.
  - id: rows
    kind: descriptive
    statement: Space rows at least 18 inches apart.
    applicability:
      conditions: Minimum between-row distance; increase for planned root growth/harvest access.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Field Seeding
    quantity:
      property: minimum_between_row_spacing
      value: 18
      unit: inch
      basis: Lower bound, not an exact layout or optimum.
  - id: plants
    kind: descriptive
    statement: Allow at least 4 inches between plants.
    applicability:
      conditions: Minimum within-row distance, not a plant density optimum.
    evidence:
    - source_id: nrcs-prairie2025
      relation: supports
      locator: p. 2 — Field Seeding
    quantity:
      property: minimum_within_row_spacing
      value: 4
      unit: inch
      basis: Lower bound between plants within a row.
  relations:
  - predicate: applies_to
    target: /crops/prairie-turnip.md
---

# Sow prairie turnip in a garden bed

## Before starting

Use correctly identified [prairie turnip](../crops/prairie-turnip.md) seed. Confirm the spring sowing date and seedbed watering plan with the producer for your site; neither a calendar date nor a water volume is established here. Prepare a firm bed with the crop's documented site conditions, sandpaper, a ruler, labels and water access. Choose this route before treating the seed; it is not an indoor transplant protocol.

## Treat and place seed

1. <a id="spring"></a>For spring sowing, NRCS recommends scarifying seed.[^nrcs-prairie2025] Use sandpaper on a small trial batch, examining seeds between light passes. The small batch and incremental examination are editorial implementation of the source's treatment check, not a tested abrasion schedule.
2. <a id="coat"></a>Keep the coat intact with visible scratches.[^nrcs-prairie2025] Stop abrading when this endpoint is reached.
3. <a id="damage"></a>Exposed pale inner tissue or a broken seed indicates excessive scarification.[^nrcs-prairie2025] Separate visibly damaged seeds from the intended sowing lot. If damage is common, stop and ask the supplier to demonstrate the method before treating the remainder; do not respond with more abrasion.
4. <a id="rows"></a>Space rows at least 18 inches apart.[^nrcs-prairie2025] Mark the selected layout before sowing.
5. <a id="plants"></a>Allow at least 4 inches between plants.[^nrcs-prairie2025] Retain the actual chosen distances in the planting record; no thinning schedule is established.
6. <a id="depth"></a>Plant approximately 0.5 inch deep in a firm seedbed.[^nrcs-prairie2025] Cover to the stated depth and label the row with stock identity, sowing date and treatment. Follow the prearranged local watering plan. Soaking and dormant autumn sowing are separate alternatives, not extra steps silently added here.

## Follow-up

Record actual emergence separately from expectations. If no emergence occurs, check the treatment record for visible coat damage, confirm seed depth and review seedbed moisture with the supplier. There is no supported universal deadline here for declaring failure or a basis for digging up and re-scarifying planted seeds. Arrange local guidance for aftercare before expanding the planting.

This task ends at outdoor seed placement and emergence monitoring. Use the [establishment observations](../guides/prairie-turnip-establishment.md) for follow-up and the separate [root collection task](harvest-prairie-turnip.md) at the appropriate stage. Multi-year maintenance, local fertilizer/water amounts, root-size readiness and food handling remain unresolved. The [decision guide](../guides/prairie-turnip-decisions.md) distinguishes the indoor and harvest limitations; [source notes](../sources/prairie-turnip-research.md) preserve unused alternatives. No field outcome is claimed.

[^nrcs-prairie2025]: [USDA NRCS Bismarck Plant Materials Center — Prairie Turnip Propagation; May 2025](https://www.nrcs.usda.gov/plantmaterials/ndpmcbr14229.pdf).
