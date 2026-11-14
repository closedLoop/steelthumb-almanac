---
type: Procedure
title: Direct-sow sweet marjoram in Poland
description: Field seed placement and early care from a Polish institute report.
status: draft
sources:
- id: iwnirz-herbs2022
  title: Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime
    surowce zielarskie; IWNiRZ–PIB, 2022
  resource: https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: Prepare a level, weed-free seedbed; the report particularly favors direct sowing on lighter,
      warm soils.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF pages 21–22, Majeranek ogrodowy, soil preparation and direct-sowing paragraphs
  - id: depth
    kind: recommendation
    statement: In April, sow marjoram 0.5 cm deep and lightly firm the seedbed.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, opening direct-sowing paragraph
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.5
      basis: Direct field sowing, not the thin-cover nursery branch.
  - id: rows
    kind: recommendation
    statement: Space direct-sown rows 30–40 cm apart.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF pages 21–22, direct-sowing paragraph
    quantity:
      property: row_spacing
      unit: cm
      min: 30
      max: 40
      basis: Rows in direct-seeded field crop, not individual transplant spacing.
  - id: rate
    kind: recommendation
    statement: The report gives a direct-field seed rate of 3–5 kg per hectare.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF pages 21–22, direct-sowing paragraph
    quantity:
      property: seed_rate
      unit: kg/ha
      min: 3
      max: 5
      basis: Mass per total field area; seed germination and resulting plant density unspecified.
  - id: weed
    kind: recommendation
    statement: Weed within rows and cultivate between them frequently during slow early growth; shield
      seedlings from being buried by displaced soil.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, cultivation paragraph
  - id: water
    kind: recommendation
    statement: During drought, the report recommends supplementary irrigation, preferably drip.
    applicability:
      conditions: Polish 2022 institute field-production guidance for Origanum majorana; direct-sown soil
        beds, not nursery trays or controlled nutrient systems.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, cultivation paragraph, final sentence
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Direct-sow sweet marjoram in Poland

Use labeled [sweet marjoram seed](../crops/marjoram.md), a prepared soil bed, a way to measure seed mass and bed area, and access to irrigation and weed control. Obtain a soil-informed nutrient plan before sowing. This field route differs from [raising transplants](start-marjoram-poland.md); choose one method and retain its settings.

## Prepare and sow

<a id="bed"></a>
Prepare a level, weed-free seedbed; the report particularly favors direct sowing on lighter, warm soils.[^iwnirz-herbs2022]

<a id="depth"></a>
In April, sow marjoram 0.5 cm deep and lightly firm the seedbed.[^iwnirz-herbs2022]

<a id="rows"></a>
Space direct-sown rows 30–40 cm apart.[^iwnirz-herbs2022]

<a id="rate"></a>
The report gives a direct-field seed rate of 3–5 kg per hectare.[^iwnirz-herbs2022]

Editorial implementation: mark the rows, prepare shallow furrows, distribute the measured seed, cover to the specified depth, lightly settle the surface and label the bed. Record actual area and mass. A hectare rate is not a grams-per-row figure or a pot dose; small plots require explicit area conversion and a sufficiently accurate scale. No in-row thinning distance or seed-lot germination correction is established by the inspected passage. Resolve intended final stand with the seed supplier or local adviser rather than importing the transplant grid.

April describes the report's Polish calendar, not suitable weather in every location. Check current local conditions before treating that date as an instruction. Inspect moisture and emergence separately; if establishment is patchy, record sowing depth, crusting, moisture and seed-lot details before choosing a remedy. Do not infer a pathogen from missing seedlings alone.

## Protect the young stand

<a id="weed"></a>
Weed within rows and cultivate between them frequently during slow early growth; shield seedlings from being buried by displaced soil.[^iwnirz-herbs2022]

<a id="water"></a>
During drought, the report recommends supplementary irrigation, preferably drip.[^iwnirz-herbs2022]

Editorial small-bed implementation: work carefully around visible seedlings and avoid moving soil over them. Keep records of weed removal, irrigation and losses. The source does not give an irrigation volume or moisture threshold; match the actual soil and weather with local guidance. Its field-water advice must not be replaced by the separate [UK home-garden established-plant advice](tend-sweet-marjoram.md).

Follow the [Polish field-cutting task](cut-marjoram-poland.md) when the stand reaches its stage cues. Keep soil fertility, pest diagnosis and postharvest handling as explicit remaining inputs. This task does not supply a complete commercial nutrient programme, forecast yield or establish hydroponic/aquaponic/aeroponic transfer. [Source notes](../sources/marjoram-research.md).


[^iwnirz-herbs2022]: [Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime surowce zielarskie; IWNiRZ–PIB, 2022](https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e).
