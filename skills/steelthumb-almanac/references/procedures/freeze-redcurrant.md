---
type: Procedure
title: Freeze redcurrants without added sugar
description: Direct dry-pack preparation, container headspace, freezing and refrigerator
  thawing.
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
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: Choose plump, fully ripe redcurrants, wash in cold water and remove
      stems.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-currants
      relation: supports
      locator: Preparation
  - id: container
    kind: recommendation
    statement: Use moisture-vapor-resistant freezer packaging with a secure closure.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-containers
      relation: supports
      locator: Opening requirements; Rigid Containers
  - id: headspace
    kind: recommendation
    statement: For a direct dry pack without sugar or liquid in pint or quart containers,
      leave ½ inch of headspace.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-headspace
      relation: supports
      locator: Dry Pack row, all four columns; double-asterisk footnote
    quantity:
      property: headspace
      unit: inch
      value: 0.5
      basis: Direct dry pack without sugar or liquid; pint or quart container, wide
        or narrow opening.
  - id: temperature
    kind: recommendation
    statement: Freeze food at 0 °F or colder.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-pointers
      relation: supports
      locator: First bullet
    quantity:
      property: freezing_temperature
      unit: degF
      value: 0
      basis: Upper freezer-temperature limit, not fruit core measurement; 0 °F is approximately
        −17.8 °C.
  - id: load
    kind: recommendation
    statement: Add only as much unfrozen food as the freezer can freeze within 24
      hours, leaving space between packages for air circulation.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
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
    statement: Keep rigid-container sealing edges free of food and moisture, close
      tightly and label the contents, added ingredients, quantity, form and packaging
      date.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-packaging
      relation: supports
      locator: Sealing and labeling bullets
  - id: thaw
    kind: recommendation
    statement: Thaw in a refrigerator at 40 °F or colder; thaw only the quantity needed.
    applicability:
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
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
      conditions: NCHFP home-food guidance applied to identified ripe redcurrant fruit;
        direct unsweetened dry pack, not syrup, puree, canning or wild-fruit identification.
    evidence:
    - source_id: nchfp-freezing
      relation: supports
      locator: Opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
---

# Freeze redcurrants without added sugar

Use identified [redcurrant](../crops/redcurrant.md) fruit after [harvest](harvest-redcurrant.md). This method directly packs whole berries into containers. The source’s preparation specifies red fruit; blackcurrants, whitecurrants and dried grape currants are not silently included.

Gather a clean collection/preparation area, cold water, a draining utensil, clean freezer containers, labels and an appliance thermometer. The pint-or-quart rigid-container choice below is an editorial selection within NCHFP’s guidance. Use containers made for freezing; an ordinary glass jar is not an equivalent substitute.[^nchfp-containers]

## Prepare and pack

<a id="prepare"></a>
Choose plump, fully ripe redcurrants, wash in cold water and remove stems.[^nchfp-currants]

<a id="container"></a>
Use moisture-vapor-resistant freezer packaging with a secure closure.[^nchfp-containers]

Use a pint or quart container so the headspace instruction below applies directly. Add no sugar or liquid for this branch. Pack the berries without deliberately crushing them; this is whole-fruit freezing, not a puree method.

<a id="headspace"></a>
For a direct dry pack without sugar or liquid in pint or quart containers, leave ½ inch of headspace.[^nchfp-headspace]

<a id="seal"></a>
Keep rigid-container sealing edges free of food and moisture, close tightly and label the contents, added ingredients, quantity, form and packaging date.[^nchfp-packaging]

Mark this batch as whole redcurrants with no added sugar. Recording the cultivar and harvest date as well is an editorial aid to comparing later quality; it is not a published outcome.

## Freeze and retain the cold chain

<a id="temperature"></a>
Freeze food at 0 °F or colder.[^nchfp-pointers]

The equivalent is approximately −17.8 °C; retain the source threshold when setting/checking the appliance. Freeze promptly after sealing.[^nchfp-pointers]

<a id="load"></a>
Add only as much unfrozen food as the freezer can freeze within 24 hours, leaving space between packages for air circulation.[^nchfp-pointers]

Follow the appliance’s freezing-capacity instructions when planning the batch. The 24-hour figure limits loading; it does not promise that every package freezes in a particular number of hours. Once frozen, packages may be placed together.[^nchfp-pointers]

## Use and follow up

<a id="thaw"></a>
Thaw in a refrigerator at 40 °F or colder; thaw only the quantity needed.[^nchfp-thawing]

The refrigerator limit is approximately 4.4 °C. Keep the fruit in its package during refrigerator thawing. Do not use the source’s syrup-pack thawing time as a duration for this unsweetened pack. Frozen fruit can soften on thawing; NCHFP suggests serving dessert fruit with some ice crystals remaining.[^nchfp-thawing]

<a id="limit"></a>
Freezing does not sterilize food.[^nchfp-freezing]

Do not treat this process as a rescue for suspect fruit or as shelf-stable canning. No redcurrant-specific storage life or post-thaw holding time is established here.

Editorial follow-up: record the freezer temperature and whether packages freeze as expected. If freezing is slow, compare the load, package spacing and appliance setting with the requirements above before adding another batch. Check the next batch after correcting the arrangement. If the temperature history is uncertain or a power failure has thawed the food, obtain food-preservation advice using the actual time/temperature record before deciding whether to use or refreeze it; this task supplies no outage salvage rule. Inspect closures after packing and correct a poor seal before storage. Record quality at use separately from the handling method.

Tray freezing, sweetened packs, jam, canning, and food use of other currant taxa require their own scoped instructions. [Source inspection and scope](../sources/redcurrant-freezing-research.md).

[^nchfp-currants]: [NCHFP — Freezing Currants](https://nchfp.uga.edu/how/freeze/fruits/freezing-currants/).

[^nchfp-containers]: [NCHFP — Containers for Freezing](https://nchfp.uga.edu/how/freeze/freeze-general-information/containers-for-freezing/).

[^nchfp-headspace]: [NCHFP — Headspace to Allow](https://nchfp.uga.edu/how/freeze/freeze-general-information/headspace-to-allow/).

[^nchfp-pointers]: [NCHFP — Freezing Pointers](https://nchfp.uga.edu/how/freeze/freeze-general-information/freezing-pointers/).

[^nchfp-packaging]: [NCHFP — Packaging and Labeling Foods](https://nchfp.uga.edu/how/freeze/freeze-general-information/packaging-and-labeling-foods/).

[^nchfp-thawing]: [NCHFP — Thawing and Preparing Foods for Serving](https://nchfp.uga.edu/how/freeze/freeze-general-information/thawing-and-preparing-foods-for-serving/).

[^nchfp-freezing]: [NCHFP — Freezing](https://nchfp.uga.edu/how/freeze/).

