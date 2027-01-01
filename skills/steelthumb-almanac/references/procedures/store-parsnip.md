---
type: Procedure
title: Store harvested parsnip roots
description: Select, trim and refrigerate roots while monitoring conditions and quality.
status: draft
sources:
- id: isu-parsnip-storage
  title: Richard Jauron, Iowa State University Extension — How do I store parsnips?
    Updated 6 December 2024
  resource: https://yardandgarden.extension.iastate.edu/faq/how-do-i-store-parsnips
- id: umn-vegetable-storage
  title: University of Minnesota Extension — Harvesting and storing home garden vegetables;
    date not established
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/harvesting-and-storing-home-garden-vegetables
- id: johnnys-parsnip-production
  title: Johnny’s Selected Seeds — Parsnip Production, revision 11/07/2016
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw5e96cd10/assets/information/parsnip-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Select sound roots without decay and minimize bruising.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: umn-vegetable-storage
      relation: supports
      locator: Harvest, first two paragraphs
  - id: trim
    kind: recommendation
    statement: Trim foliage to within 1 inch of the root.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: isu-parsnip-storage
      relation: supports
      locator: Answer, postharvest trimming
    quantity:
      property: retained_foliage_length
      unit: inch
      value: 1
      basis: Source says within this distance of the root; not removal of an inch
        of root tissue.
  - id: conditions
    kind: recommendation
    statement: Iowa specifies 32°F and 95–98% relative humidity for parsnip storage.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: isu-parsnip-storage
      relation: supports
      locator: Answer, storage conditions
    quantity:
      property: storage_relative_humidity
      unit: percent
      min: 95
      max: 98
      basis: Storage environment; temperature separately 32°F (0°C).
  - id: bag
    kind: recommendation
    statement: Use perforated plastic bags in the refrigerator for small quantities.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: isu-parsnip-storage
      relation: supports
      locator: Answer, small-quantity storage
  - id: freeze
    kind: recommendation
    statement: Do not allow stored parsnip roots to freeze.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: umn-vegetable-storage
      relation: supports
      locator: Parsnips, storage bullets
  - id: unwashed
    kind: descriptive
    statement: Johnny’s permits storing parsnip roots washed or unwashed.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: johnnys-parsnip-production
      relation: supports
      locator: PDF p.2, Storage
  - id: separate
    kind: recommendation
    statement: Keep stored parsnips apart from ethylene-producing fruit and vegetables.
    applicability:
      conditions: Harvested cultivated parsnip roots; fresh-storage guidance, not
        preservation processing or a safety shelf-life guarantee.
    evidence:
    - source_id: johnnys-parsnip-production
      relation: supports
      locator: PDF p.2, Storage
  relations:
  - predicate: applies_to
    target: /crops/parsnip.md
---

# Store harvested parsnip roots

Start with identified cultivated [parsnip roots](../crops/parsnip.md) collected by the [harvest task](harvest-parsnip.md). Have a clean trimming tool, perforated produce bags, labels and a refrigerator with a thermometer. Use the existing [handling protection](care-for-parsnip.md#handling). This is an editorial combination of the sources below, not a tested White Gem storage trial.

## Select and prepare

<a id="select"></a>
Select sound roots without decay and minimize bruising.[^umn-vegetable-storage]

<a id="trim"></a>
Trim foliage to within 1 inch of the root.[^isu-parsnip-storage]

<a id="unwashed"></a>
Johnny’s permits storing parsnip roots washed or unwashed.[^johnnys-parsnip-production]

This branch selects unwashed roots; keep them separate from ready-to-eat food and retain a separate washing/preparation step before use. It does not specify a sanitizing wash or make soiled roots ready to eat. Set damaged or questionable roots aside for separate assessment rather than mixing them into the keeping batch.

## Pack and place

<a id="bag"></a>
Use perforated plastic bags in the refrigerator for small quantities.[^isu-parsnip-storage]

<a id="conditions"></a>
Iowa specifies 32°F and 95–98% relative humidity for parsnip storage.[^isu-parsnip-storage] The temperature equals 0°C; it is a storage target, not permission to freeze roots.

<a id="freeze"></a>
Do not allow stored parsnip roots to freeze.[^umn-vegetable-storage]

<a id="separate"></a>
Keep stored parsnips apart from ethylene-producing fruit and vegetables.[^johnnys-parsnip-production]

Label the batch with harvest/storage dates and cultivar. Editorial commissioning: measure temperature at the roots' location rather than relying on the appliance dial. If available, use a humidity sensor suitable for high-RH conditions. A bag does not establish that the target humidity has been achieved; do not claim optimal conditions from packaging alone. Maintain ventilation through the perforations.

## Inspect and respond

Editorial follow-up: inspect roots and packaging regularly and record their condition. Shriveling prompts a check of moisture loss, bag condition and temperature. Condensation or decay prompts a check of blocked perforations, wet surfaces and affected roots. Separate suspect produce and obtain food-handling advice; this page supplies no trimming-to-salvage rule. If roots freeze, this task no longer establishes their quality or keeping period. Correct the storage condition and reassess remaining roots without promising recovery of damaged tissue.

No fixed keeping duration is selected: source estimates differ, and a household refrigerator may not maintain the stated conditions. Plan use from actual condition and measured storage history, not a maximum printed elsewhere. Canning, pickling, intentional freezing and cooked-food storage need their own processes. [Source comparison and limits](../sources/parsnip-storage-research.md).

[^isu-parsnip-storage]: [Jauron — How do I store parsnips?](https://yardandgarden.extension.iastate.edu/faq/how-do-i-store-parsnips).
[^umn-vegetable-storage]: [UMN — Harvesting and storing home garden vegetables](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/harvesting-and-storing-home-garden-vegetables).
[^johnnys-parsnip-production]: [Johnny’s — Parsnip Production](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw5e96cd10/assets/information/parsnip-production.pdf).
