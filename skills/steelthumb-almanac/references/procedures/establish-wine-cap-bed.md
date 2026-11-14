---
type: Procedure
title: Establish a wine cap bed
description: Inoculate an outdoor hardwood-chip bed using a labeled North Spore spawn bag.
status: draft
sources:
- id: ns-wine-spawn
  title: Organic Wine Cap Mushroom Sawdust Spawn — North Spore
  resource: https://northspore.com/products/wine-cap-sawdust-spawn
- id: ns-wine-guide
  title: How to Grow Wine Cap Mushrooms — Mary Berecka, North Spore, 2025-10-11
  resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-wine-cap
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
  relations:
  - predicate: applies_to
    target: /crops/wine-cap.md
  - predicate: applies_to
    target: /systems/outdoor-mushroom-beds.md
---

# Establish a wine cap bed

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

## Route boundary

This selects the product-page shallow bed. The same supplier's article describes a deeper alternating-layer bed; it is an alternative, not additional layers to append here. The hardwood-only selection avoids their differing mixed-wood proportions. See [source notes](../sources/wine-cap-research.md) before adapting. No pasteurization, fertilizer or universal watering volume is prescribed by this procedure.

[Crop](../crops/wine-cap.md) · [Outdoor bed system](../systems/outdoor-mushroom-beds.md).


[^ns-wine-spawn]: [Organic Wine Cap Mushroom Sawdust Spawn — North Spore](https://northspore.com/products/wine-cap-sawdust-spawn).
[^ns-wine-guide]: [How to Grow Wine Cap Mushrooms — Mary Berecka, North Spore, 2025-10-11](https://northspore.com/blogs/the-black-trumpet/species-spotlight-wine-cap).
