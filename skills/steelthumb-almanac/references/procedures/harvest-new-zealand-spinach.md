---
type: Procedure
title: Harvest and prepare New Zealand spinach leaves
description: Repeated cutting and a sourced blanching direction with explicit evidence limits.
status: draft
sources:
- id: seedcollection-nz
  title: The Seed Collection — How to Grow Warrigal Greens, Guide 2343
  resource: https://www.theseedcollection.com.au/growguide/warrigal-greens
- id: anpsa-nz
  title: Australian Native Plants Society (Australia) — Tetragonia tetragonioides
  resource: https://anpsa.org.au/plant_profiles/tetragonia-tetragonioides/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Use snips to harvest leaves and stems once leaves reach a useful size, retaining some growth
      on the plant.
    applicability:
      conditions: Supplier repeated leaf harvest; no numeric cut height or recovery interval.
    evidence:
    - source_id: seedcollection-nz
      relation: supports
      locator: How to Harvest
  - id: blanch
    kind: recommendation
    statement: ANPSA advises placing leaves in boiling water for 3–4 minutes, then draining and discarding
      that water before eating.
    applicability:
      conditions: Published leaf-preparation direction; no measured residual oxalate or individual dietary
        guarantee.
    evidence:
    - source_id: anpsa-nz
      relation: supports
      locator: General Description — edible-leaf preparation paragraph
    quantity:
      property: blanching_duration
      unit: min
      min: 3
      max: 4
      basis: Leaves immersed in boiling water, followed by draining and discarding water.
  relations:
  - predicate: applies_to
    target: /crops/new-zealand-spinach.md
---

# Harvest and prepare New Zealand spinach leaves

## Pick and prepare

Use identified cultivated plants, clean snips and a collection container. For the leaf-preparation branch have a pan, water, a heat source and a strainer.

<a id="cut"></a>
Use snips to harvest leaves and stems once leaves reach a useful size, retaining some growth on the plant.[^seedcollection-nz]

<a id="blanch"></a>
ANPSA advises placing leaves in boiling water for 3–4 minutes, then draining and discarding that water before eating.[^anpsa-nz]

## Follow up and evidence boundary

Watch subsequent leaf growth before another cut; record dates and harvested portions. No fixed cutting interval, yield or storage life is promised. Exact removal height remains unspecified; USU’s phrasing about a four-inch tip cut is ambiguous and is not converted to a retained-stem height here.

Some opened growing sources describe raw use, whereas ANPSA specifies blanching; this procedure follows the latter direction. It does not assert complete oxalate removal or equivalence to a cold soak. The [source catalog](../sources/new-zealand-spinach-research.md) preserves the disagreement. A [primary boiling study](../guides/new-zealand-spinach-preparation-evidence.md) now supplies method-specific concentration evidence, but does not validate equivalence among these household methods. This is neither a preservation process nor individual medical nutrition advice. [Care](care-for-new-zealand-spinach.md) · [Crop card](../crops/new-zealand-spinach.md).


[^seedcollection-nz]: [The Seed Collection — How to Grow Warrigal Greens, Guide 2343](https://www.theseedcollection.com.au/growguide/warrigal-greens).
[^anpsa-nz]: [Australian Native Plants Society (Australia) — Tetragonia tetragonioides](https://anpsa.org.au/plant_profiles/tetragonia-tetragonioides/).
