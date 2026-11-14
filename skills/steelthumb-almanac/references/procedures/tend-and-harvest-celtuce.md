---
type: Procedure
title: Tend and harvest celtuce stems
description: Moisture and nutrient decisions followed by single stem harvest.
status: draft
sources:
- id: ontario-celtuce2012
  title: 'Ontario Ministry of Agriculture — Specialty Cropportunities: Celtuce; modified 17 October 2012'
  resource: https://www.omafra.gov.on.ca/CropOp/en/spec_veg/leafy_veg/celt.html
- id: johnnys-celtuce
  title: 'Johnny’s Selected Seeds — Celtuce: Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/celtuce-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Ontario describes celtuce as a cool-season crop preferring well-drained light sandy loam
      or muck soils, with irrigation needed under normal Ontario conditions.
    applicability:
      conditions: Ontario regional guidance; irrigation dose and frequency not established.
    evidence:
    - source_id: ontario-celtuce2012
      relation: supports
      locator: Special Notes, Soil type, Irrigation requirements
  - id: fertility
    kind: descriptive
    statement: Ontario reports no crop-specific fertility recommendations for celtuce; lettuce guidance
      is only a starting point and outside-region recommendations may not transfer.
    applicability:
      conditions: 2012 Ontario profile, not proof of present global absence of research.
    evidence:
    - source_id: ontario-celtuce2012
      relation: supports
      locator: Fertility
  - id: cut
    kind: recommendation
    statement: Johnny’s advises cutting celtuce when the enlarged stem is 8–10 inches long.
    applicability:
      conditions: Supplier stem-harvest cue; stem length, not whole-plant height.
    evidence:
    - source_id: johnnys-celtuce
      relation: supports
      locator: HARVEST
    quantity:
      property: harvest_stem_length
      unit: inches
      min: 8
      max: 10
      basis: Length of enlarged stem at cutting.
  - id: peel
    kind: recommendation
    statement: Peel or trim away the stem’s outer skin to expose the edible core before eating.
    applicability:
      conditions: Culinary celtuce stem preparation.
    evidence:
    - source_id: johnnys-celtuce
      relation: supports
      locator: HARVEST
  relations:
  - predicate: applies_to
    target: /crops/celtuce.md
---

# Tend and harvest celtuce stems

For established [celtuce](../crops/celtuce.md) following the [direct-sowing route](sow-celtuce.md). Combining Ontario site advice with supplier harvest guidance is editorial, not a tested production package.

<a id="site"></a>
Ontario describes celtuce as a cool-season crop preferring well-drained light sandy loam or muck soils, with irrigation needed under normal Ontario conditions.[^ontario-celtuce2012]

<a id="fertility"></a>
Ontario reports no crop-specific fertility recommendations for celtuce; lettuce guidance is only a starting point and outside-region recommendations may not transfer.[^ontario-celtuce2012]

<a id="cut"></a>
Johnny’s advises cutting celtuce when the enlarged stem is 8–10 inches long.[^johnnys-celtuce]

<a id="peel"></a>
Peel or trim away the stem’s outer skin to expose the edible core before eating.[^johnnys-celtuce]

Editorial care: inspect root-zone moisture and drainage, then irrigate according to actual drying and local conditions. Obtain a soil-test and product-specific nutrient plan; no fertilizer rate is invented here. Record stem expansion and any developing defects. Use a clean knife to sever the plant at its base for the single stem harvest; the exact cutting position is an execution adaptation, not a researched optimum. Do not assume this is a repeat-cut leaf crop.

If plants elongate, compare the enlarged edible stem with the packet's intended harvest stage before calling elongation a failure. Record thin stems, flowering, leaf damage or wilting separately. Check spacing, temperature history, moisture and root condition before changing inputs. These checks narrow an investigation; they do not diagnose a disease. Persistent decline needs a local crop specialist. Compare texture and condition at the next harvest and retain unsuccessful results.

No numerical irrigation dose, market maturity day, storage method, disease treatment or container geometry is established. [Sources](../sources/celtuce-research.md).


[^ontario-celtuce2012]: [Ontario Ministry of Agriculture — Specialty Cropportunities: Celtuce; modified 17 October 2012](https://www.omafra.gov.on.ca/CropOp/en/spec_veg/leafy_veg/celt.html).
[^johnnys-celtuce]: [Johnny’s Selected Seeds — Celtuce: Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/celtuce-key-growing-information.html).

For early flowering, review the [crop-specific daylength evidence](../guides/celtuce-production-evidence.md#daylength) and retain cultivar and planting-season context.
