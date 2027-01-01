---
type: Crop
title: Golden oyster mushroom (Pleurotus citrinopileatus)
description: Cultivated golden oyster with scoped supplier methods, regional decisions
  and explicit food/disposal gaps.
status: draft
taxonomy:
  kingdom: Fungi
  family: Pleurotaceae
  binomial: Pleurotus citrinopileatus
aliases:
- yellow oyster mushroom
- Pleurotus cornucopioides var. citrinopileatus
- tamogitake
sources:
- id: isc-canada
  title: Golden Oyster Mushroom Invasive Profile — Invasive Species Centre
  resource: https://www.invasivespeciescentre.ca/golden-oyster-mushroom/
- id: mushroomexpert-citri
  title: Michael Kuo — Pleurotus citrinopileatus (October 25, 2024)
  resource: https://www.mushroomexpert.com/pleurotus_citrinopileatus.html
- id: kinokkusu-tamogi-logs
  title: Kinokkusu — たもぎたけの自然栽培・原木栽培法 (short-log instructions in body)
  resource: https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: isc-identity
    kind: descriptive
    statement: The Invasive Species Centre identifies golden oyster as Pleurotus citrinopileatus.
    applicability:
      conditions: Cultivated species profile; not a wild-identification method.
    evidence:
    - source_id: isc-canada
      relation: supports
      locator: Golden Oyster Mushroom heading
  - id: kuo-synonym
    kind: descriptive
    statement: Michael Kuo lists Pleurotus cornucopioides var. citrinopileatus as
      a synonym of Pleurotus citrinopileatus.
    applicability:
      conditions: Kuo’s October 2024 taxonomic account; not a wild-edibility determination.
    evidence:
    - source_id: mushroomexpert-citri
      relation: supports
      locator: Introductory description, final sentence before collection credit
  - id: kinokkusu-t86
    kind: descriptive
    statement: Kinokkusu lists Tohoku T86 (東北T86号) as a mid-season tamogitake selection
      with a 20–27°C fruiting range.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 品種 table, 東北T86号 row
---

# Golden oyster mushroom (Pleurotus citrinopileatus)

<a id="isc-identity"></a>
The Invasive Species Centre identifies golden oyster as Pleurotus citrinopileatus.[^isc-canada]

This hub covers labeled cultivated material. Consult [regional growing and disposal guidance](../guides/golden-oyster-regional-planning.md) before selecting a culture: neither a vendor listing nor indoor equipment establishes local suitability or complete containment.

<a id="kuo-synonym"></a>
Michael Kuo lists Pleurotus cornucopioides var. citrinopileatus as a synonym of Pleurotus citrinopileatus.[^mushroomexpert-citri]

## Quick reference

| Decision | Supported guidance / next check |
| --- | --- |
| Region and source | [Native-range description, North American prevention advice and policy distinctions](../guides/golden-oyster-regional-planning.md). |
| Mie trial evidence | [Separate temperature/timing trials and contamination tradeoff](../guides/tamogitake-mie-trials.md); no universal optimum or complete production recipe. |
| Gunma shelf route | [Preparation prerequisites](../guides/tamogitake-gunma-block-preparation.md) and [top-opening shelf method](../procedures/fruit-tamogitake-blocks-gunma.md); named strain, irrigation flow and food handoff remain unresolved. |
| Starting material | Existing labeled prepared block, or [Japanese short logs and matched plug spawn](../procedures/inoculate-golden-oyster-logs-japan.md); complete substrate manufacture is not supplied. |
| Bag opening | [Booklet diagonal/X method versus webpage slit/collar method](../procedures/establish-golden-oyster.md#ns-booklet-opening); resolve with the supplier before cutting. |
| Supplier environment | [65–80°F; stage-specific RH and CO₂](../procedures/establish-golden-oyster.md#ns-stage-settings); do not extend the range with a different strain's description. |
| Lighting | [General supplier 12-hour artificial-light schedule](../procedures/establish-golden-oyster.md#ns-light); intensity and layout still need an equipment plan. |
| Investigate | [Elongated growth: check CO₂, fan and filter condition](../procedures/establish-golden-oyster.md#ns-airflow-check), then observe the response. |
| Harvest | [Pick before caps flatten; remove the cluster gently](../procedures/harvest-golden-oyster.md#ns-stage). |
| Food | [Culinary browning cue and unresolved storage/recipe details](../procedures/harvest-golden-oyster.md#ns-cooking-cue). |
| Used kit | [Canadian advice and local waste-service handoff](../procedures/dispose-golden-oyster-blocks.md); solarization/crushing are not validated kill protocols here. |

## Japanese log route

<a id="kinokkusu-t86"></a>
Kinokkusu lists Tohoku T86 (東北T86号) as a mid-season tamogitake selection with a 20–27°C fruiting range.[^kinokkusu-tamogi-logs]

This is the supplier's strain/product wording, not a new botanical cultivar classification. Its page also gives a generic 20–25°C fruiting optimum; the two descriptions are retained as different scopes, not averaged into a new control setting.[^kinokkusu-tamogi-logs] Confirm the delivered strain and local applicability before using the [inoculation](../procedures/inoculate-golden-oyster-logs-japan.md) and [care](../procedures/care-for-golden-oyster-logs-japan.md) tasks. [Japanese source inspection](../sources/golden-oyster-japan-research.md).

## Remaining coverage

Further native-region cultivation, named-strain comparisons, complete substrate production, validated containment/disposal, cooking/storage and regional performance remain research tasks. This profile does not provide a wild-lookalike key, a universal occupational protection prescription, a global legal conclusion or a guaranteed yield. [Source record](../sources/golden-oyster-research.md).

[^isc-canada]: [Golden Oyster Mushroom Invasive Profile — Invasive Species Centre](https://www.invasivespeciescentre.ca/golden-oyster-mushroom/).

[^mushroomexpert-citri]: [Michael Kuo, Pleurotus citrinopileatus (2024)](https://www.mushroomexpert.com/pleurotus_citrinopileatus.html).

[^kinokkusu-tamogi-logs]: [Kinokkusu, tamogitake log cultivation](https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html), strain table and introduction.
