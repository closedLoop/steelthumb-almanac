---
type: Procedure
title: Dry and refrigerate home-grown almonds
description: Air-drying endpoint and cold storage for hulled sweet almonds.
status: draft
sources:
- id: uc8407
  title: 'Perry, Harris, Giovanni, Metz and Bruhn — Nuts: Safe Methods for Home Gardeners to Harvest,
    Store, and Enjoy; UC ANR 8407, September 2010'
  resource: https://escholarship.org/content/qt6jg0d368/qt6jg0d368.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean
    kind: recommendation
    statement: Wash hands and use clean cracking surfaces, containers and drying screens.
    applicability:
      conditions: Home-grown identified sweet almonds, promptly hulled after harvest; California extension
        handling guidance.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed pages 2 and 7, safe handling and harvesting
  - id: dry
    kind: recommendation
    statement: Spread hulled almonds thinly with airflow, stir frequently, screen against animals, and
      shelter from rain.
    applicability:
      conditions: Home-grown identified sweet almonds, promptly hulled after harvest; California extension
        handling guidance.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: 'Printed pages 9–10, Hulling and Drying: Almonds'
  - id: endpoint
    kind: recommendation
    statement: 'Shell several samples: flexible kernels need more drying; a crisp, brittle break indicates
      storage dryness.'
    applicability:
      conditions: Home-grown identified sweet almonds, promptly hulled after harvest; California extension
        handling guidance.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed page 10, Almonds continuation
  - id: store
    kind: recommendation
    statement: Keep dried almonds in airtight, odor-resistant packaging; at 40°F or below, the guide gives
      about one year of refrigerated quality.
    applicability:
      conditions: Properly dried shelled or in-shell almonds; quality guidance, not a guaranteed safety
        period.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed page 12, Storage and Almonds
    quantity:
      property: refrigeration_temperature_maximum
      unit: degF
      value: 40
      basis: Properly dried almonds; approximately one year quality holding guidance.
  - id: bacteria
    kind: descriptive
    statement: Refrigeration or freezing does not eliminate Salmonella; normal appearance or texture cannot
      establish bacterial safety.
    applicability:
      conditions: Dryness and cold storage do not constitute a pathogen-kill process.
    evidence:
    - source_id: uc8407
      relation: supports
      locator: Printed page 2, Safe Handling of Nuts
  relations:
  - predicate: applies_to
    target: /crops/almond.md
---

# Dry and refrigerate home-grown almonds

## Before starting

Use identified sweet almonds from the [harvest procedure](harvest-almonds-california.md), with hulls removed promptly. Prepare protected drying space and refrigerator capacity. This route does not rescue moldy or contaminated nuts or provide a validated home pasteurization process.

## Dry, check, package

<a id="clean"></a>
Wash hands and use clean cracking surfaces, containers and drying screens.[^uc8407]

<a id="dry"></a>
Spread hulled almonds thinly with airflow, stir frequently, screen against animals, and shelter from rain.[^uc8407]

<a id="endpoint"></a>
Shell several samples: flexible kernels need more drying; a crisp, brittle break indicates storage dryness.[^uc8407]

<a id="store"></a>
Keep dried almonds in airtight, odor-resistant packaging; at 40°F or below, the guide gives about one year of refrigerated quality.[^uc8407]

## Interpret the endpoint

<a id="bacteria"></a>
Refrigeration or freezing does not eliminate Salmonella; normal appearance or texture cannot establish bacterial safety.[^uc8407]

Editorial follow-up: label the cultivar/batch, harvest and packaging dates; verify refrigerator temperature with a thermometer. Check packages for moisture, damage or unexpected changes. Hold a suspect batch out of use and ask a food-preservation adviser to assess it; do not use additional drying as a presumed contamination repair. If repeated samples remain flexible, continue the supported drying process and reassess airflow and weather. No fixed number of drying days or oven setting has been established here.

The [crop hub](../crops/almond.md) links growing guidance. Room-temperature storage, insect treatments, commercial pathogen controls and food preparation need separately reviewed instructions. [Source inspection](../sources/almond-postharvest-research.md).


[^uc8407]: [Perry, Harris, Giovanni, Metz and Bruhn — Nuts: Safe Methods for Home Gardeners to Harvest, Store, and Enjoy; UC ANR 8407, September 2010](https://escholarship.org/content/qt6jg0d368/qt6jg0d368.pdf).
