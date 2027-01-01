---
type: Procedure
title: Observe and harvest outdoor lion’s mane
description: A bounded natural-flush observation and harvest task; irrigation and
  forcing remain unresolved.
status: draft
sources:
- id: cornell-totem-method
  title: Cornell University Plant Science — Totem Method for Cultivating Oyster &
    Lion’s Mane Mushrooms; undated
  resource: https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/d/958/files/2016/10/Totems-1v9q8nl.pdf
- id: johnnys-lions-mane-spawn
  title: Johnny’s Selected Seeds — Growing Lion’s Mane Mushrooms from Sawdust Spawn;
    revised 2024-02-27
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw80041e3f/assets/information/8824-lions-mane-sawdust-spawn-tech-sheet.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a shaded, wind-sheltered, level fruiting site.
    applicability:
      conditions: Cultivated lion’s mane outdoor log/totem harvest; supplier-confirmed
        culture and mushroom identification required.
    evidence:
    - source_id: cornell-totem-method
      relation: supports
      locator: PDF p.2, Procedure step 5
  - id: daily
    kind: recommendation
    statement: Check mushrooms daily near maturity.
    applicability:
      conditions: Cultivated lion’s mane outdoor log/totem harvest; supplier-confirmed
        culture and mushroom identification required.
    evidence:
    - source_id: johnnys-lions-mane-spawn
      relation: supports
      locator: PDF p.2, Harvest
  - id: ready
    kind: recommendation
    statement: Harvest before yellowing, with teeth ¼–½ inch long.
    applicability:
      conditions: Cultivated lion’s mane outdoor log/totem harvest; supplier-confirmed
        culture and mushroom identification required.
    evidence:
    - source_id: johnnys-lions-mane-spawn
      relation: supports
      locator: PDF p.2, Harvest
    quantity:
      property: tooth_length_at_harvest
      unit: inch
      min: 0.25
      max: 0.5
      basis: Individual teeth; maturity cue, not a species identification test.
  - id: remove
    kind: recommendation
    statement: Twist or cut the fruiting body at its base.
    applicability:
      conditions: Cultivated lion’s mane outdoor log/totem harvest; supplier-confirmed
        culture and mushroom identification required.
    evidence:
    - source_id: johnnys-lions-mane-spawn
      relation: supports
      locator: PDF p.2, Harvest
  - id: mold
    kind: recommendation
    statement: Do not eat moldy mushrooms.
    applicability:
      conditions: Cultivated lion’s mane outdoor log/totem harvest; supplier-confirmed
        culture and mushroom identification required.
    evidence:
    - source_id: johnnys-lions-mane-spawn
      relation: supports
      locator: PDF p.2, Pests & Disease
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
---

# Observe and harvest outdoor lion’s mane

Use this task once mushrooms develop on an established, labeled cultivated [lion’s mane](../crops/lions-mane.md) log or totem. Retain culture, wood, inoculation date and method. Have a collection container, ruler, and a clean cutting tool if cutting. Confirm [mushroom identity](inoculate-lions-mane-totems.md#identity-check) before collecting food; these maturity cues are not an identification key.

This is an editorial combination of Cornell site advice and Johnny’s harvest guidance, not a trial of the combined route. For a new totem, start with [inoculation and colonization assessment](inoculate-lions-mane-totems.md). Keep its supplier-specific cover-removal cue; this task does not replace incubation instructions.

## Observe the site and crop

<a id="site"></a>
Use a shaded, wind-sheltered, level fruiting site.[^cornell-totem-method] Cornell highlights winter exposure under deciduous trees; select the location before assembly because stacks are difficult to relocate.

Editorial checks: record shade changes, wind exposure, rainfall, visible drying, stability and first pinning. Recheck the site if fruiting stalls. These observations help a supplier investigate; they do not diagnose moisture deficiency or establish a watering dose. Secure an unstable stack before working near it.

<a id="daily"></a>
Check mushrooms daily near maturity.[^johnnys-lions-mane-spawn]

## Collect a natural flush

<a id="ready"></a>
Harvest before yellowing, with teeth ¼–½ inch long.[^johnnys-lions-mane-spawn]

<a id="remove"></a>
Twist or cut the fruiting body at its base.[^johnnys-lions-mane-spawn]

<a id="mold"></a>
Do not eat moldy mushrooms.[^johnnys-lions-mane-spawn]

If identity or condition is uncertain, withhold that specimen from food and seek qualified identification. Yellowing alone is not a contaminant diagnosis. Record date, appearance, collected mass and rejected specimens separately; continue with [fresh refrigeration and preparation](store-lions-mane.md). No shelf-life or cooking process is supplied here.

## Follow-up and limits

Continue observation after harvest. There is no promised flush interval or yield. Cornell rejects soaking as a forcing method for these totems; Johnny’s allows an attempt in its log-fruiting section.[^cornell-totem-method][^johnnys-lions-mane-spawn] The systems and cultures are not shown equivalent. No forced-fruiting schedule is selected here.

Obtain culture-specific local moisture, winter and repeat-flush guidance before extending this into a full production plan. Indoor kit misting and rehydration are not calibrated outdoor-log instructions. [Evidence distinctions and remaining work](../sources/lions-mane-outdoor-harvest-research.md).


[^cornell-totem-method]: [Cornell University Plant Science — Totem Method for Cultivating Oyster & Lion’s Mane Mushrooms; undated](https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/d/958/files/2016/10/Totems-1v9q8nl.pdf).

[^johnnys-lions-mane-spawn]: [Johnny’s Selected Seeds — Growing Lion’s Mane Mushrooms from Sawdust Spawn; revised 2024-02-27](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw80041e3f/assets/information/8824-lions-mane-sawdust-spawn-tech-sheet.pdf).
