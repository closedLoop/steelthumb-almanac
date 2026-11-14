---
type: Procedure
title: Harvest and thresh upland rice
description: Nigerian maturity, stem cutting and clean threshing surface, with timing conflict retained.
status: draft
sources:
- id: warda-upland
  title: 'S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu
    and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted
    copy'
  resource: https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Harvest when grains are hard and turning yellow or brown.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 28, Harvesting
  - id: cut
    kind: recommendation
    statement: Cut stems with a sickle about 10–15 cm above ground.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 28, Harvesting
    quantity:
      property: cut_height
      unit: cm
      min: 10
      max: 15
      basis: Stem height above ground for the handbook harvest route.
  - id: thresh
    kind: recommendation
    statement: Thresh over a mat or tarpaulin on concrete, avoiding dehusking the grains.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 29, Threshing
  - id: winnow
    kind: recommendation
    statement: Winnow threshed paddy to separate chaff and empty grains from filled grains.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; threshed paddy with
        hull retained. Publication date not confirmed. Grain moisture basis and storage duration are unspecified
        in the inspected passage; equipment and local conditions require qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 30, Winnowing
  relations:
  - predicate: applies_to
    target: /crops/upland-rice.md
---

# Harvest and thresh upland rice

## Purpose and prerequisites

Collect mature upland rice grain with the hull retained. Identify the cultivar and inspect grain across the planting. Prepare a sickle, collection area and threshing surface/equipment; arrange drying and dehulling separately. This route does not finish edible rice for cooking.

## Supported harvest actions

<a id="ready"></a>
Harvest when grains are hard and turning yellow or brown.[^warda-upland]

<a id="cut"></a>
Cut stems with a sickle about 10–15 cm above ground.[^warda-upland]

<a id="thresh"></a>
Thresh over a mat or tarpaulin on concrete, avoiding dehusking the grains.[^warda-upland]

The source describes beating the crop against a surface, stick or drum or using mechanical equipment. It gives no universal machine setting. Follow the actual equipment instructions and inspect broken or prematurely dehulled grain.

## Clean the threshed grain

<a id="winnow"></a>
Winnow threshed paddy to separate chaff and empty grains from filled grains.[^warda-upland]

Continue to the [drying and milling reference](dry-upland-rice-paddy.md). Neither winnowing nor visible cleanliness establishes food acceptance.

## Timing conflict and follow-up

The harvest section says to stand the cut crop upright to dry before threshing; the next section says to thresh immediately after harvest. The condition distinguishing these directions is not specified. Resolve harvest moisture and a local handling plan before choosing a waiting period; no invented duration reconciles them.

Record grain stage, cut date, handling delay, losses and visible damage. Measured drying, dehulling settings, food-quality checks, cooking and storage remain separate research tasks. [Grain-moisture principles](../methods/measure-grain-moisture.md) require an actual rice calibration; maize targets must not be inherited.

[Crop](../crops/upland-rice.md) · [Establishment](establish-upland-rice.md) · [Sources](../sources/upland-rice-research.md).


[^warda-upland]: [S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted copy](https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf).
