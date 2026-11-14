---
type: Crop
title: Cassava
description: Shared root and leaf crop hub with a Nigerian planting branch and explicit processing gaps.
status: draft
sources:
- id: iita-cassava-overview
  title: IITA — Cassava, crop overview
  resource: https://iita.org/cassava/
- id: fao-cassava2013
  title: 'Howeler, Lutaladio and Thomas — Save and Grow: Cassava, FAO, 2013'
  resource: https://www.fao.org/4/i3278e/i3278e.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Cassava, Manihot esculenta, is a perennial woody shrub grown in tropical and subtropical
      regions for its storage roots.
    applicability:
      conditions: Cultivated cassava, not other Manihot species.
    evidence:
    - source_id: iita-cassava-overview
      relation: supports
      locator: Cassava overview introduction
  - id: leaf-purpose
    kind: descriptive
    statement: FAO describes cooked young cassava leaves as food in Cameroon, the Democratic Republic
      of the Congo, Liberia and Tanzania.
    applicability:
      conditions: Regional food-use overview, not a complete local recipe or all-cultural coverage.
    evidence:
    - source_id: fao-cassava2013
      relation: supports
      locator: Printed page 91 — Food for direct consumption
---

# Cassava

<a id="identity"></a>
Cassava, Manihot esculenta, is a perennial woody shrub grown in tropical and subtropical regions for its storage roots.[^iita-cassava-overview]

<a id="leaf-purpose"></a>
FAO describes cooked young cassava leaves as food in Cameroon, the Democratic Republic of the Congo, Liberia and Tanzania.[^fao-cassava2013]

Use identified culinary planting stock with a retained cultivar and supplier label. The root and leaf research targets share this species hub, but their growing purposes and processing requirements remain separate. This is not a wild-plant identification key.

## Quick reference

| Decision | Supported branch or remaining input |
| --- | --- |
| Start | [Mature stems and prepared stakes](../procedures/plant-cassava-stakes-nigeria.md#prepare) |
| Site / season | [Nigerian field branch](../procedures/plant-cassava-stakes-nigeria.md#site), planting with established rains |
| Plant | [Horizontal placement in draining loam](../procedures/plant-cassava-stakes-nigeria.md#plant); other soil/orientation branches need separate instructions |
| Layout | Root-oriented Nigerian spacing is retained in the planting task; not a leaf-density optimum |
| Care | Soil-test-based nutrition; complete irrigation, weed and local disease management still need research |
| Leaves | [Young-leaf selection and processing boundary](../guides/cassava-leaf-use.md) |
| Roots | Full harvest, processing and storage tasks remain unresearched here |
| Pots / protected / soilless | Complete container, greenhouse, hydroponic, aquaponic and aeroponic routes remain open |

Do not eat raw cassava foliage or treat a root-preparation method as leaf-processing guidance. The [leaf guide](../guides/cassava-leaf-use.md) explains what the inspected food-processing source does and does not establish. Named leaf cultivars, planting-stock health assurance and local handling instructions are priorities before a complete grow-to-meal route can be claimed. [Source scope](../sources/cassava-research.md).


[^iita-cassava-overview]: [IITA — Cassava, crop overview](https://iita.org/cassava/).
[^fao-cassava2013]: [Howeler, Lutaladio and Thomas — Save and Grow: Cassava, FAO, 2013](https://www.fao.org/4/i3278e/i3278e.pdf).
