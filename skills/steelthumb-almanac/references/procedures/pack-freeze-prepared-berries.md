---
type: Procedure
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: container
    kind: recommendation
    statement: Use moisture-vapor-resistant freezer packaging with a secure closure.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-containers
      relation: supports
      locator: Opening requirements; Rigid Containers
  - id: headspace
    kind: recommendation
    statement: For a direct dry pack without sugar or liquid in pint or quart containers, leave ½ inch
      of headspace.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-headspace
      relation: supports
      locator: Dry Pack row, all four columns; double-asterisk footnote
    quantity:
      property: headspace
      unit: inch
      value: 0.5
      basis: Direct dry pack without sugar or liquid; pint or quart container, wide or narrow opening.
  - id: temperature
    kind: recommendation
    statement: Freeze food at 0 °F or colder.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-pointers
      relation: supports
      locator: First bullet
    quantity:
      property: freezing_temperature
      unit: degF
      value: 0
      basis: Upper freezer-temperature limit, not fruit core measurement; 0 °F is approximately −17.8
        °C.
  - id: load
    kind: recommendation
    statement: Add only as much unfrozen food as the freezer can freeze within 24 hours, leaving space
      between packages for air circulation.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-pointers
      relation: supports
      locator: Loading and package-spacing bullets
    quantity:
      property: batch_freezing_window
      unit: hour
      value: 24
      basis: Freezer loading criterion, not a guaranteed redcurrant freezing duration.
  - id: seal
    kind: recommendation
    statement: Keep rigid-container sealing edges free of food and moisture, close tightly and label the
      contents, added ingredients, quantity, form and packaging date.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-packaging
      relation: supports
      locator: Sealing and labeling bullets
  - id: thaw
    kind: recommendation
    statement: Thaw in a refrigerator at 40 °F or colder; thaw only the quantity needed.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-thawing
      relation: supports
      locator: Opening temperature guidance; Fruits
    quantity:
      property: refrigerator_thawing_temperature
      unit: degF
      value: 40
      basis: Upper refrigerator-temperature limit; 40 °F is approximately 4.4 °C.
  - id: limit
    kind: descriptive
    statement: Freezing does not sterilize food.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-freezing
      relation: supports
      locator: Opening paragraph
  - id: tray
    kind: recommendation
    statement: For tray packing, spread prepared berries in one layer on a shallow tray and freeze; promptly
      package them once frozen and return them to the freezer.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-tray
      relation: supports
      locator: Tray-pack paragraph
  - id: tray-headspace
    kind: recommendation
    statement: Tray-packed foods do not require the expansion headspace used for direct packs.
    applicability:
      conditions: NCHFP household guidance for prepared whole redcurrants or cultivated Ribes gooseberries,
        without added sugar or liquid; direct pack unless tray pack explicitly named. Not Cape gooseberry,
        other currant taxa, puree, syrup or canning.
    evidence:
    - source_id: nchfp-packaging
      relation: supports
      locator: Headspace exceptions bullet
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
  - predicate: applies_to
    target: /crops/gooseberry.md
title: Pack, freeze and thaw prepared redcurrants or gooseberries
description: Shared unsweetened direct and tray packing, with distinct headspace rules and household cold-chain
  checks.
status: draft
sources:
- id: nchfp-currants
  title: NCHFP — Freezing Currants
  resource: https://nchfp.uga.edu/how/freeze/fruits/freezing-currants/
- id: nchfp-containers
  title: NCHFP — Containers for Freezing
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/containers-for-freezing/
- id: nchfp-headspace
  title: NCHFP — Headspace to Allow
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/headspace-to-allow/
- id: nchfp-pointers
  title: NCHFP — Freezing Pointers
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/freezing-pointers/
- id: nchfp-packaging
  title: NCHFP — Packaging and Labeling Foods
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/packaging-and-labeling-foods/
- id: nchfp-thawing
  title: NCHFP — Thawing and Preparing Foods for Serving
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/thawing-and-preparing-foods-for-serving/
- id: nchfp-freezing
  title: NCHFP — Freezing
  resource: https://nchfp.uga.edu/how/freeze/
- id: nchfp-gooseberries
  title: NCHFP — Freezing Gooseberries
  resource: https://nchfp.uga.edu/how/freeze/fruits/freezing-gooseberries/
- id: nchfp-tray
  title: NCHFP — Dry or Tray Packing for Fruits
  resource: https://nchfp.uga.edu/how/freeze/freeze-general-information/dry-or-tray-packing-for-fruits/
---

# Pack, freeze and thaw prepared redcurrants or gooseberries

Complete crop-specific preparation first: [redcurrant](freeze-redcurrant.md#prepare) or [gooseberry](freeze-gooseberry.md#prepare). This shared procedure applies only to those documented whole-fruit routes. The crop pages each authorize dry packing, including a tray alternative.[^nchfp-currants][^nchfp-gooseberries]

Gather clean rigid pint or quart freezer containers, secure lids, labels and an appliance thermometer. For the tray option, also have a shallow tray and space to keep it level. The pint/quart choice is an editorial selection within the source's options. Use packaging designed for freezing; ordinary glass is not an equivalent substitute.[^nchfp-containers]

Before either branch, check the [freezer temperature](#temperature) and [batch capacity](#load).

## Choose direct or tray pack

<a id="container"></a>
Use moisture-vapor-resistant freezer packaging with a secure closure.[^nchfp-containers]

Add no sugar or liquid in either branch. Keep the berry identity and intended later recipe with the batch.

### Direct pack

Pack prepared whole berries into the selected container.[^nchfp-tray]

<a id="headspace"></a>
For a direct dry pack without sugar or liquid in pint or quart containers, leave ½ inch of headspace.[^nchfp-headspace]

### Tray pack

<a id="tray"></a>
For tray packing, spread prepared berries in one layer on a shallow tray and freeze; promptly package them once frozen and return them to the freezer.[^nchfp-tray]

<a id="tray-headspace"></a>
Tray-packed foods do not require the expansion headspace used for direct packs.[^nchfp-packaging]

Do not apply the direct-pack expansion rule as a requirement for berries already frozen on a tray. Retain enough clearance to close the container securely; this practical closure check does not prescribe a new measured headspace.

## Seal and freeze

<a id="seal"></a>
Keep rigid-container sealing edges free of food and moisture, close tightly and label the contents, added ingredients, quantity, form and packaging date.[^nchfp-packaging]

<a id="temperature"></a>
Freeze food at 0 °F or colder.[^nchfp-pointers]

The freezer limit is approximately −17.8°C. Freeze promptly after sealing.[^nchfp-pointers]

<a id="load"></a>
Add only as much unfrozen food as the freezer can freeze within 24 hours, leaving space between packages for air circulation.[^nchfp-pointers]

Use the appliance's capacity instructions when planning the batch. This is a loading criterion, not a guaranteed berry-core freezing time. Frozen packages may then be stored together.[^nchfp-pointers]

## Thaw and investigate problems

<a id="thaw"></a>
Thaw in a refrigerator at 40 °F or colder; thaw only the quantity needed.[^nchfp-thawing]

The refrigerator limit is approximately 4.4°C. Keep the fruit in its package during refrigerator thawing. The source's syrup-pack thawing duration is not a duration for this unsweetened method; choose the later recipe before thawing.[^nchfp-thawing]

<a id="limit"></a>
Freezing does not sterilize food.[^nchfp-freezing]

This method does not rescue suspect fruit or make it shelf-stable. No crop-specific freezer life or post-thaw holding time is supplied.

Editorial checks: inspect closures before storage. If packages freeze slowly, compare the load, spacing and measured temperature with this procedure and the appliance instructions before adding more unfrozen fruit. For tray packs, check when the fruit has frozen and package it promptly rather than leaving it exposed. Record later quality separately from the method. A power failure or unknown temperature history requires a separate food-preservation decision using the actual time/temperature record; no outage salvage rule is inferred here.

Crop hubs: [redcurrant](../crops/redcurrant.md), [gooseberry](../crops/gooseberry.md). [Source inspection](../sources/berry-freezing-research.md). Sweetened packs, purees, jams and canning remain separate tasks.

[^nchfp-currants]: [NCHFP — Freezing Currants](https://nchfp.uga.edu/how/freeze/fruits/freezing-currants/).

[^nchfp-containers]: [NCHFP — Containers for Freezing](https://nchfp.uga.edu/how/freeze/freeze-general-information/containers-for-freezing/).

[^nchfp-headspace]: [NCHFP — Headspace to Allow](https://nchfp.uga.edu/how/freeze/freeze-general-information/headspace-to-allow/).

[^nchfp-pointers]: [NCHFP — Freezing Pointers](https://nchfp.uga.edu/how/freeze/freeze-general-information/freezing-pointers/).

[^nchfp-packaging]: [NCHFP — Packaging and Labeling Foods](https://nchfp.uga.edu/how/freeze/freeze-general-information/packaging-and-labeling-foods/).

[^nchfp-thawing]: [NCHFP — Thawing and Preparing Foods for Serving](https://nchfp.uga.edu/how/freeze/freeze-general-information/thawing-and-preparing-foods-for-serving/).

[^nchfp-freezing]: [NCHFP — Freezing](https://nchfp.uga.edu/how/freeze/).

[^nchfp-gooseberries]: [NCHFP — Freezing Gooseberries](https://nchfp.uga.edu/how/freeze/fruits/freezing-gooseberries/).

[^nchfp-tray]: [NCHFP — Dry or Tray Packing for Fruits](https://nchfp.uga.edu/how/freeze/freeze-general-information/dry-or-tray-packing-for-fruits/).
