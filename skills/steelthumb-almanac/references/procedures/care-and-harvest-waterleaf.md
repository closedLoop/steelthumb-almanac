---
type: Procedure
title: Care for and repeatedly harvest waterleaf
description: Check wilt causes, manage visible pests and pick leaves without assuming a fixed yield.
status: draft
sources:
- id: sg-waterleaf
  title: NParks GardeningSG — Waterleaf, August 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/waterleaf/
- id: sg-repeat-harvest
  title: NParks GardeningSG — Cut and Come Again Harvesting, July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/cut-and-come-again/
- id: prota-waterleaf
  title: Fontem and Schippers — Talinum triangulare, PROTA (2004), Pl@ntUse revision 327574
  resource: https://plantuse.plantnet.org/en/index.php?title=Talinum_triangulare_(PROTA)&oldid=327574
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fertility
    kind: recommendation
    statement: GardeningSG says waterleaf generally needs no fertilizer, with optional monthly high-nitrogen
      feeding to encourage leaves.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Growing
  - id: heat
    kind: recommendation
    statement: For heat-associated wilting, the Singapore guide suggests more frequent watering or moving
      waterleaf into greater shade.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Common problems & solutions
  - id: pests
    kind: recommendation
    statement: For aphids, mealybugs or whiteflies, GardeningSG describes pruning infested parts as short-term
      mechanical control.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Common problems & solutions
  - id: harvest
    kind: descriptive
    statement: The Singapore guide typically starts repeated leaf harvest about two months after sowing,
      with roughly two-week intervals for a crop lasting up to six months.
    applicability:
      conditions: Waterleaf, Talinum fruticosum (syn. T. triangulare), Singapore garden guidance.
    evidence:
    - source_id: sg-waterleaf
      relation: supports
      locator: Harvesting
    quantity:
      property: typical_first_harvest_age
      unit: month
      value: 2
      basis: After sowing in Singapore; repeat interval and crop duration are descriptive, not guarantees.
  - id: clean-cut
    kind: recommendation
    statement: Use clean, sharp tools for repeat harvesting and keep cut leaves away from soil.
    applicability:
      conditions: General NParks repeat-harvest hygiene linked by the waterleaf guide.
    evidence:
    - source_id: sg-repeat-harvest
      relation: supports
      locator: Harvesting tips
  - id: cutting-harvest
    kind: recommendation
    statement: For waterleaf established from cuttings, PROTA recommends harvesting by cutting the new
      side shoots.
    applicability:
      conditions: Talinum triangulare waterleaf in the 2004 PROTA West/Central African production account;
        not a controlled-system or container trial.
    evidence:
    - source_id: prota-waterleaf
      relation: supports
      locator: Harvesting, second paragraph, final sentence
  relations:
  - predicate: applies_to
    target: /crops/waterleaf.md
---

# Care for and repeatedly harvest waterleaf

Retain [stock, sowing and system details](establish-waterleaf.md). Check soil moisture, drainage, weather and foliage regularly. Optional fertilizer needs a product label and rate appropriate to the actual soil; monthly timing alone is not a dose.

<a id="fertility"></a>
GardeningSG says waterleaf generally needs no fertilizer, with optional monthly high-nitrogen feeding to encourage leaves.[^sg-waterleaf]

<a id="heat"></a>
For heat-associated wilting, the Singapore guide suggests more frequent watering or moving waterleaf into greater shade.[^sg-waterleaf]

<a id="pests"></a>
For aphids, mealybugs or whiteflies, GardeningSG describes pruning infested parts as short-term mechanical control.[^sg-waterleaf]

<a id="harvest"></a>
The Singapore guide typically starts repeated leaf harvest about two months after sowing, with roughly two-week intervals for a crop lasting up to six months.[^sg-waterleaf]

<a id="clean-cut"></a>
Use clean, sharp tools for repeat harvesting and keep cut leaves away from soil.[^sg-repeat-harvest]

## Investigate before changing water

Editorial investigation: compare wilt during heat with dry soil against wilt that persists while the root zone is wet. Check whether the pot drains and whether foliage recovers as conditions cool. The source warns of root-rot vulnerability; wilt is not enough to identify a pathogen. Apply the heat response only to a matching heat/moisture problem, not automatically to saturated roots. Persistent collapse needs local plant-health advice.

Inspect suspect foliage for actual insects before pruning. Separate pest colonies and distorted tissue from general wilting. After a limited removal or exposure/moisture adjustment, observe subsequent leaves and recurrence; no claim is made that better growing conditions eliminate all pests. A substantial infestation or unknown damage needs diagnosis rather than a blanket pesticide recommendation.

## Pick and review regrowth

The crop guide permits both younger and older leaves and links repeated harvesting. Editorial physical implementation: snip selected healthy leaves at their stalks, retaining growing stems and enough foliage for continued growth. The Singapore source supplies no crop-specific cut height or maximum removal fraction. Treat the typical calendar as a review point, not permission to strip an unestablished plant. Stop picking if regrowth is weak and investigate conditions.

## Cutting-grown African branch

<a id="cutting-harvest"></a>
For waterleaf established from cuttings, PROTA recommends harvesting by cutting the new side shoots.[^prota-waterleaf]

Apply this material-specific instruction after the cutting has established and produced side shoots. Use the [clean-tool guidance](#clean-cut); the exact cut position, amount to leave and recovery threshold are unresolved. Check new growth before another picking. Do not substitute this branch for the Singapore leaf-picking schedule or infer a sowing-to-harvest interval from PROTA's ambiguous starting event, “planting.” Its general low-cut advice is not selected for this cutting-grown branch.

Record date, foliage removed and later growth before repeating. This task does not harvest roots or supply a commercial whole-plant cutting method. Cooking, storage and comparative yield need their own evidence. [Crop](../crops/waterleaf.md) · [Sources](../sources/waterleaf-research.md).


[^sg-waterleaf]: [NParks GardeningSG — Waterleaf, August 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/waterleaf/).
[^sg-repeat-harvest]: [NParks GardeningSG — Cut and Come Again Harvesting, July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/cut-and-come-again/).

[^prota-waterleaf]: [Fontem and Schippers — Talinum triangulare, PROTA (2004), Pl@ntUse revision 327574](https://plantuse.plantnet.org/en/index.php?title=Talinum_triangulare_(PROTA)&oldid=327574).
