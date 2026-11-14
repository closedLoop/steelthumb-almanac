---
type: Procedure
title: Harvest and blet medlars
description: UK picking followed by monitored ripening, retaining a source conflict about frost timing.
status: draft
sources:
- id: rhs-medlar
  title: RHS Advice Team — How to grow medlars
  resource: https://www.rhs.org.uk/fruit/medlars/grow-your-own
- id: rhs-fruit-harvest
  title: 'RHS Advice Team — Fruit: harvesting'
  resource: https://www.rhs.org.uk/fruit/fruit-trees/harvesting
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: The crop-specific UK guide says to harvest after frost, in dry conditions, when stalks
      detach easily.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Harvesting
  - id: rot
    kind: recommendation
    statement: Remove and dispose of fruit affected by rot during harvest.
    applicability:
      conditions: General RHS fruit-harvest hygiene, applied to medlar; not a test for distinguishing
        every disorder.
    evidence:
    - source_id: rhs-fruit-harvest
      relation: supports
      locator: Problems
  - id: layout
    kind: recommendation
    statement: For bletting, space fruit apart, stalks upward, on trays in cool, dark, frost-free, ventilated
      conditions.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Harvesting
  - id: ripe
    kind: recommendation
    statement: Check regularly for soft, dark-brown, slightly wrinkled fruit with sweet, aromatic flesh,
      then use promptly.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Harvesting
  - id: flesh
    kind: recommendation
    statement: Scoop out the soft flesh, excluding skin and large seeds.
    applicability:
      conditions: RHS UK common-medlar home-garden guidance; nursery tree in ground, not a universal climate
        or cultivar protocol.
    evidence:
    - source_id: rhs-medlar
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/medlar.md
---

# Harvest and blet medlars

Use identified [medlar fruit](../crops/medlar.md), a collection container and trays with room to separate fruit. Plan reachable access. This is ripening guidance for sound fruit, not a preservation treatment or a way to salvage uncertain spoiled fruit.

## Pick and inspect

<a id="pick"></a>
The crop-specific UK guide says to harvest after frost, in dry conditions, when stalks detach easily.[^rhs-medlar]

<a id="rot"></a>
Remove and dispose of fruit affected by rot during harvest.[^rhs-fruit-harvest]

Editorial physical action: support a fruit and gently detach it at the stalk when it releases readily; leave resistant fruit for reassessment rather than tearing branches. The source supplies the detachment cue but no quantified pulling force or specific twisting technique.

**Timing conflict:** the RHS general fruit-harvest page instead says quince and medlar should be picked before the first frosts. This route follows the medlar-specific page; frost severity and cultivar dependence remain unresolved. Obtain local guidance before extending that instruction to hard freezes or a different climate. No frost-duration threshold has been invented. [WSU and MSU regional advice](../guides/medlar-regional-decisions.md#frost) also describes post-frost harvest, but does not resolve that threshold or the disagreement.

## Blet and assess

<a id="layout"></a>
For bletting, space fruit apart, stalks upward, on trays in cool, dark, frost-free, ventilated conditions.[^rhs-medlar]

<a id="ripe"></a>
Check regularly for soft, dark-brown, slightly wrinkled fruit with sweet, aromatic flesh, then use promptly.[^rhs-medlar]

<a id="flesh"></a>
Scoop out the soft flesh, excluding skin and large seeds.[^rhs-medlar]

Bletting readiness is not a guarantee that any brown fruit is sound. Keep ripening fruit distinct from specimens showing uncertain deterioration; do not taste an uncertain specimen to diagnose it. The rot-disposal claim above remains applicable. Seek help if normal softening cannot be distinguished from spoilage; no salt dip or other treatment is prescribed here.

Record harvest condition and date, tray location and subsequent texture/aroma. Use stage cues rather than a promised number of days. No shelf-life duration, storage temperature target, microbial kill step, freezing or canning method is established. [Source inspection and next evidence](../sources/medlar-research.md).


[^rhs-medlar]: [RHS Advice Team — How to grow medlars](https://www.rhs.org.uk/fruit/medlars/grow-your-own).
[^rhs-fruit-harvest]: [RHS Advice Team — Fruit: harvesting](https://www.rhs.org.uk/fruit/fruit-trees/harvesting).
