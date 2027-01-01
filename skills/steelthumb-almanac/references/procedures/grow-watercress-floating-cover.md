---
type: Procedure
title: Grow watercress with a floating cover
description: Partial single-crop hydroponic route with explicit commissioning and food-safety prerequisites.
status: draft
sources:
- id: ctahr-watercress-vc7
  title: B. A. Kratky — Growing Direct-Seeded Watercress by Two Non-Circulating Hydroponic Methods, CTAHR
    VC-7, June 2015
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-7.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tank
    kind: recommendation
    statement: Use a tank at least 5.5 inches deep.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Tanks, page 6
    quantity:
      property: minimum_tank_depth
      unit: in
      value: 5.5
      basis: Tank depth, not initial solution depth.
  - id: float
    kind: recommendation
    statement: Float ½–1-inch extruded-polystyrene covers; immerse the lower 1–1½ inches of net pots.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Floating-Cover Method, page 5
    quantity:
      property: net_pot_immersion
      unit: in
      min: 1
      max: 1.5
      basis: Lower pot portion in floating-cover branch; cover thickness separately in statement.
  - id: sow
    kind: recommendation
    statement: Surface-sow 10–20 seeds per 2-inch net pot filled with peat–perlite medium.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Planting Density, page 8; Propagating Watercress From Seed, page 13
    quantity:
      property: seeds_per_net_pot
      unit: seed
      min: 10
      max: 20
      basis: Per 2-inch net pot; seeds are uncovered.
  - id: nutrient
    kind: recommendation
    statement: Prepare complete hydroponic fertilizer according to its manufacturer; monitor solution
      pH, generally 5.5–6.5.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Fertilizer, page 9; pH, page 12
    quantity:
      property: nutrient_solution_pH
      unit: pH
      min: 5.5
      max: 6.5
      basis: General non-circulating guidance, not a tested universal optimum.
  - id: harvest
    kind: recommendation
    statement: Cut 8–12-inch stems with scissors; retain at least 2 inches of tank solution.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Harvesting, page 15; Floating-Cover Method, page 5
    quantity:
      property: harvest_stem_length
      unit: in
      min: 8
      max: 12
      basis: Stem length, not retained stubble; minimum remaining solution depth separately in statement.
  - id: reset
    kind: recommendation
    statement: Clean the tank and replace its solution before replanting.
    applicability:
      conditions: CTAHR VC-7 (2015), floating-cover watercress method developed in Hawaii; not an aquaponic
        or aeroponic protocol.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: Floating-Cover Method, page 5; After Harvesting, page 17
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Grow watercress with a floating cover

## Scope and prerequisites

This draft selects the floating-cover branch and a single harvest followed by reset. It is a distinct route from [potting-mix culture](establish-watercress-container.md). It is **partial until the setup inputs below are resolved**; no edible-production commissioning or field validation is claimed.

Before starting, obtain labeled Nasturtium officinale seed, suitable tank/cover/net-pot materials, a complete hydroponic nutrient product with usable dilution instructions, pH measurement equipment and a documented water supply. Resolve actual material suitability with suppliers; a generic construction-material name does not certify the purchased product for this use. The nutrient product must provide mixing and correction directions for the actual source water. The [matched stock-preparation task](prepare-watercress-nutrient-stocks.md) now documents the bulletin’s named concentrate recipe and initial-fill volume dose, conditional on ingredient and source-water verification; present-product suitability remains unverified. No EC target is supplied here: the source prints abbreviated conductivity units, and their measurement basis needs clarification before importing a meter setting.

Use the [nominal-panel layout and floating-fit checks](lay-out-watercress-floating-cover.md) before cutting the cover. Exact source coordinates are now documented; adaptation to a smaller tank and an optimum stocking density remain unestablished. Ensure the cover can move vertically without catching. This is an editorial commissioning check, not a tested tank design. Confirm structural support for the filled tank before filling it.

## Supported steps

<a id="tank"></a>
Use a tank at least 5.5 inches deep.[^ctahr-watercress-vc7]

<a id="float"></a>
Float ½–1-inch extruded-polystyrene covers; immerse the lower 1–1½ inches of net pots.[^ctahr-watercress-vc7]

<a id="sow"></a>
Surface-sow 10–20 seeds per 2-inch net pot filled with peat–perlite medium.[^ctahr-watercress-vc7]

<a id="nutrient"></a>
Prepare complete hydroponic fertilizer according to its manufacturer; monitor solution pH, generally 5.5–6.5.[^ctahr-watercress-vc7]

<a id="harvest"></a>
Cut 8–12-inch stems with scissors; retain at least 2 inches of tank solution.[^ctahr-watercress-vc7]

<a id="reset"></a>
Clean the tank and replace its solution before replanting.[^ctahr-watercress-vc7]

## Commission, observe and investigate

Editorial checklist: test the assembled tank for leakage and confirm that the medium wets at the seed surface before sowing. Record the nutrient product, dilution, actual fill volume, water source, pot arrangement, dates and pH readings. Record the growing site's air and solution temperatures; a complete local climate-control specification remains missing.

Inspect water level, float movement, wetting, emergence and roots. If the medium dries, distinguish a jammed cover or lost water from a failure of the chosen medium to wick. Repair the physical fault and observe new growth. If pH seems abnormal, check the instrument before following the nutrient manufacturer's correction instructions; no acid/base dose is inferred here. Compare with the [existing leaf-pest checks](care-for-watercress-container.md#pests) when damage is on leaves. Root disease, mosquitoes or unexplained decline need an applicable local diagnosis/control method before continuing this route; no pesticide or fish addition is prescribed.

Harvest instructions describe physical cutting, not safe raw consumption. Apply the [watercress food boundary](harvest-watercress.md#raw-risk). A documented water-quality, pest-exclusion, equipment-cleaning and produce-handling plan remains necessary; rinse frequency, clear water and vigorous growth do not establish those controls. Obtain a suitable cleaning product's current label before reset; no disinfectant concentration or contact time is established here.

Do not transfer these settings to lettuce, fish systems, aeroponic chambers or the separately described suspended-pot route. Repeated ratoon harvest, yield forecasting, cooling, lighting and nutrient recycling remain separate research tasks.

[Crop](../crops/watercress.md) · [Sources](../sources/watercress-research.md).


[^ctahr-watercress-vc7]: [B. A. Kratky — Growing Direct-Seeded Watercress by Two Non-Circulating Hydroponic Methods, CTAHR VC-7, June 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-7.pdf).
