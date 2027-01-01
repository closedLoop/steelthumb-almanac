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
- id: lfsp-small-grains
  title: LFSP Zimbabwe — Production Guide for Small Grains; publication date unspecified
  resource: https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf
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
  - id: zimbabwe-maturity
    kind: descriptive
    statement: LFSP combines naturally yellowing/drying leaves with a black mark at the grain base as maturity
      cues.
    applicability:
      conditions: LFSP Zimbabwe small-grain guidance applied to identified cultivated pearl millet grain;
        hand-threshing branch, not moisture verification or contamination remediation.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 23, Harvesting introductory paragraph
  - id: zimbabwe-dry
    kind: recommendation
    statement: Remove mature heads and sun-dry before threshing.
    applicability:
      conditions: LFSP Zimbabwe small-grain guidance applied to identified cultivated pearl millet grain;
        hand-threshing branch, not moisture verification or contamination remediation.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 23, Harvesting table; p. 24, Drying
  - id: zimbabwe-release
    kind: recommendation
    statement: Begin threshing when grain releases with minimal impact.
    applicability:
      conditions: LFSP Zimbabwe small-grain guidance applied to identified cultivated pearl millet grain;
        hand-threshing branch, not moisture verification or contamination remediation.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 24, Threshing
  - id: zimbabwe-hand-thresh
    kind: recommendation
    statement: Beat heads with sticks on a clean hard surface free of soil and stones.
    applicability:
      conditions: LFSP Zimbabwe small-grain guidance applied to identified cultivated pearl millet grain;
        hand-threshing branch, not moisture verification or contamination remediation.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 24, Threshing
  - id: zimbabwe-winnow
    kind: recommendation
    statement: Use natural wind to winnow away debris and glumes.
    applicability:
      conditions: LFSP Zimbabwe small-grain guidance applied to identified cultivated pearl millet grain;
        hand-threshing branch, not moisture verification or contamination remediation.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 24, Winnowing
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Harvest pearl millet and plan grain drying

Before cutting, arrange a clean collection area, head-drying space and a grain-handling adviser or service able to measure pearl millet moisture. For the mechanical branch, obtain a suitable thresher and its operating instructions. The separately attributed Zimbabwe branch below supplies a hand-threshing alternative.

<a id="maturity"></a>
ICRISAT uses hard grain and a dark hilar mark as maturity cues.[^icrisat-pearl]

<a id="cut-thresh"></a>
Cut heads, dry them, mechanically thresh, then winnow and dry the separated grain.[^icrisat-pearl]

<a id="long-storage"></a>
ICRISAT requires grain moisture below 12% for storage longer than six months.[^icrisat-pearl]

<a id="georgia-storage"></a>
UGA specifies drying harvested grain to 10–12% moisture.[^uga-pearl]

Editorial work sequence: inspect multiple heads for maturity, including later tillers. Hold abnormal heads apart using the [care procedure](care-for-pearl-millet.md). Cut selected mature heads, label the lot and follow the supported handling sequence. Set and operate the actual thresher according to its manufacturer and inspect the output for unthreshed heads and broken grain before continuing. Record losses, separated grain mass and retained debris independently.

## Zimbabwe household threshing branch

Have identified grain heads, a cutting tool, a drying area, clean hard threshing surface, sticks, collection containers and a winnowing tray. These are editorial equipment prerequisites; this branch does not prescribe a machine or transfer its settings. Keep suspect heads separate using the linked [crop investigation](care-for-pearl-millet.md).

<a id="zimbabwe-maturity"></a>
LFSP combines naturally yellowing/drying leaves with a black mark at the grain base as maturity cues.[^lfsp-small-grains]

<a id="zimbabwe-dry"></a>
Remove mature heads and sun-dry before threshing.[^lfsp-small-grains]

<a id="zimbabwe-release"></a>
Begin threshing when grain releases with minimal impact.[^lfsp-small-grains]

<a id="zimbabwe-hand-thresh"></a>
Beat heads with sticks on a clean hard surface free of soil and stones.[^lfsp-small-grains]

<a id="zimbabwe-winnow"></a>
Use natural wind to winnow away debris and glumes.[^lfsp-small-grains]

Editorial sequence: inspect several heads, including later tillers, then collect mature heads separately. Test a small sample for release before working the whole lot; if it remains attached, continue drying and recheck instead of escalating force. Inspect threshed material for broken grain, unthreshed heads and debris. Winnow a small trial portion over a collection area, checking that sound grain is retained; adjust the pour to the actual breeze before continuing. Record losses and separated grain mass. These handling checks are editorial implementation, not a measured recovery trial.

Readiness for threshing does not establish storage moisture or food-grade acceptance. This branch supplies no drying duration, layer thickness, calibrated meter method or sealed-storage endpoint. Obtain those decisions before storing the lot; visible cleaning does not validate contaminated grain. Field residue management, food milling and cooking remain separate tasks.

<a id="storage-boundary"></a>
## Storage remains conditional

The two endpoints above are source-specific: the Georgia range includes a boundary excluded by ICRISAT's stricter long-storage condition. Do not average them or treat their durations as identical. The sources do not establish a calibrated household moisture-measurement method, sample protocol, drying layer thickness or a universal sealed-bin design. Arrange those decisions with a grain service before storing a food lot; apparent hardness does not substitute for the missing measurement.

A separate [PM-650 measurement task](measure-pearl-millet-pm650.md) now documents operation for a supplied portion when the instrument has the applicable pearl-millet calibration. It does not close representative lot sampling, reference-method validation or drying/storage decisions.

This procedure reaches threshed grain. It does not validate long-term home storage, cleaning of contaminated food, milling, malting, dehulling or a kitchen preparation method. A separate [cooking task](cook-pearl-millet-grain.md) begins with accepted dehulled grain; it does not close those processing gaps. Obtain a food-purpose processor's acceptance criteria; a feed-grain guide alone does not establish food-grade suitability. Record measured moisture, method and intended duration when a supported storage route becomes available. [Crop](../crops/pearl-millet.md) · [Source limits](../sources/pearl-millet-research.md).


[^icrisat-pearl]: [Khairwal et al. 2007 — Pearl millet crop management and seed production manual](https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf).
[^uga-pearl]: [UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024](https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/).

[^lfsp-small-grains]: [LFSP Zimbabwe — Production Guide for Small Grains](https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf), printed pp. 23–24.
