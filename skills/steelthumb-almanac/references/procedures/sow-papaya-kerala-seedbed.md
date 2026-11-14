---
type: Procedure
title: Sow papaya in a Kerala raised seedbed
description: KAU raised-bed sowing settings, with nursery preparation and regional limits.
status: draft
sources:
- id: kau-papaya
  title: 'Kerala Agricultural University — Papaya: Land Preparation and Planting'
  resource: https://www.celkau.in/crops/fruits/papaya/landplant.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: Use a 2 m × 1 m raised seedbed, 15 cm above ground.
    applicability:
      conditions: KAU Kerala raised seedbed guidance for Carica papaya; not a bag, field-direct-sowing
        or East African prescription.
    evidence:
    - source_id: kau-papaya
      relation: supports
      locator: Production of planting materials — On seedbed
    quantity:
      property: bed_height
      unit: cm
      value: 15
      basis: Above surrounding ground; bed length 2 m and width 1 m retained in statement.
  - id: surface
    kind: recommendation
    statement: Spread a mixture of sand, leaf mould and dried farmyard manure over the bed.
    applicability:
      conditions: KAU Kerala raised seedbed guidance for Carica papaya; not a bag, field-direct-sowing
        or East African prescription.
    evidence:
    - source_id: kau-papaya
      relation: supports
      locator: Production of planting materials — On seedbed
  - id: depth
    kind: recommendation
    statement: Sow seeds 2–3 cm deep.
    applicability:
      conditions: KAU Kerala raised seedbed guidance for Carica papaya; not a bag, field-direct-sowing
        or East African prescription.
    evidence:
    - source_id: kau-papaya
      relation: supports
      locator: Production of planting materials — On seedbed
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: KAU raised-seedbed branch.
  - id: spacing
    kind: recommendation
    statement: Space seeds 5 cm apart in rows 15 cm apart.
    applicability:
      conditions: KAU Kerala raised seedbed guidance for Carica papaya; not a bag, field-direct-sowing
        or East African prescription.
    evidence:
    - source_id: kau-papaya
      relation: supports
      locator: Production of planting materials — On seedbed
    quantity:
      property: seed_spacing
      unit: cm
      value: 5
      basis: Within row; row spacing 15 cm.
  - id: water
    kind: recommendation
    statement: Water the seedbed daily when there is no rain.
    applicability:
      conditions: KAU Kerala raised seedbed guidance for Carica papaya; not a bag, field-direct-sowing
        or East African prescription.
    evidence:
    - source_id: kau-papaya
      relation: supports
      locator: Production of planting materials — On seedbed
  relations:
  - predicate: applies_to
    target: /crops/papaya.md
---

# Sow papaya in a Kerala raised seedbed

This task establishes a seedbed of identified [papaya](../crops/papaya.md), following Kerala Agricultural University guidance. Have labeled seed, a prepared nursery site, the stated surface materials, water, a measure and plant labels. It ends with sowing and initial moisture care; potting, lifting and field transplanting are separate tasks.

<a id="bed"></a>
Use a 2 m × 1 m raised seedbed, 15 cm above ground.[^kau-papaya]

<a id="surface"></a>
Spread a mixture of sand, leaf mould and dried farmyard manure over the bed.[^kau-papaya]

<a id="depth"></a>
Sow seeds 2–3 cm deep.[^kau-papaya]

<a id="spacing"></a>
Space seeds 5 cm apart in rows 15 cm apart.[^kau-papaya]

<a id="water"></a>
Water the seedbed daily when there is no rain.[^kau-papaya]

Editorial execution: mark rows, make shallow drills to the chosen depth within the stated range, distribute the seeds at the stated interval, cover them and water gently without washing them out. Record seed source, date, actual depth and spacing. Inspect rain penetration and surface moisture; the daily no-rain instruction does not specify a water volume or justify leaving the bed flooded.

## Inputs and follow-up

KAU does not specify proportions, surface-layer thickness or sanitation treatment for the seedbed mixture in this passage. Obtain an appropriate locally prepared nursery mixture and preparation guidance; do not infer the bed recipe from its separate bag recipe. No chemical seed treatment is introduced here. Local season, cultivar and seed quality remain planning inputs.

After sowing, record emergence and distinguish seeds that never emerged from seedlings that emerged and then collapsed. Check water movement and seek nursery diagnosis for continuing losses; resowing into the same unexplained problem is not a demonstrated remedy. No emergence percentage, seedling feeding recipe or transplantation success is promised.

This is a scoped sowing task, not a complete nursery-to-fruit route. The [regional decision guide](../guides/papaya-india-nursery-decisions.md) retains differing Tamil Nadu depth and missing bag inputs. The [source record](../sources/papaya-india-research.md) explains what was inspected. East African and Florida routes do not inherit these numerical settings.


[^kau-papaya]: [Kerala Agricultural University — Papaya: Land Preparation and Planting](https://www.celkau.in/crops/fruits/papaya/landplant.php).
