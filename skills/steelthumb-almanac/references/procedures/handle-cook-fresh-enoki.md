---
type: Procedure
title: Handle, trim and cook fresh enoki
description: Source-specific preparation and boiling guidance, with recall, cross-contamination
  and cold-storage decisions.
status: draft
sources:
- id: fsanz-enoki-consumer
  title: FSANZ — Listeria monocytogenes and imported fresh enoki mushrooms; updated
    2025-10-02
  resource: https://www.foodstandards.gov.au/consumer/prevention-of-foodborne-illness/listeria-monocytogenes-and-imported-fresh-enoki-mushrooms
- id: canada-enoki-2024
  title: 'Health Canada/CFIA — Imported raw Enoki mushrooms: safe food practices;
    2024-09-10, RA-76024'
  resource: https://recalls-rappels.canada.ca/en/alert-recall/imported-raw-enoki-mushrooms-what-you-need-know-safe-food-practices
- id: zennoh-nagano-enoki
  title: JA Zennoh Nagano — えのきたけ; undated
  resource: https://www.nn.zennoh.or.jp/products/mushrooms/enoki
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: recall
    kind: recommendation
    statement: Check current product recalls; do not eat recalled enoki, and return
      or discard the affected product.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: fsanz-enoki-consumer
      relation: supports
      locator: What to do, first bullet
  - id: separate
    kind: recommendation
    statement: Keep raw enoki separate from ready-to-eat foods.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: fsanz-enoki-consumer
      relation: supports
      locator: What to do, cold storage/separation bullet
  - id: hygiene
    kind: recommendation
    statement: Wash hands with soap and warm water for at least 20 seconds before
      and after handling raw enoki; wash utensils, counters and cutting boards before
      and after handling.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: canada-enoki-2024
      relation: supports
      locator: What you should do, hygiene bullet
  - id: trim
    kind: descriptive
    statement: JA Zennoh Nagano trims the substrate-bearing base, approximately 2–3
      cm for its crop, and removes adhering substrate or rinses lightly before cooking.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: zennoh-nagano-enoki
      relation: supports
      locator: おすすめの食べ方
  - id: boil
    kind: descriptive
    statement: FSANZ recommends boiling fresh enoki for at least two minutes and cooking
      until steaming hot.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: fsanz-enoki-consumer
      relation: supports
      locator: What to do, cooking bullet
  - id: canada-heat
    kind: descriptive
    statement: Canada advises thorough cooking at 70°C for at least two minutes to
      reduce enoki food-safety risk.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: canada-enoki-2024
      relation: supports
      locator: What you should do, cooking bullet
  - id: canada-cold
    kind: descriptive
    statement: Canada advises refrigerating raw enoki at 4°C (40°F) or below promptly
      after bringing it home.
    applicability:
      conditions: Authenticated cultivated fresh enoki for food. Canadian advice concerns
        imported raw enoki; FSANZ consumer advice concerns fresh enoki; Japanese base
        length is regional product guidance, not a universal cut for every home culture.
    evidence:
    - source_id: canada-enoki-2024
      relation: supports
      locator: What you should do, refrigeration bullet
  relations:
  - predicate: applies_to
    target: /crops/enoki-cultivated.md
---

# Handle, trim and cook fresh enoki

Start with authenticated [cultivated enoki](../crops/enoki-cultivated.md) intended for food. Retain supplier/lot and harvest or purchase date. This task concerns fresh fruiting bodies, not spawn, culture blocks, dried mushrooms or a wild identification test. For a home harvest, retain the kit's identity and consult its provider about unexpected growth or deterioration before food use.

Have clean preparation tools, a pan and water for the boiling route, a timer, and refrigerated storage ready. These sources supply different regional handling instructions; the steps below name their owners instead of implying one jointly validated recipe.

## Check and prepare

<a id="recall"></a>
Check current product recalls; do not eat recalled enoki, and return or discard the affected product.[^fsanz-enoki-consumer]

<a id="separate"></a>
Keep raw enoki separate from ready-to-eat foods.[^fsanz-enoki-consumer]

<a id="hygiene"></a>
Wash hands with soap and warm water for at least 20 seconds before and after handling raw enoki; wash utensils, counters and cutting boards before and after handling.[^canada-enoki-2024]

<a id="trim"></a>
JA Zennoh Nagano trims the substrate-bearing base, approximately 2–3 cm for its crop, and removes adhering substrate or rinses lightly before cooking.[^zennoh-nagano-enoki]

For home-grown clusters, identify the actual substrate-bearing base rather than automatically discarding a fixed length. Removal and rinsing address debris; neither replaces cooking. A fresh appearance or normal smell does not prove freedom from Listeria.[^canada-enoki-2024] A recall requires the return/disposal route, not attempted salvage by extra heating.

## Cook using a defined instruction

<a id="boil"></a>
FSANZ recommends boiling fresh enoki for at least two minutes and cooking until steaming hot.[^fsanz-enoki-consumer]

For this boiling route, use a pan that allows the batch to boil and a timer to track the boiling period. Editorial implementation: count the stated period while the mushrooms are boiling, not during initial warming or merely after dropping them into hot liquid. The source does not specify a water-to-mushroom ratio, batch size or high-altitude adjustment; obtain an applicable method if the equipment or conditions prevent carrying out the stated instruction. Do not replace it with an unmeasured dip or raw garnish.

<a id="canada-heat"></a>
Canada advises thorough cooking at 70°C for at least two minutes to reduce enoki food-safety risk.[^canada-enoki-2024]

That is a separate temperature-and-time instruction. It is not a claim that any two-minute fry, microwave cycle or 70°C pan setting heats the food accordingly. If choosing that route, use a suitable food-temperature measurement and matched cooking method; the advisory does not give a home probe-placement protocol for every dish. Neither instruction establishes shelf stability or proves that a previously recalled batch can be salvaged.

## Cold storage and follow-up

<a id="canada-cold"></a>
Canada advises refrigerating raw enoki at 4°C (40°F) or below promptly after bringing it home.[^canada-enoki-2024]

FSANZ separately specifies 5°C or colder for fresh enoki.[^fsanz-enoki-consumer] Keep the source-specific limits visible; a refrigerator setting is not a measurement of the food's actual holding history. The Canadian limit is the colder option if choosing between these instructions. No finished-dish shelf life is supplied by either cooking statement.

If refrigeration or cooking conditions were not met, retain the time/temperature history and seek applicable food-safety advice before serving. Do not use appearance as clearance. Serve cooked food with clean tools and maintain separation from raw mushrooms. For storage beyond immediate use, obtain instructions for the actual finished dish; this page does not provide a preserving, canning or freezing process. Record actual preparation separately from any observed outcome.

[Sources and unresolved evidence](../sources/enoki-food-research.md). The existing [Mori kit harvest task](grow-mori-enoki-kit.md) remains the owner of its harvest technique.

[^fsanz-enoki-consumer]: [FSANZ — Listeria monocytogenes and imported fresh enoki mushrooms; updated 2025-10-02](https://www.foodstandards.gov.au/consumer/prevention-of-foodborne-illness/listeria-monocytogenes-and-imported-fresh-enoki-mushrooms).
[^canada-enoki-2024]: [Health Canada/CFIA — Imported raw Enoki mushrooms: safe food practices; 2024-09-10, RA-76024](https://recalls-rappels.canada.ca/en/alert-recall/imported-raw-enoki-mushrooms-what-you-need-know-safe-food-practices).
[^zennoh-nagano-enoki]: [JA Zennoh Nagano — えのきたけ; undated](https://www.nn.zennoh.or.jp/products/mushrooms/enoki).
