---
type: Procedure
title: Sow and maintain grain rye
description: Initial Irish hybrid winter-rye branch, with establishment and grain-quality risk checks.
status: draft
sources:
- id: teagasc-rye2026
  title: Richie Hackett — Teagasc Rye Growers Guide, January 2026
  resource: https://teagasc.ie/wp-content/uploads/uploads/media/website/publications/2026/Teagasc-Rye-Growers-Guide.pdf
- id: johnny-winter-rye
  title: 'Johnny’s Selected Seeds — Winter Grains: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/winter-grains-key-growing-information.html
- id: sjv-west-grains2018
  title: Sofia Kämpe and Katarina Holstmark — Så odlar du ekologisk spannmål i västra Sverige, Jordbruksverket,
    June 2018
  resource: https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Use a fine, firm seedbed; Teagasc gives typical rye sowing depths of 2–3 cm.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 11 — Sowing date and seed rate
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Irish hybrid winter-rye guidance.
  - id: rate
    kind: recommendation
    statement: For good September or early-October seedbeds without a substantial slug issue, Teagasc
      gives 200–220 seeds/m².
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed pages 9–10 — Seed rate
    quantity:
      property: seeding_rate
      unit: seed/m²
      min: 200
      max: 220
      basis: Seed count, not final plants; source does not label this as a germinable-kernel target.
  - id: purple
    kind: descriptive
    statement: A temporary purple color in emerging rye leaves can be normal and is followed by green
      leaves.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 11 — emergence paragraph
  - id: ergot-history
    kind: recommendation
    statement: Avoid sowing rye after a crop with visible ergot in the previous season.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 25 — Ergot management
  - id: clean-seed
    kind: recommendation
    statement: Do not use planting seed containing ergot bodies.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 25 — Ergot management
  - id: supplier-depth
    kind: recommendation
    statement: Johnny’s gives a sowing depth of ¾–1.5 inches using a push seeder or grain drill.
    applicability:
      conditions: Johnny’s winter rye guidance for Secale cereale; cultivar and publication date unspecified.
        Edible-grain endpoint, distinct from green-manure termination.
    evidence:
    - source_id: johnny-winter-rye
      relation: supports
      locator: Culture
    quantity:
      property: sowing_depth
      unit: in
      min: 0.75
      max: 1.5
      basis: Supplier winter rye range, separate from Irish hybrid settings.
  - id: supplier-site
    kind: recommendation
    statement: Johnny’s specifies full sun and favors drainage over wet, poorly drained soil.
    applicability:
      conditions: Johnny’s winter rye guidance for Secale cereale; cultivar and publication date unspecified.
        Edible-grain endpoint, distinct from green-manure termination.
    evidence:
    - source_id: johnny-winter-rye
      relation: supports
      locator: Light/Soil Requirements
  - id: sweden-base-rate
    kind: descriptive
    statement: The Swedish guide’s rye table gives 400 germinable kernels/m² on light soil for September
      5–14 sowing; its separate hybrid adjustment must be applied for hybrid seed.
    applicability:
      conditions: Western Sweden organic autumn-sown grain rye, Jordbruksverket June 2018; regional guidance,
        not a current cultivar trial or universal calendar.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 2 — Råg, utsädesmängd i grobara kärnor/m², 5–14 september × Lätt jord; adjacent
        rye prose
    quantity:
      property: germinable_seed_rate
      unit: kernel/m²
      value: 400
      basis: Table baseline on light soil; not the hybrid rate or final plant stand.
  - id: sweden-hybrid
    kind: descriptive
    statement: For hybrid rye, the guide specifies 75% of its table rate and sowing no later than September
      15.
    applicability:
      conditions: Western Sweden organic autumn-sown grain rye, Jordbruksverket June 2018; regional guidance,
        not a current cultivar trial or universal calendar.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 2 — Råg konkurrerar bra mot ogräs
    quantity:
      property: hybrid_seed_rate_factor
      unit: '%'
      value: 75
      basis: Percentage of the guide’s matching date-and-soil table cell, not seed germination.
  - id: sweden-harrow
    kind: descriptive
    statement: The guide advises against spring weed-harrowing rye because disturbance can stimulate green
      secondary shoots.
    applicability:
      conditions: Western Sweden organic autumn-sown grain rye, Jordbruksverket June 2018; regional guidance,
        not a current cultivar trial or universal calendar.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 2 — Råg konkurrerar bra mot ogräs; PDF page 4 — Ogräsharva höstsäd tidigt
  - id: sweden-quality-selection
    kind: descriptive
    statement: The guide prioritizes falling-number characteristics when selecting a rye cultivar because
      harvest weather can affect rye quality.
    applicability:
      conditions: Western Sweden organic autumn-sown grain rye, Jordbruksverket June 2018; regional guidance,
        not a current cultivar trial or universal calendar.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF page 2 — Råg konkurrerar bra mot ogräs
  relations:
  - predicate: applies_to
    target: /crops/rye.md
---

# Sow and maintain grain rye

## Purpose and prerequisites

Establish a winter rye crop for mature grain. Obtain labeled hybrid seed, local food-use specifications, soil-test interpretation, field history and a workable seedbed. Arrange the cultivar’s complete nutrient, water and weed plan before scaling. The guide's Irish calendar is regional; do not transfer it to an unspecified climate.

## Establishment branch

<a id="depth"></a>
Use a fine, firm seedbed; Teagasc gives typical rye sowing depths of 2–3 cm.[^teagasc-rye2026]

<a id="rate"></a>
For good September or early-October seedbeds without a substantial slug issue, Teagasc gives 200–220 seeds/m².[^teagasc-rye2026]

<a id="purple"></a>
A temporary purple color in emerging rye leaves can be normal and is followed by green leaves.[^teagasc-rye2026]

<a id="ergot-history"></a>
Avoid sowing rye after a crop with visible ergot in the previous season.[^teagasc-rye2026]

<a id="clean-seed"></a>
Do not use planting seed containing ergot bodies.[^teagasc-rye2026]

Confirm seed-lot germination and the supplier's calibration instructions. Seed count and seed mass are different: obtain actual kernel or package mass before calculating drill settings. Row spacing, sowing equipment and routine care still require local instructions. No fertilizer, pesticide or growth-regulator dose is imported here.

## Separate supplier establishment branch

<a id="supplier-depth"></a>
Johnny’s gives a sowing depth of ¾–1.5 inches using a push seeder or grain drill.[^johnny-winter-rye]

<a id="supplier-site"></a>
Johnny’s specifies full sun and favors drainage over wet, poorly drained soil.[^johnny-winter-rye]

Do not average this depth range with the Irish guide. Match the actual seed lot and soil moisture. The supplier distinguishes autumn sowing for grain from broader green-manure sowing windows; the green-manure zone table is not used here as a grain calendar. Its mass rates are not converted into a precise seed-count layout without lot-specific data.

## Western Sweden organic field branch

<a id="sweden-base-rate"></a>
The Swedish guide’s rye table gives 400 germinable kernels/m² on light soil for September 5–14 sowing; its separate hybrid adjustment must be applied for hybrid seed.[^sjv-west-grains2018]

<a id="sweden-hybrid"></a>
For hybrid rye, the guide specifies 75% of its table rate and sowing no later than September 15.[^sjv-west-grains2018]

<a id="sweden-harrow"></a>
The guide advises against spring weed-harrowing rye because disturbance can stimulate green secondary shoots.[^sjv-west-grains2018]

<a id="sweden-quality-selection"></a>
The guide prioritizes falling-number characteristics when selecting a rye cultivar because harvest weather can affect rye quality.[^sjv-west-grains2018]

For the single table cell retained here, applying the source’s hybrid factor gives **300 germinable kernels/m²** (editorial calculation: 400 × 0.75). This is not the Irish guide’s seed-count basis. Obtain seed-lot germination and kernel mass before translating a germinable-kernel target into total seed or mass. Other soil/date combinations require their own table cell; do not extrapolate this example. The spring-cereal row-spacing and harrowing assumptions elsewhere in the booklet do not apply to this rye table.

The source distinguishes population rye as allowing somewhat later sowing in favorable situations; that is not permission to extend the hybrid deadline. Local cultivar choice, seedbed layout, nutrient and water operations remain unresolved. Falling number is a selection/quality consideration here, not a supplied acceptance threshold or home measurement method.

## Inspect and follow up

Editorial scouting: distinguish temporary purple first leaves with continuing growth from missing, grazed or declining seedlings. Observe subsequent leaf color and stand development; the source's normal emergence description does not diagnose persistent discoloration. Investigate seedbed moisture, depth and pests with a local adviser if establishment fails. Retain photos and seed-lot records without asserting an outcome from appearance alone.

Before heading, arrange [grain-quality inspection and harvest](harvest-and-assess-rye-grain.md). Field-history and seed-cleanliness measures address risk; neither proves freedom from ergot. Record interventions and later observations separately.

[Crop card](../crops/rye.md) · [Source notes](../sources/rye-research.md).


[^teagasc-rye2026]: [Richie Hackett — Teagasc Rye Growers Guide, January 2026](https://teagasc.ie/wp-content/uploads/uploads/media/website/publications/2026/Teagasc-Rye-Growers-Guide.pdf).

[^johnny-winter-rye]: [Johnny’s Selected Seeds — Winter Grains: Key Growing Information](https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/winter-grains-key-growing-information.html).

[^sjv-west-grains2018]: [Sofia Kämpe and Katarina Holstmark — Så odlar du ekologisk spannmål i västra Sverige, Jordbruksverket, June 2018](https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf).
