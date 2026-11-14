---
type: Cultivar
title: Bonarda sprouting broccoli
description: Named late-sprouting selection with a quantified supplier cold requirement.
status: draft
sources:
- id: johnnys-late-sprouting-2025
  title: Johnny’s Selected Seeds — Late-Sprouting Broccoli Production, sheet 8299 (2025)
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwef953ff6/assets/information/8299-broccoli-late-sprouting-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cold
    kind: descriptive
    statement: Johnny’s describes Bonarda as biennial, requiring cumulatively 6–8 weeks at or below 50°F
      (10°C) for full vernalization.
    applicability:
      conditions: Supplier guidance for named sprouting broccoli; cold exposure is distinct from survival
        and does not set a universal local planting date.
    evidence:
    - source_id: johnnys-late-sprouting-2025
      relation: supports
      locator: PDF page 1, Timing and Vernalization
    quantity:
      property: vernalization_duration
      unit: week
      min: 6
      max: 8
      basis: Cumulative exposure at or below 50°F (10°C); not necessarily consecutive calendar weeks.
  relations:
  - predicate: cultivar_of
    target: /crops/sprouting-broccoli.md
---

# Bonarda sprouting broccoli

<a id="cold"></a>
Johnny’s describes Bonarda as biennial, requiring cumulatively 6–8 weeks at or below 50°F (10°C) for full vernalization.[^johnnys-late-sprouting-2025]

A cultivar of [sprouting broccoli](../crops/sprouting-broccoli.md). Compare [Burgundy](broccoli-burgundy.md#cold) before selecting seasonal stock.

## Use and remaining inputs

Editorial planning: compare expected local temperatures with the cited cold requirement, then separately resolve winter survival, sowing date and protection. Recording calendar time outdoors alone does not document temperature exposure. No survival guarantee or daily cold-accounting method is established here.

The [existing establishment route](../procedures/plant-sprouting-broccoli.md) is general UK guidance; its depth and layout have not been reconciled with a Bonarda packet. The [harvest procedure](../procedures/harvest-sprouting-broccoli.md) describes general shoot cutting, not a verified Bonarda harvest schedule. Nursery climate, local nutrients, containers and controlled systems remain open. [Source scope](../sources/sprouting-broccoli-research.md#named-cold).


[^johnnys-late-sprouting-2025]: [Johnny’s Selected Seeds — Late-Sprouting Broccoli Production, sheet 8299 (2025)](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwef953ff6/assets/information/8299-broccoli-late-sprouting-production.pdf).
