---
type: Procedure
title: Plant roselle for leaves or calyces
description: Choose material and season before selecting a direct-seed or nursery-to-soil route.
status: draft
sources:
- id: uf-roselle
  title: Roselle — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/roselle/
- id: fao-roselle-2004
  title: 'Hibiscus: Post-Production Management for Improved Market Access — Anne Plotto, FAO, reviewed
    22 April 2004'
  resource: https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Hibiscus.pdf
- id: hawaii-thai-red
  title: Thai Red Roselle — Hawai‘i Seed Growers Network, Molokai-grown seed
  resource: https://www.hawaiiseedgrowersnetwork.com/product-page/roselle-thai-red
- id: sese-roselle-culture
  title: Roselle Culture — Southern Exposure Seed Exchange
  resource: https://www.southernexposure.com/growing-guides/roselle-culture.pdf
- id: nparks-roselle
  title: Roselle — NParks GardeningSG, 25 April 2025
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/roselle/
- id: rutgers-roselle
  title: 'FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez,
    October 2018'
  resource: https://njaes.rutgers.edu/fs1298/
- id: prota-roselle-2011
  title: Hibiscus sabdariffa — McClintock and El Tahir, PROTA4U, 2011
  resource: https://prota.prota4u.org/protav8.asp?g=pe&p=Hibiscus+sabdariffa
- id: reap-roselle-27
  title: Roselle — REAP Teaching Leaflet 27
  resource: https://reap-eastafrica.org/wp-content/uploads/2015/12/Roselle.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: florida
    kind: recommendation
    statement: UF/IFAS places typical Florida outdoor planting in April–May, in sun and well-drained soil,
      with water when rainfall is inadequate.
    applicability:
      conditions: UF/IFAS Florida outdoor roselle; cultivar unspecified unless explicitly named.
    evidence:
    - source_id: uf-roselle
      relation: supports
      locator: Planting and Care
  - id: direct-depth
    kind: recommendation
    statement: FAO gives approximately 2.5 cm seed depth, with rows 0.60–1 m apart and plants 45–60 cm
      apart.
    applicability:
      conditions: FAO 2004 tropical/subtropical calyx-oriented soil guidance; unspecified cultivar.
    evidence:
    - source_id: fao-roselle-2004
      relation: supports
      locator: Printed p. 12, section 2.1.1
    quantity:
      property: sowing_depth
      unit: cm
      value: 2.5
      basis: Ground route; row and plant distances retained separately in statement.
  - id: hawaii-start
    kind: recommendation
    statement: For its Thai Red, the Hawai‘i supplier gives ½–¾ inch sowing depth in 2.5-inch cells; transplant
      before roots become pot-bound.
    applicability:
      conditions: Hawai‘i Seed Growers Network Thai Red, seed grown in Molokai; supplier instructions.
    evidence:
    - source_id: hawaii-thai-red
      relation: supports
      locator: Growing Guidelines
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 0.75
      basis: Named supplier nursery cells; not the FAO field depth.
  - id: virginia-layout
    kind: recommendation
    statement: Southern Exposure transplants seedlings at 3–4 inches tall into sun, spacing plants 3 feet
      apart in rows 5 feet apart.
    applicability:
      conditions: Southern Exposure Central Virginia supplier guidance, including its Thai Red selection;
        not a controlled cultivar comparison.
    evidence:
    - source_id: sese-roselle-culture
      relation: supports
      locator: PDF p. 1, temperate-zone paragraph
    quantity:
      property: transplant_height
      unit: in
      min: 3
      max: 4
      basis: Seedling height; plant and row spacing are separate settings.
  - id: nursery
    kind: recommendation
    statement: NParks sows individually in seedling or potting mix, mists to dampness daily and shelters
      seedlings from heavy rain and high heat.
    applicability:
      conditions: NParks Singapore outdoor roselle guidance; cultivar unspecified.
    evidence:
    - source_id: nparks-roselle
      relation: supports
      locator: Sowing seeds
  - id: soil-assessment
    kind: recommendation
    statement: Rutgers advises a soil test before establishment and fertilizer based on the test 2–4 weeks
      after field planting.
    applicability:
      conditions: Rutgers 2018 New Jersey leaf-production guidance; H. sabdariffa food types only, excluding
        its H. cannabinus Indian Green branch.
    evidence:
    - source_id: rutgers-roselle
      relation: supports
      locator: Propagation
    quantity:
      property: fertilizer_timing
      unit: week
      min: 2
      max: 4
      basis: After field planting; no fertilizer dose inferred.
  - id: container-depth-lead
    kind: descriptive
    statement: NParks lists loamy soil at least 15 cm deep for pots and calls for good drainage.
    applicability:
      conditions: NParks Singapore guidance; cultivar and pot width unspecified; not a complete mature-plant
        container design.
    evidence:
    - source_id: nparks-roselle
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_soil_depth
      unit: cm
      value: 15
      basis: Source container soil-depth lead only; not pot volume or width.
  - id: african-leaf-layout
    kind: recommendation
    statement: For leaves, sow 3–5 seeds/hole, 2–3 cm deep; space holes 40–60 cm and
      rows 60–90 cm apart.
    applicability:
      conditions: PROTA African leafy-vegetable guidance; cultivar unspecified.
    evidence:
    - source_id: prota-roselle-2011
      relation: supports
      locator: Propagation and planting, first paragraph
  - id: african-rainfed-start
    kind: recommendation
    statement: Sow rainfed roselle at the beginning of the rainy season.
    applicability:
      conditions: PROTA rainfed soil cultivation; local onset must be established.
    evidence:
    - source_id: prota-roselle-2011
      relation: supports
      locator: Propagation and planting, third paragraph
  - id: reap-layout
    kind: recommendation
    statement: Direct-sow in full sun; thin after emergence to 4 × 3 feet.
    applicability:
      conditions: REAP home-consumption guidance; cultivar unspecified.
    evidence:
    - source_id: reap-roselle-27
      relation: supports
      locator: PDF p. 2, Cultivation, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/roselle.md
---

# Plant roselle for leaves or calyces


Have identified food-roselle seed, a stated harvest purpose, a suitable site, water, a seed lot label and any needed nursery cells/mix. In a frost-prone location, establish the local frost-free planting window and cultivar flowering behavior before sowing for calyces. Read the [regional evidence](../guides/roselle-regional-evidence.md); a successful leaf crop does not prove calyx maturity.

<a id="florida"></a>
UF/IFAS places typical Florida outdoor planting in April–May, in sun and well-drained soil, with water when rainfall is inadequate.[^uf-roselle]

<a id="direct-depth"></a>
FAO gives approximately 2.5 cm seed depth, with rows 0.60–1 m apart and plants 45–60 cm apart.[^fao-roselle-2004]

<a id="hawaii-start"></a>
For its Thai Red, the Hawai‘i supplier gives ½–¾ inch sowing depth in 2.5-inch cells; transplant before roots become pot-bound.[^hawaii-thai-red]

<a id="virginia-layout"></a>
Southern Exposure transplants seedlings at 3–4 inches tall into sun, spacing plants 3 feet apart in rows 5 feet apart.[^sese-roselle-culture]

<a id="nursery"></a>
NParks sows individually in seedling or potting mix, mists to dampness daily and shelters seedlings from heavy rain and high heat.[^nparks-roselle]

<a id="soil-assessment"></a>
Rutgers advises a soil test before establishment and fertilizer based on the test 2–4 weeks after field planting.[^rutgers-roselle]


## African leaf-purpose and REAP home-garden branches

<a id="african-leaf-layout"></a>
For leaf production, PROTA gives **3–5 seeds/hole at 2–3 cm depth**, with **40–60 cm between holes and 60–90 cm between rows**.[^prota-roselle-2011]

<a id="african-rainfed-start"></a>
Its rainfed branch starts at the **beginning of the rainy season**.[^prota-roselle-2011]

Use identified food-roselle seed selected for leaves; mark the intended layout, sow, cover and retain the seed-lot instructions. This is a broad regional synthesis, not a named Sudanese cultivar trial. The inspected leaf-layout passage does not establish the final plants per hole. Confirm that stand target and the local water/fertility plan before making a complete production prescription. Do not borrow the Damazin calyx trial's thinning count automatically.

<a id="reap-layout"></a>
REAP's home-garden branch uses **direct sowing in full sun**, followed by thinning after emergence to **4 × 3 feet**.[^reap-roselle-27]

Keep those two distances distinct; the leaflet's approximate metric gloss is not a square-grid conversion. Its seed depth is not specified. Confirm the lot's depth before sowing rather than silently borrowing the separate leaf-purpose branch. [REAP's harvest cue](harvest-roselle.md#reap-calyx) belongs to its own home-consumption context.

For both branches, document emergence and losses. Investigate seed identity, actual moisture and planting depth with the provider if establishment is poor; no emergence deadline, fertilizer dose or rescue treatment is invented. Continue with the separately scoped [care guidance](care-for-roselle.md), recording any cross-source adaptation.

## Follow one branch through establishment

For the FAO ground branch, sow and cover at its depth/layout in prepared draining soil. For nursery-grown Thai Red, the Hawai‘i depth can be paired with NParks moisture/shelter checks and the Virginia field layout only as an explicit cross-source adaptation. Record that combination and observe emergence, rooting and transplant condition; no fixed emergence deadline or irrigation volume is established for that combination. Keep the actual packet's instructions with the crop record.

The Virginia plant-height cue does not override local cold conditions. If suitable outdoor conditions have not arrived before the plant outgrows its cell, obtain a locally supported potting-on or protected-growing plan; do not force a transplant just to meet a height. Seedling production under cover is not a complete greenhouse calyx route.

<a id="container-gap"></a>
## Container route remains partial

<a id="container-depth-lead"></a>
NParks lists loamy soil at least 15 cm deep for pots and calls for good drainage.[^nparks-roselle] This does not size pot width, wind stability or a mature calyx-producing plant's nutrient supply. Its dense layout is not transferred into the Virginia route. Obtain an exact cultivar/container protocol before claiming a complete pot or fabric-bag setup. No universal pot volume is invented.

Label sowing/transplant dates and purpose, record emergence and losses, then use [care](care-for-roselle.md). The historical [Sudan trial](../guides/roselle-regional-evidence.md#sudan-trial) is methodological context, not this task's fertilizer/irrigation recipe.

[Crop](../crops/roselle.md) · [Harvest](harvest-roselle.md) · [Sources](../sources/roselle-research.md).


[^uf-roselle]: [Roselle — UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/roselle/).
[^fao-roselle-2004]: [Hibiscus: Post-Production Management for Improved Market Access — Anne Plotto, FAO, reviewed 22 April 2004](https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Hibiscus.pdf).
[^hawaii-thai-red]: [Thai Red Roselle — Hawai‘i Seed Growers Network, Molokai-grown seed](https://www.hawaiiseedgrowersnetwork.com/product-page/roselle-thai-red).
[^sese-roselle-culture]: [Roselle Culture — Southern Exposure Seed Exchange](https://www.southernexposure.com/growing-guides/roselle-culture.pdf).
[^nparks-roselle]: [Roselle — NParks GardeningSG, 25 April 2025](https://gardeningsg.nparks.gov.sg/gardening-resource-library/roselle/).
[^rutgers-roselle]: [FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez, October 2018](https://njaes.rutgers.edu/fs1298/).

[^prota-roselle-2011]: [Hibiscus sabdariffa — McClintock and El Tahir, PROTA4U, 2011](https://prota.prota4u.org/protav8.asp?g=pe&p=Hibiscus+sabdariffa).

[^reap-roselle-27]: [Roselle — REAP Teaching Leaflet 27](https://reap-eastafrica.org/wp-content/uploads/2015/12/Roselle.pdf).
