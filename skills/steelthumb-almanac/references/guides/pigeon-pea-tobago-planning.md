---
type: Guide
title: Plan Tobago pigeon-pea establishment and care
description: Caribbean home-garden guidance with unresolved depth/layout and photoperiod wording kept
  visible.
status: draft
sources:
- id: malf-pigeon2020
  title: 'Trinidad and Tobago Ministry of Agriculture, Land and Fisheries — Pigeon Pea: A Step by Step
    Process for Home Gardening; National Seed Drive 2020'
  resource: https://agriculture.gov.tt/wp-content/uploads/2020/05/How2Grow-PigeonPea-At-Home_compressed.pdf
- id: malf-garden2020
  title: Trinidad and Tobago Ministry of Agriculture, Land and Fisheries — Home Gardening Tips; National
    Seed Drive 2020
  resource: https://agriculture.gov.tt/wp-content/uploads/2020/05/Home-Gardening-Tips_compressed.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: The leaflet selects an open, sunny site with well-drained soil.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 2, Plant Establishment, step 1
  - id: row-depth
    kind: descriptive
    statement: Step 2 specifies 4 cm sowing depth and 0.5–1 m-wide rows.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 2, Plant Establishment, step 2; compare step 5
    quantity:
      property: reported_row_sowing_depth
      value: 4
      unit: cm
      basis: Documented step-2 value, not a selected recommendation; step 5 gives a different depth and
        the full plant layout is unresolved.
  - id: mound-depth
    kind: descriptive
    statement: Step 5 instead specifies five seeds per mound at 5–7.5 cm depth.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 2, Plant Establishment, step 5; compare step 2
    quantity:
      property: reported_mound_sowing_depth
      min: 5
      max: 7.5
      unit: cm
      basis: Documented step-5 value with five seeds per mound; distinct from step 2, not averaged or
        adopted as a universal depth.
  - id: thinning
    kind: descriptive
    statement: Step 6 describes thinning about 1–2 weeks after germination to leave 3–4 healthy seedlings
      per mound.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 2, Plant Establishment, step 6
    quantity:
      property: reported_thinning_interval
      min: 1
      max: 2
      unit: week
      basis: After germination in the leaflet mound branch; retained stand 3–4 per mound, with mound spacing
        unresolved.
  - id: weeds
    kind: recommendation
    statement: Keep plants free of weeds, especially during the first six weeks after seedling emergence.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 3, Plant Care, first bullet
    quantity:
      property: early_weed_management_period
      value: 6
      unit: week
      basis: After seedling emergence, not sowing; source does not authorize neglecting weeds later.
  - id: water
    kind: recommendation
    statement: Provide adequate, even watering.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-pigeon2020
      relation: supports
      locator: PDF p. 3, Plant Care, second bullet
  - id: pick
    kind: recommendation
    statement: The Tobago pigeon-pea row in Home Gardening Tips directs the grower to snap pods off the
      stem.
    applicability:
      conditions: Trinidad and Tobago National Seed Drive 2020 guidance associated with the named Tobago
        Pigeon Peas selection; no current seed-lot or global suitability validation.
    evidence:
    - source_id: malf-garden2020
      relation: supports
      locator: PDF p. 5, table, Pigeon Peas (Tobago pigeon peas) row, Time to Harvest column
---

# Plan a Tobago pigeon-pea garden from ministry guidance

Use this guide with authenticated [Tobago Pigeon Peas](../cultivars/pigeon-pea-tobago.md), the [crop identity](../crops/pigeon-pea.md) and local seasonal advice. It preserves useful care instructions while exposing unresolved establishment choices. Do not start from these excerpts as a complete sowing recipe.

## Site and establishment decisions

<a id="site"></a>
The leaflet selects an open, sunny site with well-drained soil.[^malf-pigeon2020]

<a id="depth-conflict"></a>
The leaflet gives two different sowing depths in the same numbered sequence:

<a id="row-depth"></a>
Step 2 specifies 4 cm sowing depth and 0.5–1 m-wide rows.[^malf-pigeon2020]

<a id="mound-depth"></a>
Step 5 instead specifies five seeds per mound at 5–7.5 cm depth.[^malf-pigeon2020]

<a id="thinning"></a>
Step 6 describes thinning about 1–2 weeks after germination to leave 3–4 healthy seedlings per mound.[^malf-pigeon2020]

The text does not explicitly explain whether these are intended alternatives or a drafting error. Obtain a corrected, lot- and soil-specific method from the seed bank or extension service. Do not average the depths or combine the row dimension with an invented mound spacing. Within-row spacing, mound geometry and final population per area remain unresolved.

The separate general tips sheet contains another generic sowing instruction across several crops; it does not explicitly reconcile this crop leaflet. Generic guidance is not silently promoted to a correction. The leaflet also combines opposing wording around a daylight value. No numeric flowering threshold is adopted; use the [separately stated regional flowering context](../cultivars/pigeon-pea-tobago.md#flowering) while seeking clarification.

## Care of an established planting

<a id="weeds"></a>
Keep plants free of weeds, especially during the first six weeks after seedling emergence.[^malf-pigeon2020]

<a id="water"></a>
Provide adequate, even watering.[^malf-pigeon2020]

For an existing planting, keep track of emergence, weed competition and root-zone moisture. The water statement supplies no volume or timer; resolve these with soil, rainfall, drainage and actual delivery measurements. No drought-survival duration or blanket no-fertilizer prescription is inferred. A local soil/input plan is still needed.

Editorial investigation: if establishment is patchy, compare seed lot, actual placement, surface crusting, wet/dry areas and weed pressure before resowing. Uneven emergence alone does not identify the cause. Resolve the intended depth and layout first, then record the action and subsequent emergence rather than treating a correction as a demonstrated success.

## Harvest handoff

<a id="pick"></a>
The Tobago pigeon-pea row in Home Gardening Tips directs the grower to snap pods off the stem.[^malf-garden2020]

Choose green shelled seeds versus dry grain before judging readiness. The table's action supplies physical collection, but not a complete purpose-specific maturity test, cooking process or safe storage method. Ask the provider for matched readiness guidance before using a pod-size description as a food-stage criterion. Support the branch while handling pods as an editorial adaptation, and inspect for damage afterwards.

The existing [green-seed task](../procedures/harvest-green-pigeon-peas.md) and [dry-grain task](../procedures/harvest-dry-pigeon-peas.md) retain Kenyan provenance. They are comparisons, not evidence that all their timings and processing choices were tested with Tobago stock. No complete greenhouse, container, hydroponic, aquaponic or aeroponic route is established here. [Source inspection and repair priorities](../sources/pigeon-pea-tobago-research.md).


[^malf-pigeon2020]: [Trinidad and Tobago Ministry of Agriculture, Land and Fisheries — Pigeon Pea: A Step by Step Process for Home Gardening; National Seed Drive 2020](https://agriculture.gov.tt/wp-content/uploads/2020/05/How2Grow-PigeonPea-At-Home_compressed.pdf).
[^malf-garden2020]: [Trinidad and Tobago Ministry of Agriculture, Land and Fisheries — Home Gardening Tips; National Seed Drive 2020](https://agriculture.gov.tt/wp-content/uploads/2020/05/Home-Gardening-Tips_compressed.pdf).
