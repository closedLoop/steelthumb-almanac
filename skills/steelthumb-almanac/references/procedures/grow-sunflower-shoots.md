---
type: Procedure
title: Grow Black Oil sunflower shoots
description: One green-shoot substrate crop with gentle seed-coat handling.
status: draft
sources:
- id: jss-sunflower
  title: Johnny’s — Black Oil organic sunflower shoot seed, 2160SG
  resource: https://www.johnnyseeds.com/vegetables/shoots/sunflower-black-oil-organic-shoot-seed-2160SG.html
- id: jss-shoots
  title: Johnny’s — Shoots Production, revision January 8, 2026
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
- id: umd-micro
  title: Maryland Extension — Growing Microgreens and Baby Greens Indoors, May 8, 2026
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soak
    kind: recommendation
    statement: Soak seed for 8 hours, then discard the water.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Culture
    quantity:
      property: presoak_duration
      unit: h
      value: 8
      basis: Named supplier product instructions.
  - id: medium
    kind: recommendation
    statement: Use 1–1½ inches of soilless medium in the growing flat.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Culture
    quantity:
      property: medium_depth
      unit: in
      min: 1
      max: 1.5
      basis: Filled medium depth, not seed burial depth.
  - id: spacing
    kind: recommendation
    statement: Leave about ¼ inch of clear space around each seed.
    applicability:
      conditions: Supplier general shoot guidance applied to its Black Oil sunflower product.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 2
    quantity:
      property: seed_clearance
      unit: in
      value: 0.25
      basis: Clear space around seed; not centre spacing or a mass per tray.
  - id: cover
    kind: recommendation
    statement: Use a gently pressed nested flat as a contact cover; remove it when germination lifts it,
      usually after 2–3 days.
    applicability:
      conditions: Selected contact-cover branch; not an added experimental load.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 3
    quantity:
      property: covered_germination_period
      unit: day
      min: 2
      max: 3
      basis: Indicative interval; inspect actual emergence and cover lifting.
  - id: moisture
    kind: recommendation
    statement: Maintain moisture by misting or bottom-watering.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Culture
  - id: drain-air
    kind: recommendation
    statement: Drain excess catch-tray water and provide air movement around the crop.
    applicability:
      conditions: Moisture management, not a claim to make a suspect crop safe.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 5
  - id: hulls
    kind: recommendation
    statement: Gently brush or remove loose seed coats; exclude shoots whose coats do not release with
      gentle handling.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Culture — seed-coat paragraphs
  - id: stage
    kind: recommendation
    statement: Harvest Black Oil sunflower shoots at 3–4 inches or just before their first true leaves
      emerge.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Product description
    quantity:
      property: shoot_harvest_height
      unit: in
      min: 3
      max: 4
      basis: Product-specific description; true-leaf development is a separate readiness cue.
  - id: cut
    kind: recommendation
    statement: Cut shoots above the medium with a sharp knife or scissors and refrigerate the harvest.
    applicability:
      conditions: Johnny’s organic Black Oil shoot seed, product 2160SG; green shoots in a substrate tray.
    evidence:
    - source_id: jss-sunflower
      relation: supports
      locator: Harvest
  - id: early-nutrition
    kind: recommendation
    statement: Maryland’s early microgreen route requires no added fertilizer.
    applicability:
      conditions: General early-stage guidance transferred to this short sunflower-shoot route; not a
        supplier-specific feeding trial.
    evidence:
    - source_id: umd-micro
      relation: supports
      locator: Growing media
  relations:
  - predicate: applies_to
    target: /crops/sunflower-shoots.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow Black Oil sunflower shoots

Start with identified edible-shoot seed, clean drained growing flats and catch trays, a matching cover flat, fresh medium, growing light, suitable water and clean cutting tools. Record any nutrient charge in the medium. Follow the [water and handling guide](../guides/microgreen-water-and-handling.md) before production; these growing steps do not replace water verification or an appropriate equipment-cleaning process.

<a id="soak"></a>
Soak seed for 8 hours, then discard the water.[^jss-sunflower]

<a id="medium"></a>
Use 1–1½ inches of soilless medium in the growing flat.[^jss-sunflower]

<a id="spacing"></a>
Leave about ¼ inch of clear space around each seed.[^jss-shoots]

<a id="cover"></a>
Use a gently pressed nested flat as a contact cover; remove it when germination lifts it, usually after 2–3 days.[^jss-shoots]

Editorial sequence: drain the soaked seed, distribute it over moist medium, press it into contact and apply the selected cover. Inspect daily and remove the cover at the emergence/lifting cue. Then grow in light for green shoots. The product page describes an inverted tray with a lifting cue; the technical sheet explicitly describes a nested flat. This procedure selects the clearer contact-cover branch. Do not add the weights of an unrelated experiment.

<a id="moisture"></a>
Maintain moisture by misting or bottom-watering.[^jss-sunflower]

<a id="drain-air"></a>
Drain excess catch-tray water and provide air movement around the crop.[^jss-shoots]

<a id="hulls"></a>
Gently brush or remove loose seed coats; exclude shoots whose coats do not release with gentle handling.[^jss-sunflower]

<a id="stage"></a>
Harvest Black Oil sunflower shoots at 3–4 inches or just before their first true leaves emerge.[^jss-sunflower]

<a id="cut"></a>
Cut shoots above the medium with a sharp knife or scissors and refrigerate the harvest.[^jss-sunflower]

<a id="early-nutrition"></a>
Maryland’s early microgreen route requires no added fertilizer.[^umd-micro]

## Follow-up and harvest

Inspect hull retention as the cotyledons expand. Use clean hands or a clean tool for gentle brushing. Stop pulling when it damages a shoot and exclude the affected shoot rather than tearing the leaves. This does not diagnose fungal growth or establish that a discolored plant is edible.

The species-specific product description supplies the selected harvest endpoint. Its generic harvest paragraph gives a wider height range; do not wait for that upper limit if true leaves have begun emerging. Keep medium, roots, attached seed and debris out of the cut batch. Label seed lot, sowing date, harvest date and observed stage. Refrigeration is not a defined safe storage period. The procedure ends after one cut; clean the trays and use fresh medium for the next crop as an editorial hygiene choice.

For uneven emergence, record distribution, retained moisture, seed condition and cover contact. For post-emergence collapse, inspect saturation, temperature and air movement. Mold or uncertain growth follows the shared guide's discard/restart branch; bottom-watering is not a treatment that makes a contaminated batch safe. Retain the failure record when comparing a new sowing.

Light intensity, photoperiod, indoor temperature, seed-mass density and medium-specific nutrient behavior remain incompletely specified. The early nutrient-free choice is a general extension transfer, not evidence for prolonged growth or recirculating systems. Consult local supplier/extension evidence to resolve these settings before scaling. [Crop](../crops/sunflower-shoots.md) · [Tray arrangement](../systems/indoor-microgreen-trays.md) · [Hydroponic evidence limits](../guides/sunflower-shoot-hull-evidence.md) · [Sources](../sources/sunflower-shoots-research.md).


[^jss-sunflower]: [Johnny’s — Black Oil organic sunflower shoot seed, 2160SG](https://www.johnnyseeds.com/vegetables/shoots/sunflower-black-oil-organic-shoot-seed-2160SG.html).
[^jss-shoots]: [Johnny’s — Shoots Production, revision January 8, 2026](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf).
[^umd-micro]: [Maryland Extension — Growing Microgreens and Baby Greens Indoors, May 8, 2026](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).
