---
type: Procedure
title: Grow broccoli microgreens in coir trays
description: One indoor broccoli microgreen crop using USU settings and explicit general-care additions.
status: draft
sources:
- id: usu-micro
  title: Stephen Beck, USU Extension — Grow Your Own Microgreens, updated January 2026
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
- id: umd-micro
  title: University of Maryland Extension — Growing Microgreens and Baby Greens Indoors, updated May 8,
    2026
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: coir
    kind: recommendation
    statement: Premoisten coir until damp but not dripping when squeezed; use 2 quarts in a drained 1020
      tray.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 1 — Prepare to Grow, steps 1–2
    quantity:
      property: coir_volume
      unit: US qt
      value: 2
      basis: US publication recipe per nominal 1020 tray; volume, not medium depth.
  - id: initial-water
    kind: recommendation
    statement: Set the coir tray over 2 cups of water and discard any water remaining below after 30 minutes.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 1 — Prepare to Grow, steps 3–5
    quantity:
      property: initial_bottom_water
      unit: US cup
      value: 2
      basis: Initial wetting per 1020 tray; drain after 30 minutes, not a daily dose.
  - id: seed-rate
    kind: recommendation
    statement: Sow 28 g of broccoli seed per 1020 tray without presoaking.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 1 — Table 1, broccoli row
    quantity:
      property: seed_mass_per_tray
      unit: g
      value: 28
      basis: Per nominal 1020 tray; USU broccoli starting rate, not a universal optimum.
  - id: weight
    kind: recommendation
    statement: Distribute seed evenly and cover with a tray directly on the medium, weighted with 2–5
      lb.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 2 — Plant Seeds
    quantity:
      property: cover_weight
      unit: lb
      min: 2
      max: 5
      basis: Weight on the contact cover during initial rooting.
  - id: dark
    kind: recommendation
    statement: Broccoli has a 2–4-day covered period; use contact pressure for its first half, then invert
      the cover above the seedlings.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF pp. 1–2 — Table 1 broccoli row; Germinate in the Dark
    quantity:
      property: covered_period
      unit: day
      min: 2
      max: 4
      basis: Covered period after sowing; inspect rooting before removing contact pressure.
  - id: root-check
    kind: recommendation
    statement: Remove the contact tray when roots are visibly entering the medium.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 2 — Germinate in the Dark
  - id: temperature
    kind: recommendation
    statement: USU gives 74°F for germination, then 72°F during lights-on and 68°F during lights-off.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 1 — General Guidelines
    quantity:
      property: germination_temperature
      unit: degF
      value: 74
      basis: Source does not specify air versus medium sensor; later light/dark settings retained in statement.
  - id: light
    kind: recommendation
    statement: After the covered phase, provide 18 hours of light per day.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 2 — Turn On the Lights
    quantity:
      property: daily_light_duration
      unit: h
      value: 18
      basis: USU growth phase; intensity and fixture distance remain separate inputs.
  - id: water
    kind: recommendation
    statement: Mist initially, then bottom-water as needed; keep the medium moist without saturation.
    applicability:
      conditions: Editorial transfer of general microgreen care into the USU broccoli coir route.
    evidence:
    - source_id: umd-micro
      relation: supports
      locator: Moisture
  - id: nutrition
    kind: recommendation
    statement: Maryland’s early microgreen route uses no added fertilizer.
    applicability:
      conditions: General early-harvest recommendation applied to this coir route; not a comparison trial.
    evidence:
    - source_id: umd-micro
      relation: supports
      locator: Growing media
  - id: air
    kind: recommendation
    statement: Provide gentle air movement around the crop.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 2 — Airflow
  - id: stage
    kind: recommendation
    statement: USU harvest readiness begins at the appearance of the first true leaves, or earlier.
    applicability:
      conditions: USU home tray guidance applied to its listed broccoli crop; not a cultivar trial.
    evidence:
    - source_id: usu-micro
      relation: supports
      locator: PDF p. 2 — Harvest
  - id: cut
    kind: recommendation
    statement: Cut stems above the medium with clean, sharp scissors or a knife.
    applicability:
      conditions: Physical harvest action applied at the selected USU early-leaf stage.
    evidence:
    - source_id: umd-micro
      relation: supports
      locator: Harvesting microgreens, step 1
  - id: finish
    kind: recommendation
    statement: Wash the trays after harvest and start the next crop from seed; these harvested seedlings
      do not regrow.
    applicability:
      conditions: Single microgreen harvest; not the repeat-cut baby-green route.
    evidence:
    - source_id: umd-micro
      relation: supports
      locator: Harvesting microgreens, steps 3–4
  relations:
  - predicate: applies_to
    target: /crops/broccoli-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow broccoli microgreens in coir trays

Use identified broccoli microgreen seed, a scale, a drained 1020 growing tray, a solid catch tray, clean coir, a cover tray and stable cover weight, suitable light/timer, a thermometer, water and clean cutting tools. The nominal tray category is about 10 × 20 inches; record the actual planted footprint. Follow the [water and handling guide](../guides/microgreen-water-and-handling.md) before starting. Clean or sanitize equipment using appropriate product instructions; this procedure invents no sanitizer concentration.

## Sow and establish

<a id="coir"></a>
Premoisten coir until damp but not dripping when squeezed; use 2 quarts in a drained 1020 tray.[^usu-micro]

<a id="initial-water"></a>
Set the coir tray over 2 cups of water and discard any water remaining below after 30 minutes.[^usu-micro]

<a id="seed-rate"></a>
Sow 28 g of broccoli seed per 1020 tray without presoaking.[^usu-micro]

<a id="weight"></a>
Distribute seed evenly and cover with a tray directly on the medium, weighted with 2–5 lb.[^usu-micro]

<a id="dark"></a>
Broccoli has a 2–4-day covered period; use contact pressure for its first half, then invert the cover above the seedlings.[^usu-micro]

<a id="root-check"></a>
Remove the contact tray when roots are visibly entering the medium.[^usu-micro]

Inspect daily rather than holding the contact weight on a developed canopy simply to complete a timer. The contact-to-raised-cover transition follows rooting; keep the weight stable and remove it with the contact cover. This is not a sealed plastic humidity-bag protocol. No extra seed-covering depth is specified.

## Grow and harvest

<a id="temperature"></a>
USU gives 74°F for germination, then 72°F during lights-on and 68°F during lights-off.[^usu-micro]

<a id="light"></a>
After the covered phase, provide 18 hours of light per day.[^usu-micro]

<a id="water"></a>
Mist initially, then bottom-water as needed; keep the medium moist without saturation.[^umd-micro]

<a id="nutrition"></a>
Maryland’s early microgreen route uses no added fertilizer.[^umd-micro]

<a id="air"></a>
Provide gentle air movement around the crop.[^usu-micro]

<a id="stage"></a>
USU harvest readiness begins at the appearance of the first true leaves, or earlier.[^usu-micro]

<a id="cut"></a>
Cut stems above the medium with clean, sharp scissors or a knife.[^umd-micro]

<a id="finish"></a>
Wash the trays after harvest and start the next crop from seed; these harvested seedlings do not regrow.[^umd-micro]

Editorial follow-up: check medium moisture and catch-tray water each day, ventilate covers during inspection, and log actual temperature and light conditions. The early nutrient-free route ends at young shoots; do not extend it into a baby-leaf crop without a nutrient plan. The USU light duration is retained rather than averaged with Maryland's alternative.

Select the first-visible-true-leaf stage for this attempt and cut without including medium or roots. Keep seed-lot, sowing and harvest dates with the batch. Handle for immediate use or storage according to the [shared guide](../guides/microgreen-water-and-handling.md); this task supplies no refrigerated shelf-life guarantee. Use fresh medium for the next attempt as an editorial hygiene choice.

## Investigate uneven growth or collapse

Record whether seeds failed to emerge, roots failed to enter the medium, or emerged seedlings collapsed. Check seed distribution, cover contact, pooled water, saturated patches, heat and air movement. Correct a documented moisture or cover problem and observe remaining growth; this does not prove disease was cured. For mold or uncertain growth, follow the shared guide's discard-and-restart branch rather than declaring a suspect crop edible. Do not infer microbial safety from healthy appearance.

## Scope and unresolved settings

This is an explicit synthesis: USU owns coir amount, broccoli density, covered stages and environment; Maryland supplies ongoing watering, early nutrition and cutting actions. Their generic density, lighting and harvest endpoints differ. No experiment establishing the combined route's yield has been inspected. Temperature sensor location, light intensity, cultivar-specific density and commercial water controls remain unresolved. The [tray system](../systems/indoor-microgreen-trays.md) is shared infrastructure; it does not override these source-specific settings.

[Stage profile](../crops/broccoli-microgreens.md) · [Heading broccoli](../crops/broccoli.md) · [Sources](../sources/broccoli-microgreens-research.md).


[^usu-micro]: [Stephen Beck, USU Extension — Grow Your Own Microgreens, updated January 2026](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf).
[^umd-micro]: [University of Maryland Extension — Growing Microgreens and Baby Greens Indoors, updated May 8, 2026](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).
