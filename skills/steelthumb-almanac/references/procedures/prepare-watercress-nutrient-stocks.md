---
type: Procedure
title: Prepare matched watercress nutrient stocks
description: CTAHR’s named two-stock preparation, final-volume control and separate dilution handoff.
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
  - id: base
    kind: recommendation
    statement: Stock A uses one pound of Chem-Gro 8-15-36 per gallon of final stock solution.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 9, Fertilizer, small-batch Stock A instructions
    quantity:
      property: stock_a_base_mass_per_final_volume
      value: 1
      unit: lb/gal
      basis: Mass per gallon of final stock, not per gallon of starting water or growing-tank solution;
        retain the source gallon measure and confirm the measuring equipment.
  - id: magnesium
    kind: recommendation
    statement: Stock A also uses 0.6 pound of magnesium sulfate (Epsom salts) per gallon of final stock
      solution.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 9, Fertilizer, small-batch Stock A instructions
    quantity:
      property: stock_a_magnesium_sulfate_mass_per_final_volume
      value: 0.6
      unit: lb/gal
      basis: Mass per gallon of final stock, not per gallon of starting water or growing-tank solution;
        retain the source gallon measure and confirm the measuring equipment.
  - id: calcium
    kind: recommendation
    statement: Stock B uses one pound of solution-grade calcium nitrate per gallon of final stock solution.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: pp. 9–10, Stock B instructions
    quantity:
      property: stock_b_calcium_nitrate_mass_per_final_volume
      value: 1
      unit: lb/gal
      basis: Mass per gallon of final stock, not per gallon of starting water or growing-tank solution;
        retain the source gallon measure and confirm the measuring equipment.
  - id: final-volume
    kind: recommendation
    statement: Dissolve the ingredients before topping each stock up to its marked final volume.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 10, first full paragraph
  - id: tools
    kind: recommendation
    statement: Keep a separate labeled measuring cup and stirring rod for each stock.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 10, stock handling paragraph
  - id: separate
    kind: recommendation
    statement: Keep concentrated A and B separate; combining them can precipitate nutrients.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 10, concentrated-stock reaction paragraph
  - id: dilute
    kind: recommendation
    statement: Add each stock separately to the growing-tank water and stir the diluted solution.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 10, concentrated-stock reaction paragraph
  - id: ec-limit
    kind: descriptive
    statement: An EC reading does not distinguish individual nutrient ions or rule out a deficiency.
    applicability:
      conditions: CTAHR VC-7 (2015) named Chem-Gro 8-15-36, Epsom-salt and solution-grade calcium-nitrate
        stock method for non-circulating watercress; only after matching actual ingredient specifications.
        Not a substitute-product formula or ready-to-use root solution.
    evidence:
    - source_id: ctahr-watercress-vc7
      relation: supports
      locator: p. 10, EC meter paragraph
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Prepare matched watercress nutrient stocks

This task documents the named formulation in CTAHR’s 2015 [watercress](../crops/watercress.md) bulletin. Before mixing, match the actual fertilizer analysis, magnesium-sulfate material and soluble calcium-nitrate grade with the supplier. Follow current product handling instructions. A different brand carrying the same N–P–K numbers is not verified as interchangeable. If the match or product directions cannot be established, use a complete manufacturer-supported program instead of executing this recipe.

Have two suitable clean stock containers with lids, a scale, volume measure, separate cups and stirrers, labels and suitable water. Confirm vessel compatibility with the product supplier. The procedure ends with separately prepared stocks: resolving the final tank dose, source-water chemistry and monitoring plan remains necessary before using them on plants. Do not immerse roots in these concentrates.

## Prepare separate stocks to final volume

Label containers A and B and mark the intended final volume using measured water, then remove some water to leave room for dissolution. This follows the bulletin’s volume-marking method; no arbitrary container capacity or smaller-batch solubility limit is inferred.

<a id="base"></a>Stock A uses one pound of Chem-Gro 8-15-36 per gallon of final stock solution.[^ctahr-watercress-vc7]

<a id="magnesium"></a>Stock A also uses 0.6 pound of magnesium sulfate (Epsom salts) per gallon of final stock solution.[^ctahr-watercress-vc7]

<a id="calcium"></a>Stock B uses one pound of solution-grade calcium nitrate per gallon of final stock solution.[^ctahr-watercress-vc7]

<a id="final-volume"></a>Dissolve the ingredients before topping each stock up to its marked final volume.[^ctahr-watercress-vc7]

Use the same intended final volume for each stock when scaling this paired recipe. Record the actual ingredient names, lot/analysis, masses, final volumes and date. Keep mass and liquid-volume units distinct. A volume mark reached before adding solids is not the final prepared volume.

## Keep stocks separate and plan the tank handoff

<a id="tools"></a>Keep a separate labeled measuring cup and stirring rod for each stock.[^ctahr-watercress-vc7]

<a id="separate"></a>Keep concentrated A and B separate; combining them can precipitate nutrients.[^ctahr-watercress-vc7]

<a id="dilute"></a>Add each stock separately to the growing-tank water and stir the diluted solution.[^ctahr-watercress-vc7]

<a id="ec-limit"></a>An EC reading does not distinguish individual nutrient ions or rule out a deficiency.[^ctahr-watercress-vc7]

The dilution statement is a handling sequence, not a dose. Before transferring stock, confirm the actual tank water volume and the matched product’s dilution plan. The existing [floating-cover task](grow-watercress-floating-cover.md#nutrient) retains pH monitoring; the source’s abbreviated EC units remain unresolved here, so no numerical EC target or concentrate-to-tank dose is adopted.

If solids remain or a mixed solution clouds, stop the plant-use handoff and check ingredient identity, final volume, dissolution and accidental mixing of concentrates with the supplier. Do not compensate by adding more fertilizer or infer a nutrient balance from EC alone. Record the assessment and the outcome of any corrected preparation. This is a diagnostic referral, not a validated recovery method.

Prepared stock life, storage temperature, disposal, tank sanitation and food-production commissioning are not established by this task. The [source comparison](../sources/watercress-nutrient-stocks-research.md) records what was and was not verified. No stock batch or crop outcome has been supplied.

[^ctahr-watercress-vc7]: [B. A. Kratky — Growing Direct-Seeded Watercress by Two Non-Circulating Hydroponic Methods, CTAHR VC-7, June 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-7.pdf).
