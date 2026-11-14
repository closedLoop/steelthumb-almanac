---
type: Crop
title: Urdbean (black gram)
description: Warm-season dry pulse with Indian field routes and a named regional cultivar.
status: draft
sources:
- id: tnau-urd
  title: Tamil Nadu Agricultural University — Blackgram crop production, undated
  resource: https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html
- id: iipr-urd
  title: ICAR-Indian Institute of Pulses Research — Urdbean, undated article
  resource: https://www.icar-iipr.org.in/urdbean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Black gram is Vigna mungo.
    applicability:
      conditions: Dry food-seed crop; not Vigna radiata.
    evidence:
    - source_id: tnau-urd
      relation: supports
      locator: BLACKGRAM heading
  - id: season-class
    kind: descriptive
    statement: Urdbean is a warm-season pulse.
    applicability:
      conditions: General crop context, not a temperature prescription.
    evidence:
    - source_id: iipr-urd
      relation: supports
      locator: Urdbean overview, second paragraph
---

# Urdbean (black gram)

<a id="identity"></a>
Black gram is Vigna mungo.[^tnau-urd]

<a id="season-class"></a>
Urdbean is a warm-season pulse.[^iipr-urd]

This hub covers mature food seed. Select labeled urdbean/black gram seed, retaining cultivar and intended culinary use. The [IPU 17-1 entry](../cultivars/urdbean-ipu-17-1.md) provides one region-specific example; it does not establish suitability in all climates.

## Quick reference

| Decision | Owning guidance |
| --- | --- |
| Season and layout | [Separate seasonal sowing routes](../procedures/plant-urdbean.md) |
| Water | [Flowering/pod formation and drainage](../procedures/care-for-urdbean.md#water) |
| Weeds | [Non-herbicide route](../procedures/care-for-urdbean.md#weeds) |
| Harvest readiness | [Pod colour and seed hardness](../procedures/harvest-urdbean.md#stage) |
| Cultivar | [IPU 17-1: Madhya Pradesh context](../cultivars/urdbean-ipu-17-1.md) |
| Food and storage | Drying endpoint, cooking, milling and fermentation need separate evidence |
| Other systems | Container, greenhouse, hydroponic, aquaponic and aeroponic routes unassessed |

Regional monsoon, irrigated and rice-fallow systems are not interchangeable. No global maturity interval or yield promise is adopted. [Sources and evidence gaps](../sources/urdbean-research.md).


[^tnau-urd]: [Tamil Nadu Agricultural University — Blackgram crop production, undated](https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html).
[^iipr-urd]: [ICAR-Indian Institute of Pulses Research — Urdbean, undated article](https://www.icar-iipr.org.in/urdbean/).

Related tropical legume: [winged bean](winged-bean.md), a distinct climbing crop with a young-pod route.
