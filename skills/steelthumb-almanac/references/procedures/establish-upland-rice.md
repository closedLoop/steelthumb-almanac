---
type: Procedure
title: Establish and tend upland rice
description: Separate Nigerian dibble-sowing and northern supplier transplant branches.
status: draft
sources:
- id: warda-upland
  title: 'S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu
    and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted
    copy'
  resource: https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf
- id: fedco-duborskian
  title: Fedco Seeds — Duborskian Rice, product identity and Rice culture guidance
  resource: https://fedcoseeds.com/seeds/duborskian-eco-rice-4312
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose fertile soil with both drainage and water retention.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 6, Choice of land
  - id: rain
    kind: recommendation
    statement: Sow into moist soil after rains are established.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 10, Sowing time
  - id: dibble
    kind: recommendation
    statement: Dibble 5–8 seeds per station, 2–3 cm deep.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 10, Sowing methods
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Dibble route with 5–8 seeds per station, before thinning.
  - id: layout
    kind: recommendation
    statement: Use a 20 × 20 cm or 30 × 30 cm station layout.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 10, Spacing and seeding rate
    quantity:
      property: station_spacing_option
      unit: cm
      value: 20
      basis: Square 20 cm layout is one option; separate 30 cm square alternative retained in statement.
  - id: thin
    kind: recommendation
    statement: Thin dibbled stations to 2–4 seedlings at 2–3 weeks after sowing.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 11, Thinning seedlings
    quantity:
      property: thinning_time
      unit: week
      min: 2
      max: 3
      basis: Elapsed from sowing; retain 2–4 seedlings per dibbled station.
  - id: weed
    kind: recommendation
    statement: Hoe-weed within 2–3 weeks after emergence; weed again at 6–7 weeks, before panicle initiation.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; direct dibble sowing.
        Publication date not confirmed from inspected pages; historical guidance needs local cultivar/soil/season
        qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 22, Hand weeding
    quantity:
      property: first_weeding_time
      unit: week
      min: 2
      max: 3
      basis: Elapsed from emergence, not sowing; second pass at 6–7 weeks after emergence, before panicle initiation.
  - id: fedco-start
    kind: recommendation
    statement: Fedco starts rice indoors 4–5 weeks before transplanting into rich, moist, warm soil.
    applicability:
      conditions: Fedco general Rice culture instructions attached to Duborskian listing; Northeast US/Maine
        transplant context, inspected 2026-09-28. Not Nigerian direct sowing.
    evidence:
    - source_id: fedco-duborskian
      relation: supports
      locator: Rice — Culture
    quantity:
      property: indoor_start_lead_time
      unit: week
      min: 4
      max: 5
      basis: Before transplanting; source uses early June in Maine as its local example.
  - id: fedco-space
    kind: recommendation
    statement: Fedco spaces transplants 10–12 inches apart in full sun.
    applicability:
      conditions: Fedco general Rice culture instructions attached to Duborskian listing; Northeast US/Maine
        transplant context, inspected 2026-09-28. Not Nigerian direct sowing.
    evidence:
    - source_id: fedco-duborskian
      relation: supports
      locator: Rice — Culture
    quantity:
      property: transplant_spacing
      unit: in
      min: 10
      max: 12
      basis: Plant spacing; independent row width not specified.
  relations:
  - predicate: applies_to
    target: /crops/upland-rice.md
---

# Establish and tend upland rice

## Purpose and prerequisites

Choose one regional branch and a labeled cultivar. Obtain seed-lot germination information, soil assessment and a locally appropriate nutrient/water plan. Arrange postharvest processing before scaling. The Nigerian handbook’s seed pretreatment and chemical recommendations are not included here; source suitable prepared seed or resolve dormancy separately.

## Nigerian direct-sowing branch

<a id="site"></a>
Choose fertile soil with both drainage and water retention.[^warda-upland]

<a id="rain"></a>
Sow into moist soil after rains are established.[^warda-upland]

<a id="dibble"></a>
Dibble 5–8 seeds per station, 2–3 cm deep.[^warda-upland]

<a id="layout"></a>
Use a 20 × 20 cm or 30 × 30 cm station layout.[^warda-upland]

<a id="thin"></a>
Thin dibbled stations to 2–4 seedlings at 2–3 weeks after sowing.[^warda-upland]

<a id="weed"></a>
Hoe-weed within 2–3 weeks after emergence; weed again at 6–7 weeks, before panicle initiation.[^warda-upland]

Keep sowing and emergence dates distinct. The two layouts are alternatives, not a continuous optimum-spacing range. Required irrigation during rainfall gaps and cultivar-specific fertility remain open inputs.

## Northern transplant branch

<a id="fedco-start"></a>
Fedco starts rice indoors 4–5 weeks before transplanting into rich, moist, warm soil.[^fedco-duborskian]

<a id="fedco-space"></a>
Fedco spaces transplants 10–12 inches apart in full sun.[^fedco-duborskian]

This supplies lead time and plant spacing but not an exact seed depth, nursery medium, sowing density or row width. Obtain those from the actual packet before nursery setup. The supplier’s temperature is printed without an explicit unit in the inspected culture text and is not promoted to a numerical setting here.

## Inspect and follow up

Record emergence and surviving plants by station. Investigate gaps against seed quality, depth and moisture before increasing seed rate. For [post-transplant yellowing](../cultivars/rice-duborskian.md#yellowing), record timing, root disturbance, soil moisture and subsequent recovery; the published account does not establish a diagnostic rule. Soil testing and local plant-health assessment remain needed for persistent poor growth.

[Crop](../crops/upland-rice.md) · [Harvest](harvest-upland-rice.md) · [Sources](../sources/upland-rice-research.md).


[^warda-upland]: [S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted copy](https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf).
[^fedco-duborskian]: [Fedco Seeds — Duborskian Rice, product identity and Rice culture guidance](https://fedcoseeds.com/seeds/duborskian-eco-rice-4312).
