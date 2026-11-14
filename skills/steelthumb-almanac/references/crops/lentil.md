---
type: Crop
title: Lentil for dry grain
description: Initial grain-lentil collection with US field guidance and UK hand-harvest evidence.
status: draft
sources:
- id: kew-lentil
  title: Kew POWO — Lens culinaris synonym record
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:30001819-2
- id: nrcs-lentil
  title: Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf
- id: go-lentil-trial
  title: Garden Organic — Home grown lentils, 2019 members’ experiment
  resource: https://www.gardenorganic.org.uk/home-grown-lentils
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Kew treats Lens culinaris as a synonym of Vicia lens.
    applicability:
      conditions: Taxonomic mapping inspected 2026-09-28; agronomic sources retain Lens culinaris.
    evidence:
    - source_id: kew-lentil
      relation: supports
      locator: Taxon heading and synonym statement
  - id: purpose
    kind: descriptive
    statement: Lentil is a pulse grown for edible seed.
    applicability:
      conditions: Cultivated grain purpose; not a sprout or microgreen protocol.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF pages 1–2, Uses — Commercial crop
  - id: labor
    kind: descriptive
    statement: Garden Organic’s 2019 garden experiment reported that extracting the lentils by hand was
      very time consuming.
    applicability:
      conditions: Reported experience with Flora and Anicia in UK member gardens; not universal economics.
    evidence:
    - source_id: go-lentil-trial
      relation: supports
      locator: Summary; Results — Yields; Verdict
---

# Lentil for dry grain

<a id="identity"></a>
Kew treats Lens culinaris as a synonym of Vicia lens.[^kew-lentil]

<a id="purpose"></a>
Lentil is a pulse grown for edible seed.[^nrcs-lentil]

<a id="labor"></a>
Garden Organic’s 2019 garden experiment reported that extracting the lentils by hand was very time consuming.[^go-lentil-trial]

Retain a labeled cultivar, seed origin and grain purpose. This profile covers cultivated planting material, not wild vetch identification. A supermarket food label does not supply cultivar adaptation, germination or seed-treatment information.

| Decision | Owner |
| --- | --- |
| Starting material | [Whole viable seed and local adaptation](../procedures/sow-lentil.md#material) |
| US spring establishment | [Soil temperature](../procedures/sow-lentil.md#season), [depth and seed density](../procedures/sow-lentil.md#layout) |
| Site | [Sunny and freely drained](../procedures/sow-lentil.md#site) |
| Nodulation / nutrition | [Inoculation prerequisite and soil-test guidance](../procedures/sow-lentil.md#inoculation) |
| Crop care | [Weeds, moisture and disease checks](../procedures/care-for-lentil.md) |
| Hand harvest | [Pod or whole-plant routes](../procedures/harvest-lentil.md) |
| Indian rice-fallow sequence | [Relay versus sequential sowing](../guides/lentil-india-rice-fallow.md); local execution inputs remain open. |
| Pot / bag / greenhouse / soilless | Container geometry, density, nutrition, environmental controls and grain yield remain unresearched. |
| Sprout / microgreen | Separate production and food-use protocols required. |

[Sources and regional differences](../sources/lentil-research.md). Drying to a verified storage endpoint, cooking, cultural recipes and seed-saving isolation remain separate evidence tasks. No global maturity interval or yield promise is supplied.


[^kew-lentil]: [Kew POWO — Lens culinaris synonym record](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:30001819-2).
[^nrcs-lentil]: [Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)](https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf).
[^go-lentil-trial]: [Garden Organic — Home grown lentils, 2019 members’ experiment](https://www.gardenorganic.org.uk/home-grown-lentils).
