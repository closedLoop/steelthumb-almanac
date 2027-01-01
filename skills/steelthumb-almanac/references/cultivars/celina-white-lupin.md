---
type: Cultivar
title: Celina white lupin
description: Named white-lupin identity with supplier-use distinctions and batch-quality
  limitations.
status: draft
sources:
- id: freudenberger-celina
  title: Feldsaaten Freudenberger — Celina
  resource: https://www.freudenberger.net/landwirtschaft/produkte/sorte/celina
- id: dsv-celina
  title: DSV — Celina white lupin
  resource: https://www.dsv-seeds.com/sorte/2039
- id: lupisweet-2024-report
  title: Arncken et al. — LupiSweet interim report 2024, dated 10 February 2025
  resource: https://www.bioaktuell.ch/fileadmin/documents/ba/Pflanzenbau/Ackerbau/Koernerleguminosen/Bericht-LupiSweet_Jahr_1_2024.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Freudenberger identifies Celina as Lupinus albus and markets it for
      feed and human nutrition.
    applicability:
      conditions: Supplier description, not acceptance of any particular grain batch.
    evidence:
    - source_id: freudenberger-celina
      relation: supports
      locator: Species heading and product description
  - id: dsv-scope
    kind: descriptive
    statement: DSV names LLA Triesdorf as Celina breeder, describes low bitter substances
      and emphasizes animal-feed use.
    applicability:
      conditions: DSV product description inspected 2026-12-31; low bitterness is
        not a measured harvest result.
    evidence:
    - source_id: dsv-celina
      relation: supports
      locator: Profile and Usage
  - id: batch-caution
    kind: descriptive
    statement: The LupiSweet report gives only a conditional recommendation for Celina
      and Frieda because of elevated alkaloids in certified seed.
    applicability:
      conditions: Swiss project report dated 10 February 2025; not a finding about
        every lot or a household sorting protocol.
    evidence:
    - source_id: lupisweet-2024-report
      relation: supports
      locator: Printed page 18, Sortenversuche
  relations:
  - predicate: cultivar_of
    target: /crops/lupin-edible-cultivars.md
---

# Celina white lupin

This is a named selection in the [food-lupin research collection](../crops/lupin-edible-cultivars.md), not an approved ready-to-eat ingredient or a completed household food route.

<a id="identity"></a>
Freudenberger identifies Celina as *Lupinus albus* and promotes feed and human-nutrition uses.[^freudenberger-celina]

<a id="dsv-scope"></a>
DSV names **LLA Triesdorf** as breeder, describes low bitter substances and emphasizes feed use.[^dsv-celina] These descriptions concern a cultivar and intended markets, not the analytical condition of your seed lot or future harvest.

<a id="batch-caution"></a>
The LupiSweet report qualifies recommendations for Celina and Frieda because of elevated alkaloids in certified seed.[^lupisweet-2024-report] Its discussion of commercial sorting is not a home remedy. Do not infer food acceptance from cultivar name, seed certification, appearance or disease tolerance.

## Before selecting stock

| Decision | Required next step |
| --- | --- |
| Identify material | Retain species, cultivar, supplier and lot documentation; this page has not authenticated a purchased packet. |
| Intended use | Ask whether the actual lot is supplied for the planned food chain and what assessment/processing is available at household scale. |
| Seed and harvest assessment | Arrange the [batch-assessment route](../guides/lupin-food-assessment.md); distinguish starting-seed results from the new harvest. |
| Regional establishment | [White-lupin field guidance](../procedures/plant-white-lupin.md) is a starting reference, not a Celina trial at your site. Obtain local calendar and layout. |
| Care and failure | Use the [anthracnose investigation](../procedures/care-for-white-lupin.md) with qualified diagnosis; seed quality and food quality are separate checks. |
| Collection | [White-lupin harvest handling](../procedures/harvest-white-lupin.md) does not release grain for consumption. |
| Food preparation | No complete household process established; resolve this before planning an edible harvest. |
| Containers and controlled systems | Celina performance, root volume and operating settings unassessed. |

If supplier information and analytical results disagree, keep the lot identifiable and refer it to the supplier and intended laboratory/processor. Obtain an interpretation for the intended use before proceeding; a marketing label cannot resolve the discrepancy. Record the disposition rather than treating an unresolved result as a successful food outcome.

[Source inspection and limitations](../sources/lupin-food-research.md#celina-evidence). Regional food traditions, other lupin species and other cultivars retain their own evidence requirements.

[^freudenberger-celina]: [Feldsaaten Freudenberger — Celina](https://www.freudenberger.net/landwirtschaft/produkte/sorte/celina).
[^dsv-celina]: [DSV — Celina white lupin](https://www.dsv-seeds.com/sorte/2039).
[^lupisweet-2024-report]: [Arncken et al. — LupiSweet interim report 2024, dated 10 February 2025](https://www.bioaktuell.ch/fileadmin/documents/ba/Pflanzenbau/Ackerbau/Koernerleguminosen/Bericht-LupiSweet_Jahr_1_2024.pdf).
