---
type: GrowingSystem
title: 'Maine rice paddies: published farm example'
description: Gravity-fed paddy arrangement and limits of transferring a farm account.
status: draft
sources:
- id: rooney-maine2016
  title: Ben Rooney — Lowland Integrated Rice Production in Maine, MOFGA, Summer 2016
  resource: https://www.mofga.org/resources/rice/lowland-integrated-rice-production-in-maine/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-layout
    kind: descriptive
    statement: Wild Folks Farm reported gravity-fed water from an uphill pond through paddies to a creek,
      with controllable inflows and outflows.
    applicability:
      conditions: Ben Rooney’s published Wild Folks Farm account, Benton, Maine, Summer 2016. Describes
        that farm; not a replicated general recommendation, wetland-conversion instruction or validated
        food-safety system.
    evidence:
    - source_id: rooney-maine2016
      relation: supports
      locator: Opening paragraph; Site Design
  - id: spacing
    kind: descriptive
    statement: Rooney reported transplant spacing of 12 inches in each direction.
    applicability:
      conditions: Ben Rooney’s published Wild Folks Farm account, Benton, Maine, Summer 2016. Describes
        that farm; not a replicated general recommendation, wetland-conversion instruction or validated
        food-safety system.
    evidence:
    - source_id: rooney-maine2016
      relation: supports
      locator: Managing Water in Paddies, September harvest paragraph
    quantity:
      property: transplant_spacing
      unit: in
      value: 12
      basis: Reported square spacing in the Maine farm account, not a controlled comparison of spacing.
  - id: cut
    kind: descriptive
    statement: The farm reported harvesting rice with a sickle or scythe.
    applicability:
      conditions: Ben Rooney’s published Wild Folks Farm account, Benton, Maine, Summer 2016. Describes
        that farm; not a replicated general recommendation, wetland-conversion instruction or validated
        food-safety system.
    evidence:
    - source_id: rooney-maine2016
      relation: supports
      locator: Managing Water in Paddies, September harvest paragraph
---

# Maine rice paddies: published farm example

<a id="water-layout"></a>
Wild Folks Farm reported gravity-fed water from an uphill pond through paddies to a creek, with controllable inflows and outflows.[^rooney-maine2016]

<a id="spacing"></a>
Rooney reported transplant spacing of 12 inches in each direction.[^rooney-maine2016]

<a id="cut"></a>
The farm reported harvesting rice with a sickle or scythe.[^rooney-maine2016]

Use this as an evidence-backed system example, not an excavation or operating plan. Water supply, outflow, soil, slope, field access and crop choice need site-specific design. The published example includes ducks and azolla, but their incorporation is not prescribed here: animal access, food hygiene, ecological effects and regional requirements need separate evidence.

A trial should record water availability and establishment outcome rather than inherit an unmeasured claim about methane, fertility or yield. [Establishment evidence](../guides/lowland-rice-maine-establishment.md) retains failures from the same farm’s later work. [Crop](../crops/lowland-rice.md) · [Sources](../sources/lowland-rice-research.md).


[^rooney-maine2016]: [Ben Rooney — Lowland Integrated Rice Production in Maine, MOFGA, Summer 2016](https://www.mofga.org/resources/rice/lowland-integrated-rice-production-in-maine/).
