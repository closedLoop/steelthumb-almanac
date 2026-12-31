---
type: Procedure
title: Establish a wine cap bed
description: Separate supplier methods for a hardwood-chip bed and a fall-planted straw bed.
status: draft
sources:
- id: ns-wine-spawn
  title: Organic Wine Cap Mushroom Sawdust Spawn — North Spore
  resource: https://northspore.com/products/wine-cap-sawdust-spawn
- id: ns-wine-guide
  title: How to Grow Wine Cap Mushrooms — Mary Berecka, North Spore, 2025-10-11
  resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-wine-cap
- id: ff-wine-fall-2025
  title: Field & Forest Products — How to Plant a Wine Cap Mushroom Bed In Fall for a Spring Harvest (26
    August 2025)
  resource: https://fieldforest.net/blog/how-to-plant-a-wine-cap-mushroom-bed-in-fall-for-a-spring-harvest/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: substrate
    kind: recommendation
    statement: Use clean, untreated hardwood chips or sawdust; avoid branches and very large pieces.
    applicability:
      conditions: North Spore wine cap sawdust-spawn product; outdoor hardwood-chip bed. Supplier directions,
        not a tested global optimum.
    evidence:
    - source_id: ns-wine-spawn
      relation: supports
      locator: Cultivation; Inoculation
  - id: site
    kind: recommendation
    statement: Choose partial shade and clear debris to bare ground or grass so the bed contacts soil.
    applicability:
      conditions: North Spore wine cap sawdust-spawn product; outdoor hardwood-chip bed. Supplier directions,
        not a tested global optimum.
    evidence:
    - source_id: ns-wine-spawn
      relation: supports
      locator: 'Inoculation: site and first bullet'
  - id: area
    kind: recommendation
    statement: The cited spawn bag inoculates approximately 16 square feet.
    applicability:
      conditions: North Spore wine cap sawdust-spawn product; outdoor hardwood-chip bed. Supplier directions,
        not a tested global optimum.
    evidence:
    - source_id: ns-wine-spawn
      relation: supports
      locator: 'Inoculation: first bullet'
    quantity:
      property: bed_area_per_product_bag
      unit: ft2
      value: 16
      basis: One cited supplier bag; mass unspecified.
  - id: base
    kind: recommendation
    statement: Spread about 1 inch of woody substrate, then crumble spawn evenly over it.
    applicability:
      conditions: North Spore wine cap sawdust-spawn product; outdoor hardwood-chip bed. Supplier directions,
        not a tested global optimum.
    evidence:
    - source_id: ns-wine-spawn
      relation: supports
      locator: 'Inoculation: second and third bullets'
    quantity:
      property: base_layer_depth
      unit: in
      value: 1
      basis: Approximate layer below spawn.
  - id: cover
    kind: recommendation
    statement: Cover spawn with 2–3 inches of woody substrate and water thoroughly.
    applicability:
      conditions: North Spore wine cap sawdust-spawn product; outdoor hardwood-chip bed. Supplier directions,
        not a tested global optimum.
    evidence:
    - source_id: ns-wine-spawn
      relation: supports
      locator: 'Inoculation: fourth and fifth bullets'
    quantity:
      property: cover_layer_depth
      unit: in
      min: 2
      max: 3
      basis: Layer above spawn; not total bed depth.
  - id: season
    kind: recommendation
    statement: North Spore advises inoculation after average daytime temperatures exceed freezing and
      at least four weeks before frost.
    applicability:
      conditions: Supplier temperate-season guidance; frost timing must be local.
    evidence:
    - source_id: ns-wine-guide
      relation: supports
      locator: Temperature
    quantity:
      property: minimum_prefrost_interval
      unit: week
      value: 4
      basis: From inoculation to frost; not time to fruiting.
  - id: ff-material
    kind: recommendation
    statement: Use clean, dry oat, wheat or rye straw, not hay.
    applicability:
      conditions: Field & Forest fall-planted straw-primary outdoor wine-cap bed; supplier method, not
        a universal climate or yield claim.
    evidence:
    - source_id: ff-wine-fall-2025
      relation: supports
      locator: Steps 2–3
  - id: ff-rate
    kind: recommendation
    statement: Use 5 lb sawdust spawn for about 32 lb straw across 25 ft².
    applicability:
      conditions: Field & Forest fall-planted straw-primary outdoor wine-cap bed; supplier method, not
        a universal climate or yield claim.
    evidence:
    - source_id: ff-wine-fall-2025
      relation: supports
      locator: Step 3
    quantity:
      property: spawn_mass
      value: 5
      unit: lb
      basis: Supplier bag for approximately 32 lb straw and 25 ft²; straw moisture basis not specified.
  - id: ff-soak
    kind: recommendation
    statement: Soak straw for 3–5 days, then drain.
    applicability:
      conditions: Field & Forest fall-planted straw-primary outdoor wine-cap bed; supplier method, not
        a universal climate or yield claim.
    evidence:
    - source_id: ff-wine-fall-2025
      relation: supports
      locator: Steps 4–5
    quantity:
      property: straw_soaking_duration
      min: 3
      max: 5
      unit: day
      basis: Supplier preferred hydration method before construction, not a validated pasteurization treatment.
  - id: ff-layers
    kind: recommendation
    statement: Layer 3 inches straw, half the spawn, another 3 inches straw, remaining spawn, then 2 inches
      wood chips.
    applicability:
      conditions: Field & Forest fall-planted straw-primary outdoor wine-cap bed; supplier method, not
        a universal climate or yield claim.
    evidence:
    - source_id: ff-wine-fall-2025
      relation: supports
      locator: Step 5
  relations:
  - predicate: applies_to
    target: /crops/wine-cap.md
  - predicate: applies_to
    target: /systems/outdoor-mushroom-beds.md
---

# Establish a wine cap bed

Choose a supplier branch before gathering materials. The first branch below uses the existing North Spore hardwood-chip product; the later branch uses Field & Forest straw-bed instructions. Do not mix their bag rates or layers.

## North Spore hardwood-chip branch

Have the specified spawn product, known untreated hardwood material, water, a ruler and a measured site. Confirm the supplied bag and current instructions match this route before using its area rate; obtain the supplier rate for other bag sizes. No spawn-mass conversion is possible from the inspected page.

Select the local seasonal window before opening spawn. Then prepare the site, measure its area, build the lower layer, distribute spawn, cover and water as below.

<a id="substrate"></a>
Use clean, untreated hardwood chips or sawdust; avoid branches and very large pieces.[^ns-wine-spawn]

<a id="site"></a>
Choose partial shade and clear debris to bare ground or grass so the bed contacts soil.[^ns-wine-spawn]

<a id="area"></a>
The cited spawn bag inoculates approximately 16 square feet.[^ns-wine-spawn]

<a id="base"></a>
Spread about 1 inch of woody substrate, then crumble spawn evenly over it.[^ns-wine-spawn]

<a id="cover"></a>
Cover spawn with 2–3 inches of woody substrate and water thoroughly.[^ns-wine-spawn]

<a id="season"></a>
North Spore advises inoculation after average daytime temperatures exceed freezing and at least four weeks before frost.[^ns-wine-guide]

Record actual bed area, layer depths, wood origin and date, then follow [bed care](care-for-wine-cap-bed.md). Compare the setup with this route if establishment fails; do not assume inoculation guarantees colonization.

## Field & Forest fall straw-bed branch

Start with identified wine-cap sawdust spawn matching this supplier’s instructions, known straw material, a measured outdoor site and equipment for soaking and draining. Confirm local autumn timing with the supplier; the article’s seasonal example is not a global calendar. Resolve shade, drainage and water access for the actual site before construction.

<a id="ff-material"></a>
Use clean, dry oat, wheat or rye straw, not hay.[^ff-wine-fall-2025]

<a id="ff-rate"></a>
Use 5 lb sawdust spawn for about 32 lb straw across 25 ft².[^ff-wine-fall-2025]

<a id="ff-soak"></a>
Soak straw for 3–5 days, then drain.[^ff-wine-fall-2025]

<a id="ff-layers"></a>
Layer 3 inches straw, half the spawn, another 3 inches straw, remaining spawn, then 2 inches wood chips.[^ff-wine-fall-2025]

The two straw layers total 6 inches before the separate chip cap; these are construction depths, not replenishment quantities. The source does not label the straw weight as dry matter or define compaction, so do not derive a dry-weight spawn percentage or packed substrate volume. Hydration is not evidence of sterilization or pasteurization. The wood-chip cap serves a different role from the primary food material in the hardwood-only branch. Keep the material identity and supplier instructions with the record.

After building, record area, spawn lot, substrate weights as received, soak dates and actual layer depths. Observe moisture and establishment through the [care task](care-for-wine-cap-bed.md); that connection is an editorial cross-source extension, not a single tested protocol. For fruiting bodies, retain the [identity and harvest checks](harvest-wine-cap.md). Local watering quantity, contamination diagnosis and measured regional performance remain unresolved. No promised spring harvest or higher yield is adopted.

## Route boundary

The North Spore branch selects the product-page shallow bed. The same supplier's article describes a deeper alternating-layer bed; it is an alternative, not additional layers to append here. The hardwood-only selection avoids their differing mixed-wood proportions. See [source notes](../sources/wine-cap-research.md) before adapting. No pasteurization, fertilizer or universal watering volume is prescribed by this procedure.

[Crop](../crops/wine-cap.md) · [Outdoor bed system](../systems/outdoor-mushroom-beds.md).


[^ns-wine-spawn]: [Organic Wine Cap Mushroom Sawdust Spawn — North Spore](https://northspore.com/products/wine-cap-sawdust-spawn).
[^ns-wine-guide]: [How to Grow Wine Cap Mushrooms — Mary Berecka, North Spore, 2025-10-11](https://northspore.com/blogs/the-black-trumpet/species-spotlight-wine-cap).

[^ff-wine-fall-2025]: [Field & Forest Products — How to Plant a Wine Cap Mushroom Bed In Fall for a Spring Harvest (26 August 2025)](https://fieldforest.net/blog/how-to-plant-a-wine-cap-mushroom-bed-in-fall-for-a-spring-harvest/).
