---
type: Procedure
title: Harvest sweet sorghum stalks for processing
description: Cultivar-qualified harvest cues and a physical stalk harvest, ending at processor handoff.
status: draft
sources:
- id: bitzer-fox-agr123
  title: Morris J. Bitzer and Joe D. Fox — Processing Sweet Sorghum for Syrup, AGR-123
  resource: https://publications.ca.uky.edu/sites/publications.ca.uky.edu/files/agr123.pdf
- id: uky-sweet2013
  title: University of Kentucky — Sweet Sorghum for Syrup, April 2013; reviewed by Todd Pfeiffer
  resource: https://publications.ca.uky.edu/sites/publications.ca.uky.edu/files/swsorghum.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: For most varieties, AGR-123 uses mostly soft- to hard-dough seed as a stalk-harvest cue.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-fox-agr123
      relation: supports
      locator: Page 2, When to Harvest
  - id: cultivar-stage
    kind: descriptive
    statement: 'AGR-123 qualifies the cue: Sugar Drip may suit late-milk harvest, while Dale is taken
      nearer hard dough.'
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-fox-agr123
      relation: supports
      locator: Page 2, When to Harvest
  - id: strip
    kind: recommendation
    statement: If removing leaves, strip them while the stalks remain standing.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: uky-sweet2013
      relation: supports
      locator: Page 2, Harvest and storage
  - id: cut
    kind: recommendation
    statement: Cut stalks by hand, then remove seed heads and their peduncles before processing.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-fox-agr123
      relation: supports
      locator: Page 2, How to Harvest
  - id: freeze
    kind: recommendation
    statement: Harvest stalks before freezing temperatures.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-fox-agr123
      relation: supports
      locator: Page 2, paragraph before The Mill and Juice Extraction
  relations:
  - predicate: applies_to
    target: ../crops/sweet-sorghum.md
---

# Harvest sweet sorghum stalks for processing

## Arrange the handoff first

Use identified [sweet sorghum](../crops/sweet-sorghum.md), hand-cutting equipment appropriate to the stalks, and a prepared collection area. Agree on maturity, cleanliness, timing and acceptance with the intended processor before cutting. Harvesting stalks does not itself produce ready-to-eat syrup.

<a id="stage"></a>
For most varieties, AGR-123 uses mostly soft- to hard-dough seed as a stalk-harvest cue.[^bitzer-fox-agr123]

<a id="cultivar-stage"></a>
AGR-123 qualifies the cue: Sugar Drip may suit late-milk harvest, while Dale is taken nearer hard dough.[^bitzer-fox-agr123]

<a id="strip"></a>
If removing leaves, strip them while the stalks remain standing.[^uky-sweet2013]

<a id="cut"></a>
Cut stalks by hand, then remove seed heads and their peduncles before processing.[^bitzer-fox-agr123]

<a id="freeze"></a>
Harvest stalks before freezing temperatures.[^bitzer-fox-agr123]

## Follow-up and processing boundary

Record cultivar, seed stage, stalk condition, cutting time, freeze exposure and processor handoff. If heads were removed early, this seed-stage cue is unavailable; obtain a cultivar-specific alternative and its measurement instructions. It also cannot be assumed to work for a seedless hybrid. The named supplier’s calendar figure is not a substitute for these observations.

Juice extraction equipment, operator protection, food-contact materials, cleaning, juice-holding limits, concentration measurement, heat processing, bottling and storage all require further research. This page supplies no roller adjustment, syrup endpoint, raw-juice consumption advice or shelf-life claim. Frost-damaged or visibly deteriorated stalks need assessment, not a presumption that cooking makes them acceptable. [Establishment and care](establish-sweet-sorghum.md) · [Source notes](../sources/sweet-sorghum-research.md).


[^bitzer-fox-agr123]: [Morris J. Bitzer and Joe D. Fox — Processing Sweet Sorghum for Syrup, AGR-123](https://publications.ca.uky.edu/sites/publications.ca.uky.edu/files/agr123.pdf).
[^uky-sweet2013]: [University of Kentucky — Sweet Sorghum for Syrup, April 2013; reviewed by Todd Pfeiffer](https://publications.ca.uky.edu/sites/publications.ca.uky.edu/files/swsorghum.pdf).

See the [syrup endpoint comparison](../guides/sweet-sorghum-syrup-endpoints.md) for separate Kentucky and ICRISAT processing contexts and remaining measurement requirements.
