---
type: Procedure
title: Harvest pearl millet and plan grain drying
description: Cut mature heads and separate grain while retaining processing and storage limits.
status: draft
sources:
- id: icrisat-pearl
  title: Khairwal et al. 2007 — Pearl millet crop management and seed production manual
  resource: https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf
- id: uga-pearl
  title: UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024
  resource: https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: descriptive
    statement: ICRISAT uses hard grain and a dark hilar mark as maturity cues.
    applicability:
      conditions: Indian-context grain harvest; inspect grain, not leaf color alone.
    evidence:
    - source_id: icrisat-pearl
      relation: supports
      locator: Module 11, printed page 72 (PDF page 82)
  - id: cut-thresh
    kind: recommendation
    statement: Cut heads, dry them, mechanically thresh, then winnow and dry the separated grain.
    applicability:
      conditions: Selected mechanical-threshing branch; not cattle threshing.
    evidence:
    - source_id: icrisat-pearl
      relation: supports
      locator: Module 11, printed pages 72–73 (PDF pages 82–83)
  - id: long-storage
    kind: recommendation
    statement: ICRISAT requires grain moisture below 12% for storage longer than six months.
    applicability:
      conditions: Long-storage guidance; measurement basis/protocol not specified in the passage.
    evidence:
    - source_id: icrisat-pearl
      relation: supports
      locator: Module 11, printed page 73 (PDF page 83)
    quantity:
      property: long_storage_moisture_upper_boundary
      unit: '%'
      value: 12
      basis: Strictly below; grain moisture, not ambient relative humidity; source does not state wet/dry
        mass basis.
  - id: georgia-storage
    kind: recommendation
    statement: UGA specifies drying harvested grain to 10–12% moisture.
    applicability:
      conditions: Georgia grain handling; source production emphasis includes animal-feed grain.
    evidence:
    - source_id: uga-pearl
      relation: supports
      locator: Harvesting and Handling
    quantity:
      property: storage_grain_moisture
      unit: '%'
      min: 10
      max: 12
      basis: Grain moisture; not a home drying time or guaranteed shelf life.
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Harvest pearl millet and plan grain drying

Before cutting, arrange a clean collection area, head-drying space, access to a suitable grain thresher and its operating instructions, and a grain-handling adviser or service able to measure pearl millet moisture. This route requires threshing equipment; a complete equipment-free household threshing method is not established here.

<a id="maturity"></a>
ICRISAT uses hard grain and a dark hilar mark as maturity cues.[^icrisat-pearl]

<a id="cut-thresh"></a>
Cut heads, dry them, mechanically thresh, then winnow and dry the separated grain.[^icrisat-pearl]

<a id="long-storage"></a>
ICRISAT requires grain moisture below 12% for storage longer than six months.[^icrisat-pearl]

<a id="georgia-storage"></a>
UGA specifies drying harvested grain to 10–12% moisture.[^uga-pearl]

Editorial work sequence: inspect multiple heads for maturity, including later tillers. Hold abnormal heads apart using the [care procedure](care-for-pearl-millet.md). Cut selected mature heads, label the lot and follow the supported handling sequence. Set and operate the actual thresher according to its manufacturer and inspect the output for unthreshed heads and broken grain before continuing. Record losses, separated grain mass and retained debris independently.

<a id="storage-boundary"></a>
## Storage remains conditional

The two endpoints above are source-specific: the Georgia range includes a boundary excluded by ICRISAT's stricter long-storage condition. Do not average them or treat their durations as identical. The sources do not establish a calibrated household moisture-measurement method, sample protocol, drying layer thickness or a universal sealed-bin design. Arrange those decisions with a grain service before storing a food lot; apparent hardness does not substitute for the missing measurement.

This procedure reaches threshed grain. It does not validate long-term home storage, cleaning of contaminated food, milling, malting, dehulling or a kitchen preparation method. Obtain a food-purpose processor's acceptance criteria; a feed-grain guide alone does not establish food-grade suitability. Record measured moisture, method and intended duration when a supported storage route becomes available. [Crop](../crops/pearl-millet.md) · [Source limits](../sources/pearl-millet-research.md).


[^icrisat-pearl]: [Khairwal et al. 2007 — Pearl millet crop management and seed production manual](https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf).
[^uga-pearl]: [UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024](https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/).
