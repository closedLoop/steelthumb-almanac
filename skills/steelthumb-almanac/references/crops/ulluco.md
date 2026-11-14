---
type: Crop
title: Ulluco
description: Andean tuber crop with a conditional maritime route and UK plant-health qualification.
status: draft
sources:
- id: defra-ulluco
  title: Matthew Everatt, DEFRA — Ulluco biosecurity advice, V2 January 2025
  resource: https://planthealthportal.defra.gov.uk/assets/factsheets/Biosecurity_Advice_Ulluco_2025.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Ulluco (Ullucus tuberosus) is an Andean crop grown for edible tubers.
    applicability:
      conditions: Cultivated tuber purpose; not wild-plant identification.
    evidence:
    - source_id: defra-ulluco
      relation: supports
      locator: PDF page 2, Background
  - id: uk-advice
    kind: descriptive
    statement: DEFRA’s January 2025 guidance advises commercial and amateur growers to avoid importing
      and growing ulluco pending further risk assessment.
    applicability:
      conditions: UK plant-health advice, dated document; obtain current jurisdiction-specific advice
        before acquiring stock.
    evidence:
    - source_id: defra-ulluco
      relation: supports
      locator: PDF page 2, final paragraph
---

# Ulluco

<a id="identity"></a>
Ulluco (Ullucus tuberosus) is an Andean crop grown for edible tubers.[^defra-ulluco]

<a id="uk-advice"></a>
DEFRA’s January 2025 guidance advises commercial and amateur growers to avoid importing and growing ulluco pending further risk assessment.[^defra-ulluco]

The UK advice concerns plant-virus spread. This collection does not establish current import eligibility anywhere. Before acquiring planting stock, check the relevant plant-health authority and retain supplier, cultivar and health documentation. The route below does not override that decision.

## Named Ecuadorian cultivars

[Puca Melloco](../cultivars/ulluco-puca-melloco.md) and [Quillu Melloco](../cultivars/ulluco-quillu-melloco.md) have historical INIAP release descriptions and a [separate planting route](../procedures/plant-melloco-ecuador.md). Current stock identity and local inputs still require confirmation.

## Quick reference

| Decision | Supported route or missing input |
| --- | --- |
| Purpose | Culinary tubers; [clean and boil](../procedures/boil-culinary-ulluco.md) |
| Starting material | Labeled cultivated planting tubers; health and local eligibility first |
| Season | [After frost](../procedures/grow-ulluco-maritime.md#season); local harvest window must be resolved |
| Depth | [Relative to tuber size](../procedures/grow-ulluco-maritime.md#depth); measurement datum unspecified |
| Spacing | [Within-row](../procedures/grow-ulluco-maritime.md#spacing) and [walkway layout](../procedures/grow-ulluco-maritime.md#rows) |
| Surface management | [Weeding and stolon access](../procedures/grow-ulluco-maritime.md#weed) |
| Water, light, nutrition | No complete quantified local program; resolve site and soil inputs before planting |
| Harvest | [Sample, lift and record](../procedures/grow-ulluco-maritime.md#harvest-decision); no universal maturity interval |
| Pots / protected / soilless | Unassessed; ground spacing does not size a pot or hydroponic module |

[INIA Andean planting and care](../procedures/plant-care-ulluco-andes.md) · [INIA harvest and sorting](../procedures/harvest-ulluco-andes.md) · [Conditional maritime growing task](../procedures/grow-ulluco-maritime.md) · [Source scope and conflicts](../sources/ulluco-research.md).

Complete Andean regional nutrition and layout, current named-stock evidence, additional food preparations, storage and every requested controlled system remain research work. Do not infer climatic suitability from the presence of this profile.


[^defra-ulluco]: [Matthew Everatt, DEFRA — Ulluco biosecurity advice, V2 January 2025](https://planthealthportal.defra.gov.uk/assets/factsheets/Biosecurity_Advice_Ulluco_2025.pdf).
