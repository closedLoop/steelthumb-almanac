---
type: Guide
title: 'Aeroponic lettuce: what the published systems establish'
description: Compare actual research methods and identify the missing inputs before choosing a home-growing
  protocol.
status: draft
sources:
- id: albornoz-aeroponics-2014
  title: Effect of different day and night nutrient solution concentrations on growth, photosynthesis,
    and leaf nitrate content of aeroponically grown lettuce — Albornoz, Lieth and González-Fuentes (2014)
  resource: https://www.scielo.cl/scielo.php?pid=S0718-58392014000200017&script=sci_arttext
- id: sahil-aeroponics-2026
  title: 'Aeroponic cultivation of lettuce: Unravelling varietal performance and trait interrelationships
    for enhanced productivity — Sahil et al. (2026)'
  resource: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0345258
- id: cip-aeroponics-2010
  title: Manual on quality seed potato production using aeroponics — Víctor Otazú, International Potato
    Center (2010)
  resource: https://cipotato.org/wp-content/uploads/2014/08/005447.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: davis-material
    kind: descriptive
    statement: The Davis experiment used Black Seeded Simpson loose-leaf lettuce, moving seedlings at
      two true leaves into its greenhouse aeroponic channels.
    applicability:
      conditions: Black Seeded Simpson lettuce; greenhouse experiments in Davis, California, 1 April–2
        June 2012; reported methods, not a home recipe.
    evidence:
    - source_id: albornoz-aeroponics-2014
      relation: supports
      locator: Materials and methods, opening paragraphs
    quantity:
      property: transplant_true_leaf_count
      unit: true leaf
      value: 2
      basis: Reported experimental stage, not a nursery age or universal transplant threshold.
  - id: davis-delivery
    kind: descriptive
    statement: The Davis system sprayed solution continuously from a 15 L reservoir, recirculating drainage
      while retaining a thin solution layer in the channel.
    applicability:
      conditions: Black Seeded Simpson lettuce; greenhouse experiments in Davis, California, 1 April–2
        June 2012; reported methods, not a home recipe.
    evidence:
    - source_id: albornoz-aeroponics-2014
      relation: supports
      locator: Materials and methods, apparatus description
    quantity:
      property: reservoir_volume
      unit: L
      value: 15
      basis: Reported reservoir per six-plant research unit; not a volume-per-plant recommendation.
  - id: davis-control
    kind: descriptive
    statement: The Davis constant-feed control used half-strength Hoagland solution with reported EC of
      1.2 dS/m.
    applicability:
      conditions: Black Seeded Simpson lettuce; greenhouse experiments in Davis, California, 1 April–2
        June 2012; reported methods, not a home recipe.
    evidence:
    - source_id: albornoz-aeroponics-2014
      relation: supports
      locator: Abstract; Nutrient solution treatments, D50/N50
    quantity:
      property: reported_control_ec
      unit: dS/m
      value: 1.2
      basis: Experimental control solution, not a nutrient recipe derived from EC.
  - id: davis-endpoint
    kind: descriptive
    statement: The Davis experiment harvested plants for measurement after 21 days in the aeroponic units.
    applicability:
      conditions: Black Seeded Simpson lettuce; greenhouse experiments in Davis, California, 1 April–2
        June 2012; reported methods, not a home recipe.
    evidence:
    - source_id: albornoz-aeroponics-2014
      relation: supports
      locator: Photosynthesis measurements; Plant growth measurements
    quantity:
      property: experimental_duration
      unit: day
      value: 21
      basis: Time in units after nursery; a research endpoint, not sowing-to-market maturity.
  - id: lucknow-material
    kind: descriptive
    statement: The Lucknow study compared Summer Star, Grand Rapid, Tango, Bingo and Black Rose lettuce
      in a controlled polyhouse.
    applicability:
      conditions: Five lettuce varieties in the ICAR-CISH Lucknow polyhouse experiment, 2021–2022; published
        2026; reported methods, not a universal operating target.
    evidence:
    - source_id: sahil-aeroponics-2026
      relation: supports
      locator: §§2.1–2.3
  - id: lucknow-cycle
    kind: descriptive
    statement: The Lucknow methods report one minute of nutrient mist every thirty minutes.
    applicability:
      conditions: Five lettuce varieties in the ICAR-CISH Lucknow polyhouse experiment, 2021–2022; published
        2026; reported methods, not a universal operating target.
    evidence:
    - source_id: sahil-aeroponics-2026
      relation: supports
      locator: §2.3, Lettuce growing system using aeroponic technology
    quantity:
      property: reported_mist_on_duration
      unit: minute
      value: 1
      basis: Reported event every 30 minutes; not 30 minutes explicitly off, and no transferable nozzle
        specification.
  - id: lucknow-root-temperature
    kind: descriptive
    statement: The Lucknow study reports nutrient-solution temperature maintained at 15–18 °C.
    applicability:
      conditions: Five lettuce varieties in the ICAR-CISH Lucknow polyhouse experiment, 2021–2022; published
        2026; reported methods, not a universal operating target.
    evidence:
    - source_id: sahil-aeroponics-2026
      relation: supports
      locator: §2.3
    quantity:
      property: reported_solution_temperature
      unit: °C
      min: 15
      max: 18
      basis: Solution temperature; not canopy air temperature.
  - id: lucknow-ec
    kind: descriptive
    statement: The Lucknow study reports solution EC of 1.0–1.2 mS/cm.
    applicability:
      conditions: Five lettuce varieties in the ICAR-CISH Lucknow polyhouse experiment, 2021–2022; published
        2026; reported methods, not a universal operating target.
    evidence:
    - source_id: sahil-aeroponics-2026
      relation: supports
      locator: §2.3
    quantity:
      property: reported_solution_ec
      unit: mS/cm
      min: 1
      max: 1.2
      basis: Study operating range; stock composition and final tank volume still required.
  - id: lucknow-ph
    kind: descriptive
    statement: The Lucknow study reports solution pH of 5.5–6.5.
    applicability:
      conditions: Five lettuce varieties in the ICAR-CISH Lucknow polyhouse experiment, 2021–2022; published
        2026; reported methods, not a universal operating target.
    evidence:
    - source_id: sahil-aeroponics-2026
      relation: supports
      locator: §2.3
    quantity:
      property: reported_solution_ph
      unit: pH
      min: 5.5
      max: 6.5
      basis: Study operating range, not a universal aeroponic crop target.
  - id: potato-purpose
    kind: descriptive
    statement: CIP’s aeroponic manual addresses pre-basic seed-potato minituber multiplication, a propagation
      stage rather than a household food-tuber harvest protocol.
    applicability:
      conditions: CIP seed-system purpose, not lettuce or table-potato yield.
    evidence:
    - source_id: cip-aeroponics-2010
      relation: supports
      locator: Introduction, printed p. 5
---

# Aeroponic lettuce: what the published systems establish

This guide helps choose and assess an [aeroponic system](../systems/aeroponic-root-chambers.md). It is not a complete lettuce-growing procedure. Reported research settings below describe the original apparatus; copying isolated numbers does not recreate it.

## Davis: continuous spray with retained solution

<a id="davis-material"></a>
The Davis experiment used Black Seeded Simpson loose-leaf lettuce, moving seedlings at two true leaves into its greenhouse aeroponic channels.[^albornoz-aeroponics-2014]

<a id="davis-delivery"></a>
The Davis system sprayed solution continuously from a 15 L reservoir, recirculating drainage while retaining a thin solution layer in the channel.[^albornoz-aeroponics-2014]

<a id="davis-control"></a>
The Davis constant-feed control used half-strength Hoagland solution with reported EC of 1.2 dS/m.[^albornoz-aeroponics-2014]

<a id="davis-endpoint"></a>
The Davis experiment harvested plants for measurement after 21 days in the aeroponic units.[^albornoz-aeroponics-2014]

Albornoz, Lieth and González-Fuentes ran three successive experimental replications in spring 2012, each with one six-plant unit per treatment. The comparison concerned day/night nutrient concentration, not aeroponics versus soil or DWC. Individual plants within a shared reservoir are not six independently supplied systems. The authors' system includes substrate-filled baskets and a solution layer beneath sprayed roots. Record these features when comparing it with suspended roots receiving only intermittent mist.

The paper gives a Hoagland elemental formulation, deionized water and repeated solution replacement, but this guide has not converted it into a fertilizer-salt recipe. No direct substitution of a product having the same EC is justified. Day/night switching also needs paired supply/drain controls; it is not a simple timer change. Physiological assay settings, drying temperatures and instrument light levels are not crop-growing or food-drying instructions. No nitrate-health recommendation or transferable yield estimate is made here.

## Lucknow: intermittent mist under controlled polyhouse conditions

<a id="lucknow-material"></a>
The Lucknow study compared Summer Star, Grand Rapid, Tango, Bingo and Black Rose lettuce in a controlled polyhouse.[^sahil-aeroponics-2026]

<a id="lucknow-cycle"></a>
The Lucknow methods report one minute of nutrient mist every thirty minutes.[^sahil-aeroponics-2026]

<a id="lucknow-root-temperature"></a>
The Lucknow study reports nutrient-solution temperature maintained at 15–18 °C.[^sahil-aeroponics-2026]

<a id="lucknow-ec"></a>
The Lucknow study reports solution EC of 1.0–1.2 mS/cm.[^sahil-aeroponics-2026]

<a id="lucknow-ph"></a>
The Lucknow study reports solution pH of 5.5–6.5.[^sahil-aeroponics-2026]

The 2021–2022 trial was published in March 2026. The article describes a nursery followed by polyhouse transplanting, controlled root-solution conditions and an A-frame unit. It does not demonstrate that uncooled outdoor roots in a hot climate experience those same conditions.

Critical reproducibility gap: §2.3 says one litre each of CISH A and B stock was added to each tank, but does not state the final tank volume there. It also does not specify nozzle model, operating pressure/flow or droplet distribution. The linked CISH recipe page could not be retrieved during this inspection. These omissions prevent reconstructing an executable dilution and spray-delivery recipe from this article alone. An EC range does not fill those gaps. The phrase about feeding “after 30 days” also needs clarification of its starting event and earlier feeding; the separate transplant age is not silently reconciled with it.

The study compares cultivars within its apparatus and season. Its rankings do not establish the best cultivar globally, nor prove superiority over another growing system. No raw-data reanalysis, independent repetition, universal planting density or marketable yield per hectare is supplied by this guide.

## Keep propagation and food production separate

<a id="potato-purpose"></a>
CIP’s aeroponic manual addresses pre-basic seed-potato minituber multiplication, a propagation stage rather than a household food-tuber harvest protocol.[^cip-aeroponics-2010]

CIP contributes [equipment and failure checks](../procedures/assess-aeroponic-root-chamber.md), with their potato origin visible. Its nutrient concentrations, mist schedules, plantlet sanitation and seed storage do not become lettuce instructions. The [potato hub](../crops/potato.md) retains its separate food-tuber route.

## Turn evidence into a usable route

Use the readiness procedure to list the exact crop/cultivar, nursery method, chamber/root support, nozzle-pressure-flow combination, timing semantics, drainage, source water, complete recipe and final volume, measured environment and backup operation. Obtain missing manufacturer or research-method details, then document establishment, maintenance, a physical food harvest and cleaning/reset. A real growing observation can later test that assembled route; none is invented here.

For a currently authored food-growing branch, the [leaf-lettuce hub](../crops/leaf-lettuce.md) links soil, aerated DWC and established aquaponic media-bed guidance. These are distinct systems and do not close the remaining aeroponic work. [Source inspection and limits](../sources/aeroponic-systems-research.md).


[^albornoz-aeroponics-2014]: [Effect of different day and night nutrient solution concentrations on growth, photosynthesis, and leaf nitrate content of aeroponically grown lettuce — Albornoz, Lieth and González-Fuentes (2014)](https://www.scielo.cl/scielo.php?pid=S0718-58392014000200017&script=sci_arttext).
[^sahil-aeroponics-2026]: [Aeroponic cultivation of lettuce: Unravelling varietal performance and trait interrelationships for enhanced productivity — Sahil et al. (2026)](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0345258).
[^cip-aeroponics-2010]: [Manual on quality seed potato production using aeroponics — Víctor Otazú, International Potato Center (2010)](https://cipotato.org/wp-content/uploads/2014/08/005447.pdf).
