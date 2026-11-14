---
type: Cultivar
title: Veronica F1 Romanesco
description: Named cauliflower selection with supplier season preference and head-readiness cue.
status: draft
sources:
- id: johnnys-veronica
  title: Johnny’s Selected Seeds — Veronica Organic F1, product 2956G
  resource: https://www.johnnyseeds.com/vegetables/cauliflower/romanesco-cauliflower/veronica-organic-f1-cauliflower-seed-2956G.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Veronica is an F1 Romanesco cauliflower with pointed, spiraled lime-green heads.
    applicability:
      conditions: Johnny’s Veronica F1 product 2956G, field cauliflower directions; regional sowing season
        must be selected locally.
    evidence:
    - source_id: johnnys-veronica
      relation: supports
      locator: Title, Quick Facts and description
  - id: season
    kind: recommendation
    statement: The supplier favors summer planting for autumn harvest, or midwinter harvest in mild climates.
    applicability:
      conditions: Johnny’s Veronica F1 product 2956G, field cauliflower directions; regional sowing season
        must be selected locally.
    evidence:
    - source_id: johnnys-veronica
      relation: supports
      locator: Product description
  - id: harvest
    kind: recommendation
    statement: Cut heads at the desired size before the curd loosens or becomes ricey.
    applicability:
      conditions: Johnny’s Veronica F1 product 2956G, field cauliflower directions; regional sowing season
        must be selected locally.
    evidence:
    - source_id: johnnys-veronica
      relation: supports
      locator: Growing Information — Harvest
  relations:
  - predicate: cultivar_of
    target: /crops/romanesco.md
---

# Veronica F1 Romanesco

<a id="identity"></a>
Veronica is an F1 Romanesco cauliflower with pointed, spiraled lime-green heads.[^johnnys-veronica]

<a id="season"></a>
The supplier favors summer planting for autumn harvest, or midwinter harvest in mild climates.[^johnnys-veronica]

<a id="harvest"></a>
Cut heads at the desired size before the curd loosens or becomes ricey.[^johnnys-veronica]

A cultivar of [Romanesco](../crops/romanesco.md). Use its [direct-sowing route](../procedures/sow-veronica-romanesco.md); for the physical cutting action see [cauliflower harvest](../procedures/harvest-cauliflower.md). That task transfer is editorial; no repeated side-head yield is promised.

The generic supplier nursery text gives differing transplant-age intervals. No single nursery age has been selected here. A calendar interval is not a substitute for the head-readiness cue. Local frost risk, sowing date and nutrient plan remain inputs. Resistance, comparative flavor, yield and storage claims are not adopted. [Inspected source scope](../sources/romanesco-research.md).


[^johnnys-veronica]: [Johnny’s Selected Seeds — Veronica Organic F1, product 2956G](https://www.johnnyseeds.com/vegetables/cauliflower/romanesco-cauliflower/veronica-organic-f1-cauliflower-seed-2956G.html).
