---
type: Cultivar
title: Dessie teff
description: Named selection with two-season western Türkiye sowing-date evidence and explicit irrigation
  and harvest limits.
status: draft
sources:
- id: geren-dessie2020
  title: Hakan Geren, Tugce Ozdogan Cavdar, Aleksandar Simic and Zeljko S. Dzeletovic — Effect of Different
    Sowing Dates on the Grain Yield and Some Yield Characteristics of Teff; Turkish Journal of Field Crops
    25(2), 107–113 (2020), DOI 10.17557/tjfc.831853
  resource: https://dergipark.org.tr/en/download/article-file/1416922
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: The study used the Dessie teff cultivar sourced from South Idaho, USA.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 108, Experimental treatments and design
  - id: rows
    kind: descriptive
    statement: Researchers used rows 17.5 cm apart.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 108, Experimental treatments and design
    quantity:
      property: trial_row_spacing
      value: 17.5
      unit: cm
      basis: Actual experimental establishment method; not an independently optimized home-garden setting.
  - id: depth
    kind: descriptive
    statement: The seed was hand-sown at a depth of 1 cm.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 108, Experimental treatments and design
    quantity:
      property: trial_sowing_depth
      value: 1
      unit: cm
      basis: Actual experimental establishment method; not an independently optimized home-garden setting.
  - id: rate
    kind: descriptive
    statement: The trial sowing rate was 20 kg/ha.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 108, Experimental treatments and design
    quantity:
      property: trial_seed_rate
      value: 20
      unit: kg/ha
      basis: Actual experimental establishment method; not an independently optimized home-garden setting.
  - id: irrigation
    kind: descriptive
    statement: An overhead sprinkler system was installed in both trial seasons.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 108, Experimental treatments and design
  - id: date-result
    kind: descriptive
    statement: Among the tested dates, 15 April sowing had the highest reported two-year average total
      grain yield.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 109, Table 3; p. 111, Grain yield
  - id: second-failure
    kind: descriptive
    statement: The 15 July sowing produced no grain at the second harvest in either year.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: pp. 110–111, Thousand-grain weight and Grain yield discussion
  - id: lodging
    kind: descriptive
    statement: Partial lodging occurred, but researchers did not score it.
    applicability:
      conditions: Dessie, private farm at Söke–Aydın, Türkiye, sandy soil, 2015 and 2016; irrigated-system
        trial context, not a Mediterranean-wide sowing recommendation or another cultivar’s protocol.
    evidence:
    - source_id: geren-dessie2020
      relation: supports
      locator: p. 110, Plant height discussion
  relations:
  - predicate: cultivar_of
    target: /crops/teff.md
---

# Dessie teff

Use this profile when evaluating Dessie as a [grain teff](../crops/teff.md) option. The cited field study was conducted at Söke–Aydın in western Türkiye in 2015 and 2016. It supplies cultivar-specific trial evidence, not current seed availability or a complete local planting plan.

## Identify material and retain establishment context

<a id="identity"></a>The study used the Dessie teff cultivar sourced from South Idaho, USA.[^geren-dessie2020]

<a id="rows"></a>Researchers used rows 17.5 cm apart.[^geren-dessie2020]

<a id="depth"></a>The seed was hand-sown at a depth of 1 cm.[^geren-dessie2020]

<a id="rate"></a>The trial sowing rate was 20 kg/ha.[^geren-dessie2020]

<a id="irrigation"></a>An overhead sprinkler system was installed in both trial seasons.[^geren-dessie2020]

The source does not provide an executable sprinkler schedule or total applied water. Do not describe the trial as rainfed or infer irrigation demand from rainfall alone. The depth above differs from the forage-derived ceiling in the [A. L. White pilot](../procedures/sow-teff-grain.md#depth); these are different materials and evidence contexts, not interchangeable settings. Ask the seed supplier and local agronomist to resolve depth and season for the actual lot. The trial did not optimize each establishment input independently.

## Read the sowing-date comparison

<a id="date-result"></a>Among the tested dates, 15 April sowing had the highest reported two-year average total grain yield.[^geren-dessie2020]

<a id="second-failure"></a>The 15 July sowing produced no grain at the second harvest in either year.[^geren-dessie2020]

<a id="lodging"></a>Partial lodging occurred, but researchers did not score it.[^geren-dessie2020]

The experiment compared mid-April, mid-May, mid-June and mid-July planting, with first and second harvests recorded separately. A date in the harvest table does not prove that harvest yielded grain. The failed second grain harvest must stay visible when considering regrowth. Neither a repeat harvest nor the same sowing-date ranking is guaranteed in a different climate, season or water regime.

For a field with falling stems, retain weather, irrigation, nutrient and grain-stage observations and obtain a local assessment; this study supplies no scored lodging resistance or rescue treatment. Do not select Dessie as lodging-resistant merely because a grain yield was reported.

## Before growing and using grain

Confirm authenticated seed, frost/soil conditions, local water and nutrient inputs, operational maturity cues and equipment before adopting a production plan. The [harvest and cleaning task](../procedures/harvest-and-clean-teff-grain.md) keeps its cultivar scopes; it is not proof of a measured Dessie storage endpoint. The study’s reported harvest moisture and subsequent drying description do not establish a calibrated household storage method.

No grain-yield coefficient or fixed days-to-maturity is adopted here. Full plot-to-food performance, storage, containers, greenhouse and soilless systems remain unresolved. See [original-source inspection](../sources/teff-dessie-research.md). No household outcome is invented.

[^geren-dessie2020]: [Hakan Geren, Tugce Ozdogan Cavdar, Aleksandar Simic and Zeljko S. Dzeletovic — Effect of Different Sowing Dates on the Grain Yield and Some Yield Characteristics of Teff; Turkish Journal of Field Crops 25(2), 107–113 (2020), DOI 10.17557/tjfc.831853](https://dergipark.org.tr/en/download/article-file/1416922).
