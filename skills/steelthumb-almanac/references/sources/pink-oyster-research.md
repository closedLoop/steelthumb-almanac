---
type: Source
title: Pink oyster mushroom (Pleurotus djamor) research sources and evidence notes
description: Inspected supplier routes, storage distinctions and limits on incubation,
  yield and occupational-safety interpretation.
status: draft
sources:
- id: ff-oyster-rtf
  title: How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products
  resource: https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/
- id: ff-pink-spawn
  title: Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products
  resource: https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/
- id: mycelia-djamor
  title: M2708 Pleurotus djamor — Mycelia
  resource: https://mycelia.be/m2708-pleurotus-djamor/
- id: cornell-indoor
  title: Indoor Mushroom Production — Cornell Small Farms
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: ccohs-hp-html
  title: CCOHS — Hypersensitivity Pneumonitis; fact sheet revised 2023-09-14, HTML
    inspected 2026-12-31
  resource: https://www.ccohs.ca/oshanswers/diseases/alveolitis.html
- id: freshpoint-pink
  title: Pink Oyster Mushroom Produce Sheet — FreshPoint
  resource: https://www.freshpoint.com/archive/product-379/
- id: unh-specialty-mushroom-quality
  title: Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty
    Mushrooms; undated HTML, inspected 2026-12-31
  resource: https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet
- id: icar-djamor-2022
  title: Nayak et al., Economically viable Mushroom (Pleurotus djamor) farming in
    Uttarakhand — Indian Journal of Agricultural Sciences (ICAR), 2022
  resource: https://epubs.icar.org.in/index.php/IJAgS/article/view/124628
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: m2708-incubation-air
    kind: descriptive
    statement: Mycelia M2708 lists incubation room temperature as 20–22°C.
    applicability:
      conditions: Supplier M2708 commercial strain sheet; documentary comparison,
        not a complete home cultivation recipe.
    quantity:
      property: incubation_air_temperature
      unit: degC
      min: 20
      max: 22
      basis: Supplier strain M2708 table; not the substrate temperature.
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: Cultivation table, Incubation / room temperature
  - id: m2708-incubation-substrate
    kind: descriptive
    statement: Mycelia M2708 lists incubation substrate temperature as 25–30°C.
    applicability:
      conditions: Supplier M2708 commercial strain sheet; documentary comparison,
        not a complete home cultivation recipe.
    quantity:
      property: incubation_substrate_temperature
      unit: degC
      min: 25
      max: 30
      basis: Supplier strain M2708 table; not a room thermostat target.
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: Cultivation table, Incubation / substrate temperature
  - id: m2708-yield-basis
    kind: descriptive
    statement: Mycelia M2708 lists 150–200 g saleable mushrooms per kg fresh substrate;
      the row does not explicitly assign this yield to each flush.
    applicability:
      conditions: Supplier M2708 commercial strain sheet; documentary comparison,
        not a complete home cultivation recipe.
    quantity:
      property: supplier_saleable_yield
      unit: g/kg
      min: 150
      max: 200
      basis: Fresh substrate denominator; per-flush versus whole-cycle aggregation
        not explicitly stated.
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: Cultivation table, Average yield, read with Flushes and Total production
        cycle
---

# Pink oyster evidence and route boundaries

Supports [crop navigation](../crops/pink-oyster.md), [RTF setup](../procedures/establish-pink-oyster.md), [harvest](../procedures/harvest-pink-oyster.md) and [food storage](../procedures/store-pink-oyster.md). Original HTML inspected 2026-12-31. These are documentary instructions, not supplied grower outcomes. Supplier directions support their products; they do not prove comparative performance across strains or climates.

<a id="cultivation-scope"></a>
## Select the material and source branch

**Cornell Indoor Production:** “Choosing Ready to Fruit vs Making Your Own Blocks” distinguishes spawn production, block production and fruiting. Its general cultivation ranges are not adopted as pink-oyster-specific settings.[^cornell-indoor]

**Field & Forest RTF instructions:** inspected At a glance, steps 1–5 and Figure 1 (original image viewed). The authored route uses this supplier’s pink-block temperature and X-cut branch. The summary’s 90% humidity differs from the detailed above-90% instruction; retain the discrepancy and request an upper limit. No CO2 concentration or airflow rate is supplied. Timings refer to pins after opening and rest between flushes, not spawn incubation.[^ff-oyster-rtf]

**Field & Forest pink grain spawn:** Description reports 11–14 days spawn run and 68–80°F fruiting; it warns against refrigerating spawn and asks that spawn be used within two weeks of receipt. Its delicate mycelial appearance is explicitly not evidence that the shipped product is uncolonized. These are grain-spawn product statements, not settings silently merged with RTF instructions.[^ff-pink-spawn]

**Mycelia M2708:** retrieved original HTML directly after the browsing tool failed. The structured table separates room from substrate conditions:

<a id="m2708-incubation-air"></a>
Mycelia M2708 lists incubation room temperature as 20–22°C.[^mycelia-djamor]

<a id="m2708-incubation-substrate"></a>
Mycelia M2708 lists incubation substrate temperature as 25–30°C.[^mycelia-djamor]

<a id="m2708-yield-basis"></a>
Mycelia M2708 lists 150–200 g saleable mushrooms per kg fresh substrate; the row does not explicitly assign this yield to each flush.[^mycelia-djamor]

Do not multiply the reported yield by flush count or compare it with dry-substrate biological efficiency. The nominal spawn percentage lacks a stated measurement basis, so it is not an adopted inoculation recipe. Row labels include a nomenclature/location mismatch; they are not used as taxonomic evidence.[^mycelia-djamor]

No single 11–16-day incubation recipe, 10–21-day rest range or 68–95°F fruiting range is inferred from these sources. Different materials, strains, stages and measurement locations remain separate.

## Yield and substrate research still needed

ICAR's article page for Nayak et al. (2022) returned scheduled maintenance on inspection. Its original methods and yield denominator were not rechecked. The former 740.6 g/kg comparison is withheld; retrieve the paper and inspect substrate moisture basis, treatments, replication and harvest aggregation before authoring a YieldEstimate.[^icar-djamor-2022]

Self-made straw or supplemented sawdust blocks still need complete preparation, moisture, inoculation-basis and ventilation instructions. Supplier colonization times alone do not establish those inputs. Local strain performance and outdoor climate coverage remain unassessed.

<a id="fresh-storage-scope"></a>
## Living culture versus food storage

Mycelia's Cultivation info cold warning names cultures, spawn and substrate, not a harvested-food chilling experiment.[^mycelia-djamor] Field & Forest's RTF harvest section explicitly refrigerates harvested mushrooms while excluding living pink blocks from pre-opening refrigeration. Its separate grain-spawn page supplies the prompt-use window but no harvested-food temperature.[^ff-oyster-rtf][^ff-pink-spawn]

UNH specialty-mushroom Refrigeration and Market Packaging support monitored cooling and breathable packaging; the food-storage procedure labels the home adaptation. No general mushroom shelf-life duration is assigned to pink oysters.[^unh-specialty-mushroom-quality] FreshPoint supplies color loss on cooking and air-freight shipping, not a cold-chain temperature.[^freshpoint-pink]

Drying-study settings do not establish a household preservation endpoint. Inspect original methods, equipment, material dimensions, endpoint, packaging and food-safety evidence before adding such a process. Fresh species/strain-specific quality trials and microbial safety remain separate questions.

## Respiratory source scope

CCOHS fact sheet revised 2023-09-14, sections “How can we help prevent…” and occupations-at-risk table: general exposure controls and hazard-based respiratory-protection selection. Its mushroom-worker example concerns moldy compost, not a measured pink-oyster spore exposure. It does not support a universal N95/N100 mandate for every bag-opening task or specify tent filter performance. Seek competent assessment for the actual setting.[^ccohs-hp-html]

The former broader source synthesis is superseded by these inspected statements. Remaining literature leads and review history belong in the contributor review, not in asserted cultivation facts.


[^ff-oyster-rtf]: [How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/).

[^ff-pink-spawn]: [Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products](https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/).

[^mycelia-djamor]: [M2708 Pleurotus djamor — Mycelia](https://mycelia.be/m2708-pleurotus-djamor/).

[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).

[^ccohs-hp-html]: [CCOHS — Hypersensitivity Pneumonitis; fact sheet revised 2023-09-14, HTML inspected 2026-12-31](https://www.ccohs.ca/oshanswers/diseases/alveolitis.html).

[^freshpoint-pink]: [Pink Oyster Mushroom Produce Sheet — FreshPoint](https://www.freshpoint.com/archive/product-379/).

[^unh-specialty-mushroom-quality]: [Mary Saucier Choate, UNH Extension — Boosting the Quality and Safety of Specialty Mushrooms; undated HTML, inspected 2026-12-31](https://extension.unh.edu/resource/boosting-quality-safety-specialty-mushrooms-fact-sheet).

[^icar-djamor-2022]: [Nayak et al., Economically viable Mushroom (Pleurotus djamor) farming in Uttarakhand — Indian Journal of Agricultural Sciences (ICAR), 2022](https://epubs.icar.org.in/index.php/IJAgS/article/view/124628).
