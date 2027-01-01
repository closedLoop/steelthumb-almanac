---
type: Procedure
title: Grow Dwarf Grey Sugar pea shoots in trays
description: One green-shoot tray crop; supplier-specific soaking with its general sowing guidance.
status: draft
sources:
- id: jss-dgs
  title: Johnny’s — Dwarf Grey Sugar pea shoot seed, product 2206S
  resource: https://www.johnnyseeds.com/vegetables/shoots/pea-dwarf-grey-sugar-shoot-seed-2206S.html
- id: jss-shoots
  title: Johnny’s — Shoots Production, revision January 8, 2026
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soak
    kind: recommendation
    statement: Soak seed for 8 hours and discard the soak water.
    applicability:
      conditions: Johnny’s Dwarf Grey Sugar shoot-seed directions.
    evidence:
    - source_id: jss-dgs
      relation: supports
      locator: Culture
    quantity:
      property: presoak_duration
      unit: h
      value: 8
      basis: Named shoot-seed product; not the general tech sheet’s longer range.
  - id: medium
    kind: recommendation
    statement: Fill flats with 1–1½ inches of soilless medium.
    applicability:
      conditions: Johnny’s Dwarf Grey Sugar shoot-seed directions.
    evidence:
    - source_id: jss-dgs
      relation: supports
      locator: Culture
    quantity:
      property: medium_depth
      unit: in
      min: 1
      max: 1.5
      basis: Depth of filled medium, not sowing depth.
  - id: spacing
    kind: recommendation
    statement: Leave approximately ¼ inch of space around each seed.
    applicability:
      conditions: General supplier shoot guidance applied to its Dwarf Grey Sugar product.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 2
    quantity:
      property: seed_clearance
      unit: in
      value: 0.25
      basis: Space around seeds; not centre-to-centre spacing or grams per tray.
  - id: cover
    kind: recommendation
    statement: Press a nested flat gently onto the sown surface; remove it after germination lifts it,
      generally within 2–3 days.
    applicability:
      conditions: Chosen nested-contact-cover branch; monitor actual emergence.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 3
    quantity:
      property: cover_duration
      unit: day
      min: 2
      max: 3
      basis: Indicative covered period; emergence/lifting is the removal cue.
  - id: moisture
    kind: recommendation
    statement: Keep the sowing moist by misting or bottom-watering.
    applicability:
      conditions: Johnny’s Dwarf Grey Sugar shoot-seed directions.
    evidence:
    - source_id: jss-dgs
      relation: supports
      locator: Culture
  - id: drain
    kind: recommendation
    statement: Drain excess catch-tray water and provide air circulation.
    applicability:
      conditions: Preventive moisture/air management; not proof a mold-affected crop is edible.
    evidence:
    - source_id: jss-shoots
      relation: supports
      locator: PDF p. 1 — Growing Instructions, step 5
  - id: size
    kind: recommendation
    statement: The Dwarf Grey Sugar product description specifies harvest at 3–5 inches.
    applicability:
      conditions: Johnny’s Dwarf Grey Sugar shoot-seed directions.
    evidence:
    - source_id: jss-dgs
      relation: supports
      locator: Product description
    quantity:
      property: shoot_height_at_harvest
      unit: in
      min: 3
      max: 5
      basis: Selected product-description branch; generic harvest paragraph says 3–6 inches.
  - id: cut
    kind: recommendation
    statement: Cut shoots just above the medium with a sharp knife or scissors, then refrigerate the harvested
      crop.
    applicability:
      conditions: Johnny’s Dwarf Grey Sugar shoot-seed directions.
    evidence:
    - source_id: jss-dgs
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/pea-shoots.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow Dwarf Grey Sugar pea shoots in trays

Use identified Dwarf Grey Sugar shoot seed, clean drained flats and catch trays, fresh soilless medium, a cover flat, suitable growing light, water and clean cutting tools. Record medium composition and any included nutrient charge. Follow the [water and handling guide](../guides/microgreen-water-and-handling.md); a seed label does not establish microbial safety.

<a id="soak"></a>
Soak seed for 8 hours and discard the soak water.[^jss-dgs]

<a id="medium"></a>
Fill flats with 1–1½ inches of soilless medium.[^jss-dgs]

<a id="spacing"></a>
Leave approximately ¼ inch of space around each seed.[^jss-shoots]

<a id="cover"></a>
Press a nested flat gently onto the sown surface; remove it after germination lifts it, generally within 2–3 days.[^jss-shoots]

<a id="moisture"></a>
Keep the sowing moist by misting or bottom-watering.[^jss-dgs]

<a id="drain"></a>
Drain excess catch-tray water and provide air circulation.[^jss-shoots]

<a id="size"></a>
The Dwarf Grey Sugar product description specifies harvest at 3–5 inches.[^jss-dgs]

<a id="cut"></a>
Cut shoots just above the medium with a sharp knife or scissors, then refrigerate the harvested crop.[^jss-dgs]

Editorial sequence: drain the soaked seed, distribute it over the prepared moist medium, and apply the selected nested cover. Inspect emergence daily. Remove the cover at its lifting cue and grow in light for green shoots. This route does not add a weighted blackout period or retain darkness for blanching. Check moisture in the medium and discard standing catch water. Use a light fixture suited to seedlings and observe actual growth. The supplier leaves light intensity, photoperiod and indoor temperature setpoints unspecified; a separate [general pea-tray environment task](manage-pea-tray-environment.md) supplies extension settings with explicit limits on combining them with this named route. Read that task before sowing if choosing its environment settings.

The product page calls its cover inverted but also describes seedlings lifting it. The technical sheet clearly describes a nested contact flat; that branch is selected here rather than silently treating both orientations as identical. The product's eight-hour soak is retained rather than averaging it with the technical sheet's wider range. Its generic harvest paragraph extends to six inches; the selected product description and chart stop at five.

## Harvest and investigate

Support shoots while cutting and keep roots, seed remnants and medium out of the collected greens. This task ends after one cut; it makes no regrowth promise for stems clipped close to the medium. Label lot and harvest date. Refrigeration guidance does not establish a safe holding time or packaging validation.

If germination is patchy, record seed distribution, moisture and lot performance. If emerged shoots collapse or growth becomes suspect, check saturation, cover removal, heat and airflow; use the shared guide's mold/uncertain-growth disposition. Improving airflow does not make a contaminated batch safe. Compare the next sowing while retaining the failed record.

A complete nutrient prescription and quantitative controlled-environment design remain gaps. Consult medium/supplier instructions before adding feed; field nitrogen-fixation guidance is not a tray fertilizer rule. [Crop](../crops/pea-shoots.md) · [Named material](../cultivars/dwarf-grey-sugar-pea-shoots.md) · [Tray arrangement](../systems/indoor-microgreen-trays.md) · [Sources](../sources/pea-shoots-research.md).


[^jss-dgs]: [Johnny’s — Dwarf Grey Sugar pea shoot seed, product 2206S](https://www.johnnyseeds.com/vegetables/shoots/pea-dwarf-grey-sugar-shoot-seed-2206S.html).
[^jss-shoots]: [Johnny’s — Shoots Production, revision January 8, 2026](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf).
