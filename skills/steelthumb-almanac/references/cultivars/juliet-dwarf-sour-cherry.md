---
type: Cultivar
title: Juliet dwarf sour cherry
description: Named USask hybrid with a directly inspected ripeness card.
status: draft
sources:
- id: usask-varieties
  title: USask Fruit Program — Sour Cherry Varieties
  resource: https://research-groups.usask.ca/fruit/our-varieties/sour-cherry-varieties.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Juliet belongs to USask’s Romance series and was initially released as selection 21-32-0.
    applicability:
      conditions: Named cultivar; nursery identity must be retained.
    evidence:
    - source_id: usask-varieties
      relation: supports
      locator: Romance Series — Juliet
  - id: fruit
    kind: descriptive
    statement: USask describes Juliet fruit as deep burgundy and favoured for fresh eating.
    applicability:
      conditions: Breeder description, not an independently measured preference ranking.
    evidence:
    - source_id: usask-varieties
      relation: supports
      locator: Romance Series — Juliet
  relations:
  - predicate: cultivar_of
    target: /crops/dwarf-hybrid-sour-cherry.md
---

# Juliet dwarf sour cherry

<a id="identity"></a>
Juliet belongs to USask’s Romance series and was initially released as selection 21-32-0.[^usask-varieties]

<a id="fruit"></a>
USask describes Juliet fruit as deep burgundy and favoured for fresh eating.[^usask-varieties]

Use the [hybrid crop hub](../crops/dwarf-hybrid-sour-cherry.md) for identity and unresolved establishment decisions. The [harvest procedure](../procedures/harvest-usask-dwarf-sour-cherries.md) links the cultivar-specific colour card and retains its seasonal limits. No fixed Brix, harvest date, fruit mass or yield is prescribed.

Confirm nursery stock, local suitability, mature layout and training instructions before planting. Self-compatible stock still requires successful flowering and pollen transfer. Do not substitute a red-fruited cultivar's appearance for Juliet's maturity assessment. Full care, storage life and container performance remain unestablished. [Sources](../sources/usask-dwarf-sour-cherry-research.md).


[^usask-varieties]: [USask Fruit Program — Sour Cherry Varieties](https://research-groups.usask.ca/fruit/our-varieties/sour-cherry-varieties.php).
