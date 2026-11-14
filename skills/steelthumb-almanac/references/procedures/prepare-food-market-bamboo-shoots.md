---
type: Procedure
title: Prepare fresh food-market bamboo shoots
description: FSANZ preparation sequence with narrow material scope and no preservation claim.
status: draft
sources:
- id: fsanz-bamboo2025
  title: Food Standards Australia New Zealand — Cassava and bamboo shoots, updated 2 October 2025
  resource: https://www.foodstandards.gov.au/consumer/prevention-of-foodborne-illness/cassava
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: peel
    kind: recommendation
    statement: Split fresh food-market bamboo shoots lengthwise, remove the outer leaves and trim fibrous
      tissue from the base.
    applicability:
      conditions: FSANZ consumer preparation for fresh bamboo shoots sold as food in Australia/New Zealand;
        not unidentified or arbitrary bamboo species.
    evidence:
    - source_id: fsanz-bamboo2025
      relation: supports
      locator: Bamboo shoots — preparation
  - id: slice
    kind: recommendation
    statement: Slice the prepared shoots thinly into strips.
    applicability:
      conditions: FSANZ consumer preparation for fresh bamboo shoots sold as food in Australia/New Zealand;
        not unidentified or arbitrary bamboo species.
    evidence:
    - source_id: fsanz-bamboo2025
      relation: supports
      locator: Bamboo shoots — preparation
  - id: boil
    kind: recommendation
    statement: Boil the thin strips in lightly salted water for 8–10 minutes.
    applicability:
      conditions: FSANZ consumer preparation for fresh bamboo shoots sold as food in Australia/New Zealand;
        not unidentified or arbitrary bamboo species.
    evidence:
    - source_id: fsanz-bamboo2025
      relation: supports
      locator: Bamboo shoots — preparation
    quantity:
      property: thin_strip_boiling_duration
      unit: min
      min: 8
      max: 10
      basis: After splitting, peeling, trimming and thin slicing; FSANZ market-food scope, not whole shoots.
  - id: discard
    kind: recommendation
    statement: Discard the cooking water.
    applicability:
      conditions: FSANZ consumer preparation for fresh bamboo shoots sold as food in Australia/New Zealand;
        not unidentified or arbitrary bamboo species.
    evidence:
    - source_id: fsanz-bamboo2025
      relation: supports
      locator: Bamboo shoots — preparation
  relations:
  - predicate: applies_to
    target: /crops/bamboo-shoots.md
---

# Prepare fresh food-market bamboo shoots

## Purpose and prerequisites

Prepare fresh shoots supplied as food, with supplier identity and any product-specific instructions retained. Have a knife, board, cooking pot, water and salt. This task does not identify wild plants or prove that shoots from an unknown ornamental bamboo are edible. Resolve species and preparation suitability with an appropriate food supplier before using homegrown material.

## Prepare and cook

<a id="peel"></a>
Split fresh food-market bamboo shoots lengthwise, remove the outer leaves and trim fibrous tissue from the base.[^fsanz-bamboo2025]

<a id="slice"></a>
Slice the prepared shoots thinly into strips.[^fsanz-bamboo2025]

<a id="boil"></a>
Boil the thin strips in lightly salted water for 8–10 minutes.[^fsanz-bamboo2025]

<a id="discard"></a>
Discard the cooking water.[^fsanz-bamboo2025]

The source specifies thin strips and lightly salted water without numerical slice thickness, salt concentration or batch loading. Those qualitative directions remain intact; no invented concentration or scaled industrial process is supplied. Keep the entire sequence together rather than applying its time range to intact shoots. Do not use raw tasting, water clarity or tenderness as an alternative safety endpoint.

## Follow-up and limits

After discarding the cooking water, use the prepared shoots in the intended dish. This method does not provide a storage life, fermentation, dehydration or home-canning process. If starting material or processing applicability is uncertain, resolve that before consumption; repeating a generic boil is not a species-identification method.

[Crop scope](../crops/bamboo-shoots.md) · [Source review](../sources/bamboo-shoots-research.md). This is published agency guidance, not an observed Almanac food-preparation outcome.


[^fsanz-bamboo2025]: [Food Standards Australia New Zealand — Cassava and bamboo shoots, updated 2 October 2025](https://www.foodstandards.gov.au/consumer/prevention-of-foodborne-illness/cassava).
