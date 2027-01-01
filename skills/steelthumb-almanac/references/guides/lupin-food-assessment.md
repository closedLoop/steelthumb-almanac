---
type: Guide
title: Assess lupin grain before food use
description: Separate low-alkaloid breeding, harvested-batch testing, processing and allergy considerations.
status: draft
sources:
- id: fibl-alkaloid
  title: Ivraina Brändle, Christine Arncken, Ursula Kretzschmar, Ludivine Nicod and Mariateresa Lazzaro
    — Alkaloid analysis in lupins, FiBL 1763, 2024
  resource: https://www.fibl.org/fileadmin/documents/shop/1763-alkaloid-analysis-lupins.pdf
- id: bfr-lupin
  title: 'German Federal Institute for Risk Assessment — Alkaloids and allergies: current data on health
    risks from lupin seeds in food, 2025'
  resource: https://www.bfr.bund.de/en/opinions/alkaloids-and-allergies-current-data-on-health-risks-from-lupin-seeds-in-food/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: analysis
    kind: recommendation
    statement: FiBL recommends laboratory alkaloid analysis of harvested grain; species, cultivar and
      environment affect the result.
    applicability:
      conditions: Harvest-batch assessment; a seed label does not measure the new harvest.
    evidence:
    - source_id: fibl-alkaloid
      relation: supports
      locator: Page 1, introduction and final paragraphs
  - id: sampling
    kind: recommendation
    statement: Take a representative sample after initial cleaning for alkaloid analysis.
    applicability:
      conditions: Sample method and quantity must suit the actual lot and laboratory.
    evidence:
    - source_id: fibl-alkaloid
      relation: supports
      locator: Page 4, When does the sampling take place?
  - id: home-method
    kind: descriptive
    statement: BfR’s 2025 assessment does not recommend a general household method for debittering bitter
      lupin seeds.
    applicability:
      conditions: Evidence limitations of household processing; not a recipe.
    evidence:
    - source_id: bfr-lupin
      relation: supports
      locator: Section 3.2.1.1.4, concluding paragraphs; section 3.3(5)
  - id: allergen
    kind: descriptive
    statement: Lupin can cause allergic reactions, including cross-reactions in people with peanut allergy.
    applicability:
      conditions: Separate hazard from alkaloids; no individual allergy diagnosis.
    evidence:
    - source_id: bfr-lupin
      relation: supports
      locator: Section 3.2.4.3 and section 3.3(7)
---

# Assess lupin grain before food use

<a id="analysis"></a>
FiBL recommends laboratory alkaloid analysis of harvested grain; species, cultivar and environment affect the result.[^fibl-alkaloid]

<a id="sampling"></a>
Take a representative sample after initial cleaning for alkaloid analysis.[^fibl-alkaloid]

<a id="home-method"></a>
BfR’s 2025 assessment does not recommend a general household method for debittering bitter lupin seeds.[^bfr-lupin]

<a id="allergen"></a>
Lupin can cause allergic reactions, including cross-reactions in people with peanut allergy.[^bfr-lupin]

The [Celina evidence comparison](../cultivars/celina-white-lupin.md) illustrates why named stock still needs lot-specific assessment.

Before planting for food, ask the seed supplier and intended laboratory/processor how the exact species, cultivar and small harvest lot will be assessed. Retain the batch identifier through cleaning, sampling and processing. Obtain the laboratory's sample instructions and a qualified interpretation for the intended finished food; this guide sets no universal legal threshold or safe serving amount.

A visibly mature crop or a “sweet” label does not complete that assessment. Do not use tasting as the analytical release test for an unknown harvest. If the assessment or suitable food-processing route cannot be obtained, keep the batch out of the planned food use rather than substituting an improvised soak or fermentation.

The 2024 FiBL document describes traditional debittering methods, while the later BfR review explicitly identifies insufficient validation for general home recommendations. This collection records that difference and does not reproduce a debittering schedule. Nor does it treat a food-testing result as a complete storage, cooking or allergen-management protocol.

The Mediterranean and Andean food traditions remain research topics requiring their own species, processing and evidence context. [Harvest handling](../procedures/harvest-white-lupin.md) · [Crop hub](../crops/lupin-edible-cultivars.md) · [Source review](../sources/lupin-food-research.md).


[^fibl-alkaloid]: [Ivraina Brändle, Christine Arncken, Ursula Kretzschmar, Ludivine Nicod and Mariateresa Lazzaro — Alkaloid analysis in lupins, FiBL 1763, 2024](https://www.fibl.org/fileadmin/documents/shop/1763-alkaloid-analysis-lupins.pdf).
[^bfr-lupin]: [German Federal Institute for Risk Assessment — Alkaloids and allergies: current data on health risks from lupin seeds in food, 2025](https://www.bfr.bund.de/en/opinions/alkaloids-and-allergies-current-data-on-health-risks-from-lupin-seeds-in-food/).
