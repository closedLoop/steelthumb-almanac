---
type: Procedure
title: Refrigerate and prepare fresh lion’s mane
description: Breathable packaging, monitored cooling and cleaning; no guaranteed storage
  duration.
status: draft
sources:
- id: unh-specialty-mushroom-quality
  title: Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty
    Mushrooms; undated HTML
  resource: https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet
- id: mushroom-council-lions-mane
  title: Mushroom Council — Lion’s Mane; undated
  resource: https://www.mushroomcouncil.com/mushroom-101/varieties/lions-mane/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hands
    kind: recommendation
    statement: Wash hands with soap and clean water for 20 seconds before handling.
    applicability:
      conditions: Fresh, identified cultivated Hericium erinaceus; home harvest with
        explicitly adapted UNH specialty-mushroom market handling.
    evidence:
    - source_id: unh-specialty-mushroom-quality
      relation: supports
      locator: Worker Personal Hygiene/Health
    quantity:
      property: handwashing_duration
      unit: s
      value: 20
      basis: Handler hygiene before harvest/handling.
  - id: bag
    kind: recommendation
    statement: Use a porous paper bag for refrigerated lion’s mane.
    applicability:
      conditions: Fresh, identified cultivated Hericium erinaceus; home harvest with
        explicitly adapted UNH specialty-mushroom market handling.
    evidence:
    - source_id: mushroom-council-lions-mane
      relation: supports
      locator: Handling
  - id: airflow
    kind: recommendation
    statement: Do not seal fresh mushrooms in airtight containers.
    applicability:
      conditions: Fresh, identified cultivated Hericium erinaceus; home harvest with
        explicitly adapted UNH specialty-mushroom market handling.
    evidence:
    - source_id: unh-specialty-mushroom-quality
      relation: supports
      locator: Market Packaging
  - id: market-cold
    kind: recommendation
    statement: UNH advises storage below 40°F for farmers’ market mushrooms and thermometer
      monitoring.
    applicability:
      conditions: Fresh, identified cultivated Hericium erinaceus; home harvest with
        explicitly adapted UNH specialty-mushroom market handling.
    evidence:
    - source_id: unh-specialty-mushroom-quality
      relation: supports
      locator: Refrigeration, final paragraph
  - id: clean
    kind: recommendation
    statement: Brush off debris, or briefly rinse and pat dry; do not submerge lion’s
      mane.
    applicability:
      conditions: Fresh, identified cultivated Hericium erinaceus; home harvest with
        explicitly adapted UNH specialty-mushroom market handling.
    evidence:
    - source_id: mushroom-council-lions-mane
      relation: supports
      locator: Handling, cleaning paragraph
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
---

# Refrigerate and prepare fresh lion’s mane

Start with a fresh, confidently identified cultivated [lion’s mane](../crops/lions-mane.md) harvest. The species-specific source covers H. erinaceus; other Hericium species need their own assessment. Retain culture identity and harvest date. See [outdoor harvest](harvest-lions-mane-outdoors.md), including rejection of moldy specimens.

Have a clean paper bag, refrigerator, thermometer, label and clean preparation tools. This task combines Mushroom Council handling with UNH specialty-mushroom guidance; applying its market cooling advice to a home harvest is an explicit editorial adaptation.

## Pack and cool

<a id="hands"></a>
Wash hands with soap and clean water for 20 seconds before handling.[^unh-specialty-mushroom-quality]

<a id="bag"></a>
Use a porous paper bag for refrigerated lion’s mane.[^mushroom-council-lions-mane]

<a id="airflow"></a>
Do not seal fresh mushrooms in airtight containers.[^unh-specialty-mushroom-quality]

<a id="market-cold"></a>
UNH advises storage below 40°F for farmers’ market mushrooms and thermometer monitoring.[^unh-specialty-mushroom-quality] This is approximately 4.4°C, a converted upper threshold rather than a full optimum range or a validated shelf-life endpoint. For transport, UNH describes coolers with ice packs.[^unh-specialty-mushroom-quality]

Label the bag with harvest date and identity; put it in the refrigerator and record the measured temperature. Editorial monitoring: check temperature and condition while held. If wet packaging, slime or unusual odor develops, withhold affected mushrooms from food and investigate packaging, temperature history and sanitation. Opening a bag is not a demonstrated rescue treatment. Seek local food-safety advice when handling history is uncertain; appearance alone cannot certify safety.

## Prepare for cooking

<a id="clean"></a>
Brush off debris, or briefly rinse and pat dry; do not submerge lion’s mane.[^mushroom-council-lions-mane]

Do this when preparing to cook. This task ends at cleaned ingredients; it does not supply a cooking, canning, drying or freezing process. Use a separately researched preparation method.

## Limits and next decisions

No number of storage days is promised. A household refrigerator, a controlled experiment and commercial cold storage are different settings. Read the [source-scope review](../sources/lions-mane-storage-research.md) before adopting published durations, humidity settings or experimental packaging. Investigate species-specific quality and safety under the actual package and temperature history before making a market shelf-life claim.


[^unh-specialty-mushroom-quality]: [Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty Mushrooms; undated HTML](https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet).

[^mushroom-council-lions-mane]: [Mushroom Council — Lion’s Mane; undated](https://www.mushroomcouncil.com/mushroom-101/varieties/lions-mane/).
