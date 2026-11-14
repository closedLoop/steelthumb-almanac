---
type: Procedure
title: Plant sea kale root cuttings
description: Vermont direct-bed root-cutting establishment, retaining its distinct planting depth.
status: draft
sources:
- id: uvm-seakale-guide
  title: 'Sea Kale: Commercial Crop Growers Guide — Vermont perennial vegetable research, hosted by UVM'
  resource: https://www.uvm.edu/sites/default/files/The-Center-for-Sustainable-Agriculture/resources/seakale_grow_guide.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use well-drained ground; drainage matters especially for overwintering.
    applicability:
      conditions: Vermont project grower guide, spring direct planting of root cuttings; northeastern
        US field beds.
    evidence:
    - source_id: uvm-seakale-guide
      relation: supports
      locator: Page 1 — Soil, Climate, and Site Selection
  - id: material
    kind: recommendation
    statement: Use root pieces roughly 2–4 inches long and one-quarter inch wide.
    applicability:
      conditions: Vermont project grower guide, spring direct planting of root cuttings; northeastern
        US field beds.
    evidence:
    - source_id: uvm-seakale-guide
      relation: supports
      locator: Page 1 — Propagation
    quantity:
      property: root_cutting_length
      unit: in
      min: 2
      max: 4
      basis: Root cutting, approximately one-quarter inch wide.
  - id: plant
    kind: recommendation
    statement: In spring, plant vertically with one-quarter inch above the soil, mulch and water in.
    applicability:
      conditions: Vermont project grower guide, spring direct planting of root cuttings; northeastern
        US field beds.
    evidence:
    - source_id: uvm-seakale-guide
      relation: supports
      locator: Page 1 — Propagation
    quantity:
      property: exposed_cutting_length
      unit: in
      value: 0.25
      basis: Above the soil surface in this guide; not burial depth.
  - id: spacing
    kind: recommendation
    statement: Space permanent plants 2–3 feet apart.
    applicability:
      conditions: Vermont project grower guide, spring direct planting of root cuttings; northeastern
        US field beds.
    evidence:
    - source_id: uvm-seakale-guide
      relation: supports
      locator: Page 1 — Propagation
    quantity:
      property: permanent_plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Permanent plants; nursery spacing is a different branch.
  - id: care
    kind: recommendation
    statement: Manage weeds and water through establishment as weather requires; avoid excessive moisture
      and rot.
    applicability:
      conditions: Vermont project grower guide, spring direct planting of root cuttings; northeastern
        US field beds.
    evidence:
    - source_id: uvm-seakale-guide
      relation: supports
      locator: Page 1 — Cultural Methods; Propagation
  relations:
  - predicate: applies_to
    target: /crops/sea-kale.md
---

# Plant sea kale root cuttings

## Prerequisites

Use identified [sea kale](../crops/sea-kale.md) root cuttings and a prepared permanent bed. Confirm the stock is an unrooted cutting rather than a leafy potted plant. Retain supplier instructions if they prescribe a different method; do not average them with this task. Have water, mulch, a planting tool and labels.

<a id="site"></a>
Use well-drained ground; drainage matters especially for overwintering.[^uvm-seakale-guide]

<a id="material"></a>
Use root pieces roughly 2–4 inches long and one-quarter inch wide.[^uvm-seakale-guide]

<a id="plant"></a>
In spring, plant vertically with one-quarter inch above the soil, mulch and water in.[^uvm-seakale-guide]

<a id="spacing"></a>
Space permanent plants 2–3 feet apart.[^uvm-seakale-guide]

<a id="care"></a>
Manage weeds and water through establishment as weather requires; avoid excessive moisture and rot.[^uvm-seakale-guide]

Choose the crown-facing end as the top when known; this is the guide's reported grower convention, not a claim that reversed pieces cannot grow. Keep records of stock and orientation. The spacing is between plants, not a demonstrated optimum row width. Allow access for weeding and picking as an editorial layout decision.

Check emergence and the surrounding soil regularly. Editorial triage: dry shriveled material calls for reviewing moisture loss; soft decaying material calls for reviewing saturation and drainage. Do not repeatedly irrigate an already wet bed to address missing emergence. Inspect competition before assuming weak growth is a nutrient deficiency; obtain local diagnosis for persistent unexplained losses.

Do not apply the project's site-specific lime or mineral rates without soil assessment. Exact fertilizer requirements remain unresolved. After establishment, let the crown develop before considering the [flower-shoot task](harvest-sea-kale-flower-shoots.md). Root-cutting success alone does not establish readiness for harvest. [Source comparison](../sources/sea-kale-research.md) retains a substantially different supplier burial method.


[^uvm-seakale-guide]: [Sea Kale: Commercial Crop Growers Guide — Vermont perennial vegetable research, hosted by UVM](https://www.uvm.edu/sites/default/files/The-Center-for-Sustainable-Agriculture/resources/seakale_grow_guide.pdf).
