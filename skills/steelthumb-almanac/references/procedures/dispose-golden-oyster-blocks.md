---
type: Procedure
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: isc-no-compost
    kind: recommendation
    statement: The Invasive Species Centre advises against composting used golden-oyster
      kits or dumping them outdoors.
    applicability:
      conditions: Canadian Invasive Species Centre guidance for used golden-oyster
        kits; not a worldwide statutory prohibition.
    evidence:
    - source_id: isc-canada
      relation: supports
      locator: Management, second paragraph
  - id: isc-reported-disposal
    kind: descriptive
    statement: The Centre recommends sealing used kits in plastic bags, leaving them
      in the sun, and putting them in the garbage.
    applicability:
      conditions: Description of Canadian management advice; no validated solarization
        time, temperature or viability endpoint provided.
    evidence:
    - source_id: isc-canada
      relation: supports
      locator: Management, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/golden-oyster.md
title: Arrange disposal of golden oyster kits
description: Canadian advice and local waste handoff, with unvalidated sunlight and
  crushing claims kept separate.
sources:
- id: isc-canada
  title: Golden Oyster Mushroom Invasive Profile — Invasive Species Centre
  resource: https://www.invasivespeciescentre.ca/golden-oyster-mushroom/
---

# Arrange disposal of golden oyster kits

Use this task to arrange disposal of an existing [golden-oyster](../crops/golden-oyster.md) kit in the Canadian context of the Invasive Species Centre's advice. For other locations, obtain instructions from the local invasive-species and waste service. This page does not establish a worldwide disposal law or a treatment proven to kill every remaining culture.

## Arrange the destination before handling

Confirm the kit label, local waste acceptance and the receiving service's packaging requirements. If ordinary waste will not accept it, request an approved route before opening or processing the block. Record the advice and final destination; these are editorial operational steps.

<a id="isc-no-compost"></a>
The Invasive Species Centre advises against composting used golden-oyster kits or dumping them outdoors.[^isc-canada]

<a id="isc-reported-disposal"></a>
The Centre recommends sealing used kits in plastic bags, leaving them in the sun, and putting them in the garbage.[^isc-canada]

The page supplies no sun-exposure duration, internal block temperature, loading geometry or viability test. Therefore sunlight exposure cannot be recorded as confirmed sterilization. Confirm a complete local disposal method; keep the material contained according to that service's instructions rather than treating uncertain heating as permission to spread it outdoors.

Field & Forest separately suggests pulverizing post-fruiting blocks, but its blog supplies no particle-size or viability test. That suggestion is not merged with solarization into an equivalent treatment or recommended here as a validated kill step. See the [source comparison](../sources/golden-oyster-research.md).

## Close the record

Record the actual packaging and accepted destination, plus any damage or deviation from the agreed method. If containment fails or the service rejects the package, refer the situation back to that service for next steps; no improvised heat, chemical or crushing dose is supplied. This task ends with accepted handling, not a claim that residual mycelium was experimentally shown to be dead.

[^isc-canada]: [Golden Oyster Mushroom Invasive Profile — Invasive Species Centre](https://www.invasivespeciescentre.ca/golden-oyster-mushroom/).
