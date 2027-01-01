---
type: Guide
title: Swedish rutabaga establishment and harvest context
description: Swedish garden and archived field guidance, with source-specific layouts and remaining local
  inputs.
status: draft
sources:
- id: runabergs-rutabaga
  title: Runåbergs fröer — Kålrot (undated)
  resource: https://www.runabergsfroer.se/?m=151
- id: sjv-organic-vegetables
  title: Jordbruksverket — Odlingsbeskrivningar för ekologiska grönsaker (publication date unconfirmed)
  resource: https://www2.jordbruksverket.se/webdav/files/SJV/trycksaker/Pdf_ovrigt/p7_24.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: garden-depth
    kind: descriptive
    statement: Runåbergs advises sowing about 1 cm deep once the soil has warmed slightly.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: runabergs-rutabaga
      relation: supports
      locator: SÅDD
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Approximate outdoor seed depth.
  - id: garden-spacing
    kind: descriptive
    statement: Runåbergs gives 15–20 cm between plants and 40–50 cm between rows.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: runabergs-rutabaga
      relation: supports
      locator: AVSTÅND
    quantity:
      property: plant_spacing
      unit: cm
      min: 15
      max: 20
      basis: Outdoor rutabaga; retain source-specific layout.
  - id: thaw-before-harvest
    kind: descriptive
    statement: After night frost, Runåbergs says to let roots thaw fully before harvesting.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: runabergs-rutabaga
      relation: supports
      locator: SKÖRD
  - id: soil
    kind: descriptive
    statement: The government manual calls for well-drained soil with good structure.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: sjv-organic-vegetables
      relation: supports
      locator: Printed p. 10, Kålrot — Jord
  - id: storage-sowing
    kind: descriptive
    statement: The manual places sowing for storage in mid-to-late May to avoid oversized roots.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: sjv-organic-vegetables
      relation: supports
      locator: Printed p. 10, Sådd och plantering
  - id: field-thinning
    kind: descriptive
    statement: Where thinning is needed, the manual specifies 15 cm plant spacing at two true leaves.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: sjv-organic-vegetables
      relation: supports
      locator: Printed p. 10, Sådd och plantering
    quantity:
      property: plant_spacing
      unit: cm
      value: 15
      basis: Final field spacing; thinning stage two true leaves.
  - id: field-rows
    kind: descriptive
    statement: The manual gives row spacing of 50 cm or wider, adjusted to the farm’s other crops.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: sjv-organic-vegetables
      relation: supports
      locator: Printed p. 10, Sådd och plantering
    quantity:
      property: minimum_row_spacing
      unit: cm
      value: 50
      basis: Field equipment/layout context; not container spacing.
  - id: water-quality
    kind: descriptive
    statement: The manual links uneven water supply with root cracking.
    applicability:
      conditions: Swedish outdoor rutabaga guidance; supplier garden advice or archived organic field-production
        manual as identified. Not a national climate calendar.
    evidence:
    - source_id: sjv-organic-vegetables
      relation: supports
      locator: Printed p. 10, Bevattning
---

# Swedish rutabaga establishment and harvest context

Use this regional reference with the [rutabaga hub](../crops/rutabaga.md). The supplier and government manual address different production contexts. Their publication dates are unconfirmed; the manual cites older material, including 2003 storage guidance. Treat its calendar as an archived regional reference requiring local confirmation, not a current recommendation for every Swedish latitude.

A named supplier option is [Wilhelmsburger](../cultivars/rutabaga-wilhelmsburger.md), with its own layout and qualified maturity estimate. This does not establish performance at every Swedish latitude.

## Garden establishment

<a id="garden-depth"></a>
Runåbergs advises sowing about 1 cm deep once the soil has warmed slightly.[^runabergs-rutabaga]

<a id="garden-spacing"></a>
Runåbergs gives 15–20 cm between plants and 40–50 cm between rows.[^runabergs-rutabaga]

## Field context

<a id="soil"></a>
The government manual calls for well-drained soil with good structure.[^sjv-organic-vegetables]

<a id="storage-sowing"></a>
The manual places sowing for storage in mid-to-late May to avoid oversized roots.[^sjv-organic-vegetables]

<a id="field-thinning"></a>
Where thinning is needed, the manual specifies 15 cm plant spacing at two true leaves.[^sjv-organic-vegetables]

<a id="field-rows"></a>
The manual gives row spacing of 50 cm or wider, adjusted to the farm’s other crops.[^sjv-organic-vegetables]

<a id="water-quality"></a>
The manual links uneven water supply with root cracking.[^sjv-organic-vegetables]

Do not average the layouts or substitute the Iowa calendar from the [sowing procedure](../procedures/sow-rutabaga.md). Choose a named local cultivar and record whether the goal is fresh use or storage before setting a date. This reference does not establish a northern-Sweden maturity window, complete fertility program or irrigation dose.

Editorial investigation: when roots crack, record moisture changes, stand gaps and root size before choosing a response. The water association is not an exclusive diagnosis or a promise that damaged roots recover. Use the existing [care procedure](../procedures/care-for-rutabaga.md) for broader investigation, keeping its regional fertilizer example separate.

## Frost and lifting

<a id="thaw-before-harvest"></a>
After night frost, Runåbergs says to let roots thaw fully before harvesting.[^runabergs-rutabaga]

The [fork-lifting action](../procedures/harvest-rutabaga.md#dig) is a disclosed Minnesota home-garden transfer. The Swedish frost instruction adds a handling condition, not a freezer-storage method. No storage temperature, humidity or shelf life is selected here; the [Ontario discrepancy](rutabaga-ontario.md#chapter-humidity) remains unresolved.

[Source inspection](../sources/rutabaga-research.md). Named cultivar packets, current local pest guidance, full northern and southern task reviews, containers and controlled systems remain open.


[^runabergs-rutabaga]: [Runåbergs fröer — Kålrot (undated)](https://www.runabergsfroer.se/?m=151).
[^sjv-organic-vegetables]: [Jordbruksverket — Odlingsbeskrivningar för ekologiska grönsaker (publication date unconfirmed)](https://www2.jordbruksverket.se/webdav/files/SJV/trycksaker/Pdf_ovrigt/p7_24.pdf).
