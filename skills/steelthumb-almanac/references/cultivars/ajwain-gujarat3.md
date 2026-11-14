---
type: Cultivar
title: Ajwain Gujarat 3
description: Named field selection with separately scoped sowing and flowering evidence.
status: draft
sources:
- id: chauhan-ajwain2024
  title: 'Surabhi S. Chauhan, P. J. Patel, S. M. Patel and N. R. Patel (2024) — Gujarat Ajwain 3: High
    yielding and bold seeded cultivar, International Journal of Seed Spices 14(1):73–80'
  resource: https://epubs.icar.org.in/index.php/IJSS/article/download/156101/59562
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Gujarat Ajwain 3 is a mass-selected ajwain cultivar tested as JA 2017-06 in station trials
      and AJN 2 in coordinated trials.
    applicability:
      conditions: Gujarat Ajwain 3 in the Indian field cultivar paper; not a universal ajwain or protected-system
        setting.
    evidence:
    - source_id: chauhan-ajwain2024
      relation: supports
      locator: Page 74, Evaluation and testing of variety
  - id: sowing-package
    kind: recommendation
    statement: The cultivar paper specifies rabi sowing in the first week of November, 2.5 kg seed/ha
      and drilling in rows 45 cm apart.
    applicability:
      conditions: Gujarat Ajwain 3 in the Indian field cultivar paper; not a universal ajwain or protected-system
        setting.
    evidence:
    - source_id: chauhan-ajwain2024
      relation: supports
      locator: Page 80, Table 9, Sowing time and Seed rate
    quantity:
      property: field_seed_rate
      unit: kg/ha
      value: 2.5
      basis: Reported cultivar package; not a guaranteed plant population.
  - id: flowering
    kind: descriptive
    statement: Table 6 reports a three-year mean of 103 days to 50% flowering for Gujarat Ajwain 3.
    applicability:
      conditions: Gujarat Ajwain 3 in the Indian field cultivar paper; not a universal ajwain or protected-system
        setting.
    evidence:
    - source_id: chauhan-ajwain2024
      relation: supports
      locator: Page 79, Table 6, 2020–2022 Days to 50% Flowering, proposed entry mean
    quantity:
      property: time_to_half_flowering
      unit: days
      value: 103
      basis: Reported trial mean; table does not specify the time origin; not days to harvest.
  relations:
  - predicate: cultivar_of
    target: /crops/ajwain.md
---

# Ajwain Gujarat 3

<a id="identity"></a>
Gujarat Ajwain 3 is a mass-selected ajwain cultivar tested as JA 2017-06 in station trials and AJN 2 in coordinated trials.[^chauhan-ajwain2024]

<a id="sowing-package"></a>
The cultivar paper specifies rabi sowing in the first week of November, 2.5 kg seed/ha and drilling in rows 45 cm apart.[^chauhan-ajwain2024]

<a id="flowering"></a>
Table 6 reports a three-year mean of 103 days to 50% flowering for Gujarat Ajwain 3.[^chauhan-ajwain2024]

Belongs to [ajwain](../crops/ajwain.md). Retain the supplier's cultivar and lot identification. The reported sowing package is a regional evidence option: confirm local suitability and seed quality before selecting it. Do not silently combine its sowing month with the northern-plains schedule in the [general sowing route](../procedures/sow-ajwain-india.md). That route provides separately attributed depth and thinning guidance; using them for this cultivar is an untested combination.

Flowering is an intermediate observation. Use the separately sourced [harvest readiness and handling guidance](../procedures/harvest-ajwain.md), not the flowering value, to investigate readiness. Record the actual sowing, emergence, flowering and harvest dates to preserve the time origins.

The paper describes medium maturity without a numeric harvest interval. Table 9 uses tillering/panicle terminology and mentions transplanting despite drilled sowing; its fertilizer/weed programme is withheld pending clarification. The oil-superiority narrative conflicts with Table 7's means. No superiority or essential-oil use is recommended.

This is not a complete cultivar production recipe. Irrigation volume, validated drying endpoint, supplier availability and matched local trials remain inputs. Pot/bag geometry and controlled-system methods are unresolved. [Source review](../sources/ajwain-research.md).


[^chauhan-ajwain2024]: [Surabhi S. Chauhan, P. J. Patel, S. M. Patel and N. R. Patel (2024) — Gujarat Ajwain 3: High yielding and bold seeded cultivar, International Journal of Seed Spices 14(1):73–80](https://epubs.icar.org.in/index.php/IJSS/article/download/156101/59562).
