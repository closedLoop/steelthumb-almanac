---
type: Procedure
title: Establish cultivated ground cherries
description: Named seed depth with regional nursery, hardening and bed placement.
status: draft
sources:
- id: rareseeds-aunt-molly
  title: Baker Creek / RareSeeds — Aunt Molly’s ground cherry, GR132
  resource: https://www.rareseeds.com/ground-cherry-aunt-molly-s
- id: umn-tomatillo
  title: Jill MacKenzie — Growing tomatillos and ground cherries in home gardens, Minnesota Extension,
    reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries
- id: psu-ground-cherry
  title: Penn State Extension — Growing Ground Cherries, updated 12 August 2026
  resource: https://extension.psu.edu/growing-ground-cherries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: For Aunt Molly’s, Baker Creek specifies ⅛-inch sowing depth and indoor sowing 6–8 weeks
      before the last frost.
    applicability:
      conditions: Named supplier seed route; timing is relative to frost, not transplant date.
    evidence:
    - source_id: rareseeds-aunt-molly
      relation: supports
      locator: Description; Growing Tips
    quantity:
      property: sowing_depth
      unit: in
      value: 0.125
      basis: Seed cover; indoor lead 6–8 weeks before last frost.
  - id: nursery
    kind: recommendation
    statement: Minnesota keeps germination flats at 75–85°F until emergence, then the growing medium near
      70°F with bright overhead light.
    applicability:
      conditions: Regional ground-cherry nursery; temperature of flat/medium, not general outdoor air.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Transplanting — steps 1–4
    quantity:
      property: germination_flat_temperature
      unit: degF
      min: 75
      max: 85
      basis: Until emergence; post-emergence medium 70°F.
  - id: harden
    kind: recommendation
    statement: Increase outdoor sun exposure gradually with wind protection; bring plants inside when
      nights fall below 55°F.
    applicability:
      conditions: Minnesota hardening over one to two weeks, not a frost-hardiness rating.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Transplanting — steps 6–7
    quantity:
      property: hardening_night_threshold
      unit: degF
      value: 55
      basis: Bring plants indoors below this night-air threshold.
  - id: spacing
    kind: recommendation
    statement: Allow ground-cherry plants 18–24 inches in all directions.
    applicability:
      conditions: Minnesota bed route, not tomatillo spacing.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Transplanting — ground-cherry spacing
    quantity:
      property: plant_spacing
      unit: in
      min: 18
      max: 24
      basis: In all directions.
  - id: depth
    kind: recommendation
    statement: Set the plant base level with the soil surface; do not apply tomato-style stem burial.
    applicability:
      conditions: Cultivated ground-cherry transplants; source says stems root poorly at nodes.
    evidence:
    - source_id: psu-ground-cherry
      relation: supports
      locator: Transplanting paragraph beginning Unlike tomatoes
  relations:
  - predicate: applies_to
    target: /crops/ground-cherry.md
---

# Establish cultivated ground cherries

Use labeled [ground-cherry](../crops/ground-cherry.md) seed, draining nursery containers, suitable germination medium, light and temperature measurement. Keep the packet and sowing date. Begin with the named supplier’s seed depth; the later nursery and bed instructions are regional extension guidance.

<a id="sow"></a>
For Aunt Molly’s, Baker Creek specifies ⅛-inch sowing depth and indoor sowing 6–8 weeks before the last frost.[^rareseeds-aunt-molly]

<a id="nursery"></a>
Minnesota keeps germination flats at 75–85°F until emergence, then the growing medium near 70°F with bright overhead light.[^umn-tomatillo]

<a id="harden"></a>
Increase outdoor sun exposure gradually with wind protection; bring plants inside when nights fall below 55°F.[^umn-tomatillo]

<a id="spacing"></a>
Allow ground-cherry plants 18–24 inches in all directions.[^umn-tomatillo]

<a id="depth"></a>
Set the plant base level with the soil surface; do not apply tomato-style stem burial.[^psu-ground-cherry]

Monitor medium moisture during heating and do not let it dry out. Pot on before roots become constrained; exact potting volume and nursery feeding need medium/product instructions. Plan outdoor placement only after frost danger passes and soil warms. Make a hole fitting the rootball, remove the nursery container, place at the supported level, settle soil and water. Choose a sunny site; the supplier specifies full sun.

Check survival and new growth, then follow [care](care-for-ground-cherry.md). Stalled or collapsed seedlings need a moisture, temperature and root-condition check rather than automatic fertilizer. This is not a complete commercial propagation schedule: light intensity, nursery nutrition, exact pot sizes and local planting dates remain inputs. [Evidence boundaries](../sources/ground-cherry-research.md).


[^rareseeds-aunt-molly]: [Baker Creek / RareSeeds — Aunt Molly’s ground cherry, GR132](https://www.rareseeds.com/ground-cherry-aunt-molly-s).
[^umn-tomatillo]: [Jill MacKenzie — Growing tomatillos and ground cherries in home gardens, Minnesota Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries).
[^psu-ground-cherry]: [Penn State Extension — Growing Ground Cherries, updated 12 August 2026](https://extension.psu.edu/growing-ground-cherries).
