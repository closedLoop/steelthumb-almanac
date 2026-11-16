---
type: Procedure
title: Establish frost-tender ice plant in lean drained media or low-salt hydroponics
description: Raise Mesembryanthemum crystallinum seedlings in warm light media, establish in lean drained soil or rockwool/DWC before applying 50 to 100 mM NaCl, balance nitrate-to-ammonium ratios carefully, and prevent invasive Carpobrotus confusion or escape.
status: draft
sources:
- id: rhs-ice-plant
  title: RHS Plant Finder — Mesembryanthemum crystallinum (ice plant)
  resource: https://www.rhs.org.uk/plants/141386/mesembryanthemum-crystallinum/details
- id: pmc9497535
  title: 'Xia et al. (2022) — Sensory Evaluation of Common Ice Plant (Mesembryanthemum crystallinum L.) in Response to Sodium Chloride Concentration in Hydroponic Nutrient Solution'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9497535/
- id: pmc10427017
  title: 'Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: ucanr-carpobrotus
  title: UC ANR — Invasive Spotlight Highway Iceplant (Carpobrotus edulis)
  resource: https://ucanr.edu/blog/pests-urban-landscape/article/invasive-spotlight-highway-iceplant
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: warm-lean-establishment
    kind: recommendation
    statement: Start frost-tender Mesembryanthemum crystallinum seeds warm (~20 °C day/night in hydroponic starts or 26/21 °C in warm glasshouses) and wait 4 to 6 weeks—around the four-to-five true-leaf stage—before adding NaCl, using either sharply drained lean 1:1:1 peat/perlite/vermiculite pots (2 plants per 2 L pot, watered every second day to drainage) or rockwool-to-DWC troughs in full light (16 h photoperiod indoors).
    quantity:
      property: seedling_stage_before_salting
      min: 4
      max: 6
      unit: weeks
    applicability:
      conditions: Frost-free outdoor sandy gardens, alpine containers, and greenhouse DWC nurseries.
    evidence:
    - source_id: pmc9497535
      relation: supports
      locator: Materials and Methods Section 2.1 (4 wk transplant, 4–5 leaves, 19.8/19.0 °C, 16 h)
    - source_id: pmc10427017
      relation: supports
      locator: Materials and Methods Exp 1 (2 L pot, 1:1:1 mix, 6 wk salting delay)
    - source_id: rhs-ice-plant
      relation: supports
      locator: Hardiness, sun, and lean well-drained soil
  - id: controlled-salinity-dosing
    kind: recommendation
    statement: Supply 50 to 100 mM NaCl after seedling establishment in hydroponics for juicy, mildly salted salad leaves; avoid pushing closed hydroponic feeds to 200 or 400 mM NaCl because excess salt reduces overall consumer liking, raises sourness and fishiness, and elevates shoot sodium above 900 to 1,679 mg/100 g FW.
    quantity:
      property: hydroponic_salinity_target
      min: 50
      max: 100
      unit: mM NaCl
    applicability:
      conditions: Hydroponic DWC nutrient solutions maintained around pH 5.5–6.0 (40 mg N/L to 150 mg N/L).
    evidence:
    - source_id: pmc9497535
      relation: supports
      locator: Section 4 Discussion (0.05–0.10 M target vs >=0.20 M rejection)
    - source_id: pmc10427017
      relation: supports
      locator: Exp 2 Yoshida pH 5.5–6.0 & Exp 1 biomass (100–200 mM)
  - id: nitrogen-form-management
    kind: recommendation
    statement: Maintain predominantly nitrate nutrition (100:0 or 75:25 NO3-:NH4+ at pH 5.5–6.0) when prioritizing shoot yield in freshwater or light saline beds; avoid full ammonium substitution unless intentionally trading >45% fresh biomass loss for lower soluble oxalate (down from ~80 mg/g DW toward 28.8 mg/g DW).
    applicability:
      conditions: Hydroponic and soilless fertigation programs balancing productivity against oxalate reduction.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Abstract & Experiment 2 Results (NO3- vs NH4+ trade-off)
  - id: site-containment-hygiene
    kind: recommendation
    statement: Keep frost-tender M. crystallinum strictly separate from perennial highway iceplant (Carpobrotus edulis), and clear spent plants before seed-capsule shedding in warm frost-free coastal regions so volunteer seedlings do not colonize adjacent disturbed dunes or dry sandy margins.
    applicability:
      conditions: Coastal California, Mediterranean-climate hillsides, and open outdoor beds.
    evidence:
    - source_id: ucanr-carpobrotus
      relation: supports
      locator: Highway iceplant distinction & coastal weed vigilance
    - source_id: rhs-ice-plant
      relation: supports
      locator: Frost-tender annual/biennial outdoor limits
  relations:
  - predicate: applies_to
    target: /crops/ice-plant-culinary.md
---

# Establish frost-tender ice plant in lean drained media or low-salt hydroponics

Establish true [ice plant culinary](../crops/ice-plant-culinary.md) (*Mesembryanthemum crystallinum*) cleanly under frost-free lean drainage or `pH 5.5–6.0` hydroponics while withholding salt until sturdy roots and true leaves form.

## Warm start and drainage before salting

<a id="warm-lean-establishment"></a>
Start frost-tender *Mesembryanthemum crystallinum* seeds warm (~20 °C day/night in hydroponic starts[^pmc9497535] or 26/21 °C in warm glasshouses) and wait 4 to 6 weeks—around the four-to-five true-leaf stage—before adding NaCl, using either sharply drained lean `1:1:1` peat/perlite/vermiculite pots (2 plants per 2 L pot, watered every second day to drainage)[^pmc10427017] or rockwool-to-DWC troughs in full light (16 h photoperiod indoors).[^pmc9497535][^rhs-ice-plant]

## Salt dosing and nitrogen balance

<a id="controlled-salinity-dosing"></a>
Supply 50 to 100 mM NaCl after seedling establishment in hydroponics for juicy, mildly salted salad leaves; avoid pushing closed hydroponic feeds to 200 or 400 mM NaCl because excess salt reduces overall consumer liking, raises sourness and fishiness, and elevates shoot sodium above 900 to 1,679 mg/100 g FW.[^pmc9497535][^pmc10427017]

<a id="nitrogen-form-management"></a>
Maintain predominantly nitrate nutrition (`100:0` or `75:25` `NO3-:NH4+` at pH `5.5–6.0`) when prioritizing shoot yield in freshwater or light saline beds; avoid full ammonium substitution unless intentionally trading steep fresh-biomass loss for lower soluble oxalate (down from ~80 mg/g DW toward 28.8 mg/g DW).[^pmc10427017]

## Coastal lookalikes and cleanup

<a id="site-containment-hygiene"></a>
Keep frost-tender *M. crystallinum* strictly separate from perennial highway iceplant (*Carpobrotus edulis*),[^ucanr-carpobrotus] and clear spent plants before seed-capsule shedding in warm frost-free coastal regions so volunteer seedlings do not colonize adjacent disturbed dunes or dry sandy margins.[^rhs-ice-plant]

[^rhs-ice-plant]: [RHS Plant Finder — Mesembryanthemum crystallinum (ice plant)](https://www.rhs.org.uk/plants/141386/mesembryanthemum-crystallinum/details).
[^pmc9497535]: [Xia et al. (2022) — Sensory Evaluation of Common Ice Plant (Mesembryanthemum crystallinum L.) in Response to Sodium Chloride Concentration in Hydroponic Nutrient Solution](https://pmc.ncbi.nlm.nih.gov/articles/PMC9497535/).
[^pmc10427017]: [Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^ucanr-carpobrotus]: [UC ANR — Invasive Spotlight Highway Iceplant (Carpobrotus edulis)](https://ucanr.edu/blog/pests-urban-landscape/article/invasive-spotlight-highway-iceplant).
