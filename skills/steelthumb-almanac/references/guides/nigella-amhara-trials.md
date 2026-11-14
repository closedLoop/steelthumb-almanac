---
type: Guide
title: 'Nigella: interpreting the Amhara field trials'
description: Regional trial context for choosing planting evidence without inventing a complete protocol.
status: draft
sources:
- id: kassa-nigella2026
  title: Azeze Wubie Kassa et al. (2026) — Stability analysis of seed yield and agronomic performance
    of black cumin (Nigella Sativa L.) genotypes in Amhara Region, Ethiopia; PLOS One 21(8):e0355682
  resource: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355682
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: setting
    kind: descriptive
    statement: The methods describe rain-fed trials at Takusa and Dembia in both 2021 and 2022, Sirinka
      in 2021 and Adet in 2022.
    applicability:
      conditions: Reported rain-fed Amhara genotype trials, 2021–2022; trial methods, not an optimized
        planting-density experiment.
    evidence:
    - source_id: kassa-nigella2026
      relation: supports
      locator: Materials and methods — Description of the study area
  - id: layout
    kind: descriptive
    statement: The trial drilled seed at 10 kg/ha in rows 30 cm apart and thinned emerged plants to 10
      cm within rows.
    applicability:
      conditions: Reported rain-fed Amhara genotype trials, 2021–2022; trial methods, not an optimized
        planting-density experiment.
    evidence:
    - source_id: kassa-nigella2026
      relation: supports
      locator: Treatments and Experimental Setup
    quantity:
      property: trial_seed_rate
      unit: kg/ha
      value: 10
      basis: Seed mass per field area; final spacing retained in statement.
  - id: harvest-method
    kind: descriptive
    statement: Researchers harvested at capsule browning before seed shattering and sun-dried the pods.
    applicability:
      conditions: Reported rain-fed Amhara genotype trials, 2021–2022; trial methods, not an optimized
        planting-density experiment.
    evidence:
    - source_id: kassa-nigella2026
      relation: supports
      locator: Data collection
---

# Nigella: interpreting the Amhara field trials

<a id="setting"></a>
The methods describe rain-fed trials at Takusa and Dembia in both 2021 and 2022, Sirinka in 2021 and Adet in 2022.[^kassa-nigella2026]

<a id="layout"></a>
The trial drilled seed at 10 kg/ha in rows 30 cm apart and thinned emerged plants to 10 cm within rows.[^kassa-nigella2026]

<a id="harvest-method"></a>
Researchers harvested at capsule browning before seed shattering and sun-dried the pods.[^kassa-nigella2026]

This evidence concerns [culinary nigella](../crops/nigella-seed.md). The [Tena selection](../cultivars/nigella-tena.md) emerged from the breeding work. Match planting-stock identity, season, rainfall and local soil before considering a transfer. A seed-rate unit does not specify seed viability, sowing depth or how many plants will establish.

The reported layout is an alternative to the [supplier sowing route](../procedures/sow-culinary-nigella.md). It was used to compare genotypes, so this experiment does not establish an optimum density. Do not combine the trial seed rate with a different supplier's spacing and describe the mixture as tested.

The methods include fertilizer and insecticide inputs; their rates are not adopted here as current garden recommendations. A locally matched nutrient plan and identified pest problem remain necessary. Sowing depth, precise calendar date and a complete water-management protocol are not supplied by these adopted claims.

## Applying the harvest evidence

The trial's cut-and-dry stage differs from the supplier's fully dry-head collection. The [maintained harvest task](../procedures/harvest-culinary-nigella.md) explains collection and cleaning. This paper does not provide a drying duration or measured food-storage endpoint. Keep browning, drying and stored-seed condition as separate observations; a brown capsule alone does not establish safe sealed storage.

To investigate poor establishment, record actual seed lot, depth, rainfall and surviving stand before attributing it to cultivar. For poor seed set or damaged capsules, use the [care checks](../procedures/tend-culinary-nigella.md) and obtain local diagnosis. These are editorial follow-up suggestions, not reported experimental interventions.

Request the regional extension package and compare it with the original methods before adopting a full field route. Container, greenhouse and soilless transfer remain untested. [Source limitations](../sources/nigella-research.md).


[^kassa-nigella2026]: [Azeze Wubie Kassa et al. (2026) — Stability analysis of seed yield and agronomic performance of black cumin (Nigella Sativa L.) genotypes in Amhara Region, Ethiopia; PLOS One 21(8):e0355682](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355682).
