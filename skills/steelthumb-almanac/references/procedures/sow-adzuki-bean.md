---
type: Procedure
title: Sow adzuki bean
description: Local cultivar selection followed by ground or partial container establishment.
status: draft
sources:
- id: mame-adzuki-home
  title: Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)
  resource: https://www.mame.or.jp/saibai/azu_school.html
- id: osu-adzuki-9332
  title: 'Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational
    Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)'
  resource: https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: recommendation
    statement: Choose locally adapted planting seed and confirm sowing season from its packet or local
      agricultural advice.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 種子の入手; 播種時期
  - id: ground
    kind: recommendation
    statement: Sow two or three seeds per station, 3–4 cm deep, with stations 10–20 cm apart and rows
      60–70 cm apart.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 植え方, ground branch
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Seed depth, not the deeper fertilizer trench.
  - id: pot
    kind: recommendation
    statement: For a pot about 20 cm in diameter, sow two or three seeds at the centre, 3–4 cm deep.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 植え方, pot branch
    quantity:
      property: pot_diameter
      unit: cm
      value: 20
      basis: Approximate diameter; container depth unspecified.
  - id: oregon-seedbed
    kind: recommendation
    statement: Prepare an uncompacted seedbed with good soil-to-seed contact.
    applicability:
      conditions: OSU Extension 2021 Columbia Basin field guidance; retain regional scope and resolve
        cultivar/site inputs before transfer.
    evidence:
    - source_id: osu-adzuki-9332
      relation: supports
      locator: Page 2, Agronomic practices
  relations:
  - predicate: applies_to
    target: /crops/adzuki-bean.md
---

# Sow adzuki bean

Have labeled seed, prepared soil or potting medium, a measured layout and water. This route uses the Japanese home guide. Choosing a particular nutrient product and verifying its suitability for the soil or medium remain necessary before applying it.

<a id="selection"></a>
Choose locally adapted planting seed and confirm sowing season from its packet or local agricultural advice.[^mame-adzuki-home]

<a id="ground"></a>
Sow two or three seeds per station, 3–4 cm deep, with stations 10–20 cm apart and rows 60–70 cm apart.[^mame-adzuki-home]

<a id="pot"></a>
For a pot about 20 cm in diameter, sow two or three seeds at the centre, 3–4 cm deep.[^mame-adzuki-home]

The source places ground fertilizer beneath the seed zone with soil separating them; do not confuse that preparation trench with seed depth. Its generic nutrient comparison is not a complete soil-test-based recommendation. Resolve product and medium inputs locally rather than treating all legumes as needing no fertilizer.

The pot branch allows garden soil or commercial growing medium, but numeric container depth and a retained-plant thinning rule are absent. These block a complete container specification. The named Takii field station layout is an alternative, not an automatic replacement for the generic spacing. After sowing, inspect emergence and distinguish missing plants from ungerminated seed before repeating the sowing. [Care](care-for-adzuki-bean.md) · [Crop hub](../crops/adzuki-bean.md).


## Columbia Basin seedbed preparation

<a id="oregon-seedbed"></a>
Prepare an uncompacted seedbed with good soil-to-seed contact.[^osu-adzuki-9332]

This preparation advice does not complete a regional sowing route. Resolve the [Oregon depth and seed-rate discrepancies](../guides/adzuki-regional-establishment.md#oregon-depth-conflict) before choosing settings; the Japanese station layout above remains a separate method.


[^mame-adzuki-home]: [Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)](https://www.mame.or.jp/saibai/azu_school.html).

See [Kyoto and Ontario evidence](../guides/adzuki-regional-establishment.md) before transferring dates or plant densities across regions.

[^osu-adzuki-9332]: [Shahram Torabian, Ruijun Qin, Don Wysocki and Xi Liang — Adzuki Bean: A Potential Rotational Crop for the Columbia Basin, OSU Extension EM 9332 (September 2021)](https://extension.oregonstate.edu/sites/extd8/files/catalog/auto/EM9332.pdf).
