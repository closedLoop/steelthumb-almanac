---
type: Procedure
title: Grow wasabi in shaded soil or a container
description: Rooted-plant establishment and care with distinct moisture, heat and pest checks.
status: draft
sources:
- id: twc-grow
  title: The Wasabi Company — Grow Your Own Wasabi
  resource: https://www.thewasabicompany.co.uk/pages/grow-your-own
- id: pnw-wasabi
  title: Miles and Daniels — Growing Wasabi in the Pacific Northwest, PNW605, July 2019
  resource: https://s3.wp.wsu.edu/uploads/sites/2709/2021/06/PNW605.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose cool shade and fertile, well-drained soil or compost for wasabi.
    applicability:
      conditions: Supplier UK home-growing route.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: What you’ll need; Where to plant wasabi
  - id: container
    kind: recommendation
    statement: The Wasabi Company specifies a final pot of at least 9 litres.
    applicability:
      conditions: UK container guidance; minimum volume, not optimal yield.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: Where to plant wasabi
    quantity:
      property: minimum_container_volume
      unit: L
      value: 9
      basis: Final growing container, not nursery pot diameter.
  - id: crown
    kind: recommendation
    statement: Keep the crown slightly above the soil rather than burying it.
    applicability:
      conditions: Rooted plant transplanting; no invented numerical depth.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: Where to plant wasabi, final paragraph
  - id: maintenance
    kind: recommendation
    statement: Keep the medium moist without waterlogging and feed with compost top dressing or general-purpose
      plant food.
    applicability:
      conditions: UK home route; dose depends on medium and chosen product.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: Where to plant wasabi; How to care for wasabi
  - id: winter
    kind: recommendation
    statement: Use straw or fleece to protect the crown during severe cold.
    applicability:
      conditions: UK supplier protection advice, not a guarantee of winter survival.
    evidence:
    - source_id: twc-grow
      relation: supports
      locator: How to care for wasabi
  - id: slugs
    kind: recommendation
    statement: Slugs can severely damage young wasabi; remove observed slugs by hand.
    applicability:
      conditions: Crop-specific pest association and physical response.
    evidence:
    - source_id: pnw-wasabi
      relation: supports
      locator: PDF page 11 — Foliar Pests, Slugs
  - id: wilt-check
    kind: descriptive
    statement: Persistent transplant wilting can reflect poor root development or poor contact with the
      planting medium.
    applicability:
      conditions: Candidate causes, not a diagnosis from wilt alone.
    evidence:
    - source_id: pnw-wasabi
      relation: supports
      locator: PDF page 10 — Planting
  relations:
  - predicate: applies_to
    target: /crops/wasabi.md
---

# Grow wasabi in shaded soil or a container

Have a healthy rooted wasabi plant, drained medium, suitable shade, water, a label and a feeding product suited to the medium. This route begins after nursery establishment. Obtain supplier instructions for unrooted starts, seed or recently deflasked tissue culture.

<a id="site"></a>
Choose cool shade and fertile, well-drained soil or compost for wasabi.[^twc-grow]

<a id="container"></a>
The Wasabi Company specifies a final pot of at least 9 litres.[^twc-grow]

<a id="crown"></a>
Keep the crown slightly above the soil rather than burying it.[^twc-grow]

<a id="maintenance"></a>
Keep the medium moist without waterlogging and feed with compost top dressing or general-purpose plant food.[^twc-grow]

<a id="winter"></a>
Use straw or fleece to protect the crown during severe cold.[^twc-grow]

Editorial implementation: use one rooted plant in the selected container; the count is a conservative layout choice, not a comparative density result. Make room for its root ball, settle the medium while keeping the crown exposed, water gently and record the date. Check drain outlets and root-zone moisture during dry or hot spells. Choose feeding rate and interval from the actual product label after accounting for nutrients already in the medium. The reference does not establish a universal dose or water volume. For multiple plants in a bed, obtain cultivar/site spacing before scaling.

## Diagnose before changing care

<a id="slugs"></a>
Slugs can severely damage young wasabi; remove observed slugs by hand.[^pnw-wasabi]

<a id="wilt-check"></a>
Persistent transplant wilting can reflect poor root development or poor contact with the planting medium.[^pnw-wasabi]

Separate chewed holes with observed slugs from intact but wilted or yellowing leaves. Hand-remove confirmed slugs and inspect subsequent new leaves. For wilt, check whether the root zone is dry or persistently wet, whether the root ball contacts its surroundings, and whether the plant receives unexpected sun or heat. Restore appropriate moisture or drainage according to those observations; obtain local diagnosis for soft, discolored or decaying crown tissue. These are editorial checks and follow-up steps, not proof that every yellow leaf has one cause.

The supplier recommends increasing shade when inadequate summer shade accompanies yellowing.[^twc-grow] Record exposure before moving the plant and compare new growth afterward. Seasonal foliage loss, severe cold, root problems and disease remain alternatives; neither a blanket survival threshold nor an automatic pesticide treatment is supplied here.

Do not interpret nearby-stream ecology as permission to leave a soil pot submerged. [The water-grown system](../systems/wasabi-tatamiishi-beds.md) is a separate design. [Harvest](harvest-wasabi-stems-and-leaves.md) · [Wasabi hub](../crops/wasabi.md).


[^twc-grow]: [The Wasabi Company — Grow Your Own Wasabi](https://www.thewasabicompany.co.uk/pages/grow-your-own).
[^pnw-wasabi]: [Miles and Daniels — Growing Wasabi in the Pacific Northwest, PNW605, July 2019](https://s3.wp.wsu.edu/uploads/sites/2709/2021/06/PNW605.pdf).

For a separate Japanese field branch, use [seed-raised-stock transplantation](transplant-wasabi-tochigi-soil.md). Its stock preference and spacing do not replace this supplier pot route.
