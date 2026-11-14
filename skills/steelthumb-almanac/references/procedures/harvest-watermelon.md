---
type: Procedure
title: Recognize and harvest ripe watermelon
description: Combine cultivar-sensitive cues and remove the fruit with retained stalk.
status: draft
sources:
- id: umn-melon-harvest
  title: Natalie Hoidal — Harvesting and storing melons, squash and pumpkins, UMN Extension, reviewed
    2026
  resource: https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/harvesting-and-storing-melons-squash-and-pumpkins
- id: isu-watermelon
  title: Aaron Steil — Growing Watermelon in the Home Garden, Iowa State Extension, reviewed July 2024
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-watermelon-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: vine-ripening
    kind: descriptive
    statement: Watermelons do not ripen after harvest or detach at full slip.
    applicability:
      conditions: Mature sweet-fruit harvest; do not import cantaloupe slip cues.
    evidence:
    - source_id: umn-melon-harvest
      relation: supports
      locator: Watermelons
  - id: cues
    kind: recommendation
    statement: Look for a cream-to-yellow ground spot and a duller rind; cultivar affects how visible
      these changes are.
    applicability:
      conditions: Use several cues for the named cultivar.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: Harvest & Storage
  - id: tendril
    kind: descriptive
    statement: A brown tendril can precede ripeness in some cultivars, and tapping sounds are difficult
      to interpret.
    applicability:
      conditions: Neither sign alone establishes ripeness.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: Harvest & Storage
  - id: stalk
    kind: recommendation
    statement: Leave about 2 inches of stalk attached when harvesting.
    applicability:
      conditions: Harvested watermelon fruit.
    evidence:
    - source_id: isu-watermelon
      relation: supports
      locator: Harvest & Storage
    quantity:
      property: retained_stalk_length
      unit: in
      value: 2
      basis: Source harvest instruction.
  relations:
  - predicate: applies_to
    target: /crops/watermelon.md
---

# Recognize and harvest ripe watermelon

Identify the named [watermelon](../crops/watermelon.md) and its supplier's maturity description. Have clean cutting tools and a stable collection surface available.

<a id="vine-ripening"></a>
Watermelons do not ripen after harvest or detach at full slip.[^umn-melon-harvest]

<a id="cues"></a>
Look for a cream-to-yellow ground spot and a duller rind; cultivar affects how visible these changes are.[^isu-watermelon]

<a id="tendril"></a>
A brown tendril can precede ripeness in some cultivars, and tapping sounds are difficult to interpret.[^isu-watermelon]

<a id="stalk"></a>
Leave about 2 inches of stalk attached when harvesting.[^isu-watermelon]

Editorial physical sequence: inspect the resting surface and rind, compare the nearest tendril and cultivar description, and leave uncertain fruit attached for reassessment. Once ready, support the fruit and cut its stalk to retain the stated length. Do not pull it as though it were a slipping muskmelon. Handle gently and record the cues alongside the fruit's condition when cut for use. This observation can refine the next picking decision for that cultivar; no individual observation establishes a universal rule.

The Minnesota source lists tapping among signs; Iowa explicitly warns of interpretation difficulty. This procedure retains that qualification. Storage duration, cut-fruit handling, nutrition and preservation require their own evidence and are not supplied here. [Care](care-watermelon.md) · [Sources](../sources/watermelon-research.md).


[^umn-melon-harvest]: [Natalie Hoidal — Harvesting and storing melons, squash and pumpkins, UMN Extension, reviewed 2026](https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/harvesting-and-storing-melons-squash-and-pumpkins).
[^isu-watermelon]: [Aaron Steil — Growing Watermelon in the Home Garden, Iowa State Extension, reviewed July 2024](https://yardandgarden.extension.iastate.edu/how-to/growing-watermelon-home-garden).
