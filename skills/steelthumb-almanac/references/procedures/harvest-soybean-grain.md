---
type: Procedure
title: Harvest and assess mature soybean grain
description: Physical hand collection, drying/threshing and explicit storage-assessment limits.
status: draft
sources:
- id: takii-soy
  title: Jiro Narimatsu — Growing beans, Takii, soybean section
  resource: https://shop.takii.co.jp/s/selection/beens1604.html
- id: tnau-soy
  title: TNAU — Soybean crop production, updated 10 June 2013
  resource: https://agritech.tnau.ac.in/agriculture/pulses_soybean.html
- id: umn-storage
  title: Lizabeth Stahl and Seth Naeve — Storing, Drying, and Handling Wet Soybeans, 2018
  resource: https://blog-crop-news.extension.umn.edu/2018/10/storing-drying-and-handling-wet-soybeans.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: japan-harvest
    kind: recommendation
    statement: After yellow leaves fall and stems change colour, lift or cut soybean plants, hang dry,
      thresh and remove insect-damaged grain.
    applicability:
      conditions: Japanese home-garden mature-soybean sequence; not green edamame picking.
    evidence:
    - source_id: takii-soy
      relation: supports
      locator: ダイズ, 4 収穫
  - id: tamil-harvest
    kind: recommendation
    statement: TNAU cuts whole plants when most pods turn yellow and leaves yellow and shed.
    applicability:
      conditions: Tamil Nadu grain route; drying and processing follow collection.
    evidence:
    - source_id: tnau-soy
      relation: supports
      locator: Harvesting
  - id: storage
    kind: descriptive
    statement: Soybean storage life depends on measured grain moisture and temperature; wetter grain stores
      for less time.
    applicability:
      conditions: Minnesota grain-storage discussion; household container shelf life not validated here.
    evidence:
    - source_id: umn-storage
      relation: supports
      locator: Spoilage and Allowable Storage Time paragraphs
  relations:
  - predicate: applies_to
    target: /crops/soybean-grain.md
---

# Harvest and assess mature soybean grain

## Prepare and collect

Have cultivar/lot labels, cutting tools, a protected drying space, collection sheet, threshing/sorting equipment and an appropriate moisture measurement method. Choose the regional maturity branch matching the crop rather than using an edamame picking date.

<a id="japan-harvest"></a>
After yellow leaves fall and stems change colour, lift or cut soybean plants, hang dry, thresh and remove insect-damaged grain.[^takii-soy]

<a id="tamil-harvest"></a>
TNAU cuts whole plants when most pods turn yellow and leaves yellow and shed.[^tnau-soy]

<a id="storage"></a>
Soybean storage life depends on measured grain moisture and temperature; wetter grain stores for less time.[^umn-storage]

Editorial sequence: record pod, leaf and stem stage; collect by the selected source's action; keep lots separate during drying; thresh over a clean collection surface and sort. Before bagging for storage, obtain a measured grain-moisture result and a storage plan matched to the intended duration and actual temperature. Appearance alone does not establish the endpoint. The source's field-scale storage examples and drying-air limits are not a validated household oven recipe or sealed-jar shelf-life claim.

If plants yellow while pods remain immature, return to the [care investigation](care-for-soybean-grain.md); do not declare that crop ready from leaf colour alone. If collected grain heats, smells abnormal or develops visible mold, isolate the lot and obtain an assessment; drying or sorting is not established here as a way to restore food suitability. Record drying conditions, measured moisture, storage observations and any discarded material.

Small-batch threshing technique, quantitative drying endpoint under home conditions, packaging and duration still need evidence. Harvested mature grain requires a separate food-preparation method; tofu, miso, natto and other processes are not interchangeable with raw seed or edamame preparation. [Crop hub](../crops/soybean-grain.md) · [Sources](../sources/soybean-grain-research.md).


[^takii-soy]: [Jiro Narimatsu — Growing beans, Takii, soybean section](https://shop.takii.co.jp/s/selection/beens1604.html).
[^tnau-soy]: [TNAU — Soybean crop production, updated 10 June 2013](https://agritech.tnau.ac.in/agriculture/pulses_soybean.html).
[^umn-storage]: [Lizabeth Stahl and Seth Naeve — Storing, Drying, and Handling Wet Soybeans, 2018](https://blog-crop-news.extension.umn.edu/2018/10/storing-drying-and-handling-wet-soybeans.html).
