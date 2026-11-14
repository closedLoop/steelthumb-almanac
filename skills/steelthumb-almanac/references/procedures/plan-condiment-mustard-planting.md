---
type: Procedure
title: Plan condiment-mustard planting
description: Separate seed mass by condiment class and resolve missing establishment inputs.
status: draft
sources:
- id: time
  title: Saskatchewan Mustard Development Commission — Time, updated April 2025
  resource: https://saskmustard.com/production-manual/seeding/time-of-seeding/index.html
- id: rate
  title: Saskatchewan Mustard Development Commission — Rate, updated April 2025
  resource: https://saskmustard.com/production-manual/seeding/seeding-rate/index.html
- id: ndsu-mustard
  title: Hans Kandel — Tame Mustard Production, NDSU A935, reviewed August 2022
  resource: https://www.ndsu.edu/agriculture/extension/publications/tame-mustard-production
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: The Prairie manual recommends early spring sowing to use spring moisture and avoid the
      hottest part of the season.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: time
      relation: supports
      locator: Opening paragraph
  - id: yellow-rate
    kind: recommendation
    statement: For yellow mustard, the manual recommends 7–10 pounds of seed per acre.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: rate
      relation: supports
      locator: Second paragraph
    quantity:
      property: seed_mass_rate
      unit: lb/acre
      min: 7
      max: 10
      basis: Yellow condiment mustard mass rate.
  - id: brown-rate
    kind: recommendation
    statement: For brown and oriental mustard, the manual recommends 4–6 pounds of seed per acre.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: rate
      relation: supports
      locator: Second paragraph
    quantity:
      property: seed_mass_rate
      unit: lb/acre
      min: 4
      max: 6
      basis: Brown/oriental condiment mustard mass rate.
  - id: stand
    kind: recommendation
    statement: Both condiment groups target 7–11 established plants per square foot.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: rate
      relation: supports
      locator: Second paragraph
    quantity:
      property: target_plant_density
      unit: plant/ft2
      min: 7
      max: 11
      basis: Established stand, not seeds sown.
  - id: nd-seedbed
    kind: recommendation
    statement: NDSU calls for a firm, fairly level mustard seedbed.
    applicability:
      conditions: North Dakota condiment-mustard field guidance, reviewed 2022; confirm local cultivar/site
        fit.
    evidence:
    - source_id: ndsu-mustard
      relation: supports
      locator: Seedbed Preparation
  - id: nd-season
    kind: recommendation
    statement: NDSU places North Dakota sowing between April 20 and May 15, avoiding damaging frost just
      after emergence.
    applicability:
      conditions: North Dakota condiment-mustard field guidance, reviewed 2022; confirm local cultivar/site
        fit.
    evidence:
    - source_id: ndsu-mustard
      relation: supports
      locator: Seeding Date and Rate, first paragraph
  - id: nd-depth
    kind: recommendation
    statement: NDSU recommends sowing mustard 0.5–1.5 inches deep in moist soil and a firm seedbed.
    applicability:
      conditions: North Dakota condiment-mustard field guidance, reviewed 2022; confirm local cultivar/site
        fit.
    evidence:
    - source_id: ndsu-mustard
      relation: supports
      locator: Seeding Date and Rate, third paragraph
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 1.5
      basis: North Dakota grain-purpose placement below soil surface.
  - id: nd-yellow-rate
    kind: recommendation
    statement: NDSU specifies 10–14 pounds per acre for yellow mustard drilled with a grain drill or air
      seeder.
    applicability:
      conditions: North Dakota condiment-mustard field guidance, reviewed 2022; confirm local cultivar/site
        fit.
    evidence:
    - source_id: ndsu-mustard
      relation: supports
      locator: Seeding Date and Rate, second paragraph
    quantity:
      property: seed_mass_rate
      unit: lb/acre
      min: 10
      max: 14
      basis: North Dakota yellow-mustard field rate.
  - id: nd-brown-rate
    kind: recommendation
    statement: NDSU specifies 6 pounds per acre for solid-seeded brown and oriental mustard.
    applicability:
      conditions: North Dakota condiment-mustard field guidance, reviewed 2022; confirm local cultivar/site
        fit.
    evidence:
    - source_id: ndsu-mustard
      relation: supports
      locator: Seeding Date and Rate, second paragraph
    quantity:
      property: seed_mass_rate
      unit: lb/acre
      value: 6
      basis: North Dakota brown/oriental field seed mass.
  relations:
  - predicate: applies_to
    target: /crops/mustard-seed.md
---

# Plan condiment-mustard planting

<a id="season"></a>
The Prairie manual recommends early spring sowing to use spring moisture and avoid the hottest part of the season.[^time]

<a id="yellow-rate"></a>
For yellow mustard, the manual recommends 7–10 pounds of seed per acre.[^rate]

<a id="brown-rate"></a>
For brown and oriental mustard, the manual recommends 4–6 pounds of seed per acre.[^rate]

<a id="stand"></a>
Both condiment groups target 7–11 established plants per square foot.[^rate]

Have authenticated seed, germination information, a measured plot, local soil assessment and water access. Editorial sequence: choose a locally suitable cultivar and season, record species/class, calculate seed mass for the area and keep the final stand target distinct from sowing mass. A seed lot's germination and actual emergence matter; do not turn the stand target directly into a seeds-per-hole prescription.

The Saskatchewan depth page remains inaccessible. The North Dakota branch below now supplies grain-purpose depth and seedbed guidance; it is not silently assigned to Saskatchewan. Resolve local row geometry, exposure, moisture, fertilizer and prior-treatment constraints before execution. This remains a planning procedure with a regional machine-sowing branch, not a complete hand-sowing recipe.

After selecting a supported regional method, record emergence and compare actual stand across representative areas. Investigate missing stations before choosing to resow. [Care](care-for-condiment-mustard.md) distinguishes feeding injury from other stand losses. [Harvest](harvest-condiment-mustard.md) retains class-specific maturity. [Crop hub](../crops/mustard-seed.md).


[^time]: [Saskatchewan Mustard Development Commission — Time, updated April 2025](https://saskmustard.com/production-manual/seeding/time-of-seeding/index.html).
[^rate]: [Saskatchewan Mustard Development Commission — Rate, updated April 2025](https://saskmustard.com/production-manual/seeding/seeding-rate/index.html).

<a id="nd-seedbed"></a>
NDSU calls for a firm, fairly level mustard seedbed.[^ndsu-mustard]

<a id="nd-season"></a>
NDSU places North Dakota sowing between April 20 and May 15, avoiding damaging frost just after emergence.[^ndsu-mustard]

<a id="nd-depth"></a>
NDSU recommends sowing mustard 0.5–1.5 inches deep in moist soil and a firm seedbed.[^ndsu-mustard]

<a id="nd-yellow-rate"></a>
NDSU specifies 10–14 pounds per acre for yellow mustard drilled with a grain drill or air seeder.[^ndsu-mustard]

<a id="nd-brown-rate"></a>
NDSU specifies 6 pounds per acre for solid-seeded brown and oriental mustard.[^ndsu-mustard]

[^ndsu-mustard]: [Hans Kandel — Tame Mustard Production, NDSU A935, reviewed August 2022](https://www.ndsu.edu/agriculture/extension/publications/tame-mustard-production).

## Use the North Dakota branch

For applicable North Dakota conditions, select the local season and species-specific mass above, prepare the firm seedbed, set and check placement depth, sow with calibrated equipment, cover and label. NDSU places its higher yellow-mustard rates on heavy/fertile soils or where emergence may be difficult; obtain the lot-specific recommendation before choosing within the range. Hand placement would be a garden adaptation and still needs row geometry and seed distribution guidance.

Inspect emergence and surface crusting, then compare affected and unaffected areas before a replant decision. Record the actual depth, moisture and seed lot. Do not combine North Dakota's yellow seed mass with Saskatchewan's stand target and label the result an independently validated package. Both regional branches remain visible; neither is a universal optimum.

