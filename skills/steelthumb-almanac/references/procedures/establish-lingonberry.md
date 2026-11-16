---
type: Procedure
title: 'Establish and maintain lingonberries'
description: 'Acidify and build raised organic beds, avoid chloride/sodium salts and excess nitrogen, space by regional practice, mulch with untreated acidic bark or sawdust, and alternate dormant strip mowing.'
status: draft
sources:
- id: osu-pnw583
  title: 'Oregon State University Extension PNW 583-E — Lingonberry Production Guide for the Pacific Northwest'
  resource: https://extension.oregonstate.edu/sites/extd8/files/documents/pnw583.pdf
- id: umass-lingonberry
  title: 'UMass CAFE — Lingonberry: An Attractive Landscape Plant and a Unique Small Fruit'
  resource: https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/lingonberry-attractive-landscape-plant-unique-small-fruit
- id: mofga-lingonberry
  title: 'MOFGA — Grow Your Own Lingonberries'
  resource: https://www.mofga.org/resources/fruit/lingonberries/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: preplant-soil-bed
    kind: recommendation
    statement: 'Eliminate perennial weeds a season ahead, adjust soil pH to roughly 4.3 to 5.5 (near 5.0 with elemental sulfur the autumn prior if pH is high, plus 7 to 10 lb pre-moistened peat moss per 100 sq ft in garden soils or 10 tons/A incorporated organic matter), form 4-to-8-inch raised beds if drainage is slow, and verify irrigation water is low in chloride, sodium, and calcium.'
    quantity:
      property: raised_bed_height
      min: 4
      max: 8
      unit: in
    applicability:
      conditions: Heavier loams benefit from raised beds and subsurface drainage against Phytophthora root rot.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 6-8 (Cultural management, Irrigation)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Site and Soil'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Preparation and site selection'
  - id: planting-stock-spacing
    kind: recommendation
    statement: 'Use clean tissue-cultured or potted nursery plants including 10 percent pollinizer cultivars; plant roots 2 to 3 inches deep spaced 8 to 18 inches apart in 24-to-36-inch Pacific Northwest raised centers, or 12 to 18 inches apart in 3-to-4-foot New England rows.'
    quantity:
      property: in_row_spacing_pnw
      min: 8
      max: 18
      unit: in
    applicability:
      conditions: Regional bed geometry reflects Oregon mechanical/raised rows versus New England hand-managed garden rows.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 4, 7-8 (Pollination, Propagation, Planting)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Planting and Culture'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Planting and spacing'
  - id: untreated-acidic-mulch
    kind: recommendation
    statement: 'Apply 4 to 6 inches of organic mulch around PNW plants right after planting (replenish every 3 to 6 years) or 2 to 3 inches of peat moss, bark, or partially decomposed untreated sawdust in New England topped annually by at least 2 inches; hand-weed shallow roots carefully because lingonberries compete poorly and dislike deep cultivation.'
    quantity:
      property: initial_mulch_depth_pnw
      min: 4
      max: 6
      unit: in
    applicability:
      conditions: Avoid wood mulches treated with preservatives against decomposition and pull weeds without disturbing shallow rhizomes.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 8-9 (Mulches, Weeds)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Planting and Culture'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Mulching and weeding'
  - id: conservative-irrigation-fertility
    kind: recommendation
    statement: 'Supply roughly 0.5 to 1.0 inch of low-salt water per week via drip or trickle without letting the soil dry out completely, and feed sparingly using chloride-free ammonium nitrogen (20 to 40 lb N/A/yr in years 1 to 5 and 40 lb N/A mature, never exceeding 60 lb N/A) or skip feeding in rich mulched home beds showing several inches of annual shoot growth.'
    quantity:
      property: nitrogen_upper_threshold
      value: 60
      unit: lb/acre/yr
    applicability:
      conditions: Koralle and Red Pearl are especially sensitive to excess fertilizer salts and late fall soft growth.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 8-9 (Fertility, Irrigation)'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Fertilizer restraint'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Maintenance'
  - id: winter-protection-alternate-mowing
    kind: recommendation
    statement: 'Protect snowless beds with straw mulch, overhead frost water, or floating row covers when temperatures drop below 10 degrees F (-12 degrees C), withhold pruning for the first 4 to 6 years while plants establish, and then mow alternate rows or strips down to 2 to 3 inches during early spring dormancy every 2 to 6 years to renew unbranched 1-year fruiting wood without forfeiting the entire crop.'
    quantity:
      property: alternate_row_mow_height
      min: 2
      max: 3
      unit: in
    applicability:
      conditions: Mature rhizomatous mats 5+ years old; flowers form on 1-year branch tips so mowed rows rest one season.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 2, 9 (Climate, Pruning)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Maintenance'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Winter injury and strip mowing'
  relations:
  - predicate: applies_to
    target: /crops/lingonberry.md
---

# Establish and maintain lingonberries

Establish verified [lingonberry](../crops/lingonberry.md) plantings with clean tissue-cultured or potted stock, salt-free acidic moisture, and zero root disturbance.

## Pre-plant site preparation and planting

<a id="preplant-soil-bed"></a>
Eliminate perennial weeds a season ahead, adjust soil pH to roughly 4.3 to 5.5 (near 5.0 with elemental sulfur the autumn prior if pH is high, plus 7 to 10 lb pre-moistened peat moss per 100 sq ft in garden soils or 10 tons/A incorporated organic matter), form 4-to-8-inch raised beds if drainage is slow, and verify irrigation water is low in chloride, sodium, and calcium.[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry]

<a id="planting-stock-spacing"></a>
Use clean tissue-cultured or potted nursery plants including 10% pollinizer cultivars (`Red Pearl` or `Sussi` paired with yielding types like `Erntesegen`, `Koralle`, or `Sanna`), skipping seedlings and dividing fields cautiously because rhizome divisions can transfer root pathogens.[^osu-pnw583][^umass-lingonberry] Plant roots 2 to 3 inches deep spaced 8 to 18 inches apart in 24-to-36-inch Pacific Northwest raised centers, or 12 to 18 inches apart in 3-to-4-foot New England rows (plants fill in slowly over 4 to 7 years).[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry]

## Mulching, moisture, and nitrogen restraint

<a id="untreated-acidic-mulch"></a>
Apply 4 to 6 inches of organic mulch around Pacific Northwest plants right after planting (replenish every 3 to 6 years), or 2 to 3 inches of peat moss, bark, or partially decomposed untreated sawdust in New England topped annually by at least 2 inches; hand-weed shallow roots carefully because lingonberries compete poorly and dislike deep cultivation.[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry] Never use preservative-treated wood mulches.[^umass-lingonberry] Mulched home beds can yield up to four times as much fruit as unmulched ground.[^mofga-lingonberry]

<a id="conservative-irrigation-fertility"></a>
Supply roughly 0.5 to 1.0 inch of low-salt water per week via drip or trickle without letting the soil dry out completely (drought concentrates soil salts and burns shallow roots), while avoiding chronic over-irrigation on heavy soils.[^osu-pnw583][^mofga-lingonberry] Feed sparingly using chloride-free ammonium nitrogen—20 to 40 lb N/A/yr in years 1 to 5 and 40 lb N/A mature, never exceeding 60 lb N/A—or omit extra fertilizer in mulched home gardens already adding several inches of new annual growth.[^osu-pnw583][^mofga-lingonberry][^umass-lingonberry]

## Cold protection and alternate-row renewal

<a id="winter-protection-alternate-mowing"></a>
Protect snowless beds with straw mulch, overhead frost water, or floating row covers when temperatures drop below 10°F (-12°C), withhold pruning for the first 4 to 6 years while plants establish, and then mow alternate rows or strips down to 2 to 3 inches during early spring dormancy every 2 to 6 years to renew unbranched 1-year fruiting wood without forfeiting the entire crop.[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry]

[^osu-pnw583]: [Oregon State University Extension PNW 583-E — Lingonberry Production Guide for the Pacific Northwest](https://extension.oregonstate.edu/sites/extd8/files/documents/pnw583.pdf).
[^umass-lingonberry]: [UMass CAFE — Lingonberry: An Attractive Landscape Plant and a Unique Small Fruit](https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/lingonberry-attractive-landscape-plant-unique-small-fruit).
[^mofga-lingonberry]: [MOFGA — Grow Your Own Lingonberries](https://www.mofga.org/resources/fruit/lingonberries/).
