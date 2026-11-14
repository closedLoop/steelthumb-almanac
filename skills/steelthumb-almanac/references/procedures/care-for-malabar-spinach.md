---
type: Procedure
title: Care for Malabar spinach
description: Support, moisture checks and investigation of slow growth or flowering.
status: draft
sources:
- id: wisconsin-malabar
  title: Susan Mahr — Malabar spinach, Basella alba; Wisconsin Extension
  resource: https://hort.extension.wisc.edu/articles/malabar-spinach-basella-alba/
- id: guam-malabar
  title: Johnny, Tuquero and Acosta — Malabar Spinach, University of Guam FS 14-21 (2021)
  resource: https://www.uog.edu/_resources/files/extension/publications/Malabar_Spinach_30_12_21.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow in full sun with fertile, moist, well-drained soil and a sturdy trellis; maintain
      consistent soil moisture.
    applicability:
      conditions: Wisconsin vegetable-growing guidance; soil-grown climbing crop.
    evidence:
    - source_id: wisconsin-malabar
      relation: supports
      locator: Paragraph beginning Grow Malabar spinach in full sun
  - id: cool-nights
    kind: descriptive
    statement: Wisconsin Extension reports little growth when night temperatures remain below 60°F.
    applicability:
      conditions: Repeated cool nights in Wisconsin summer growing; not a lethal threshold.
    evidence:
    - source_id: wisconsin-malabar
      relation: supports
      locator: Transplant paragraph
    quantity:
      property: night_temperature_threshold
      unit: degF
      value: 60
      basis: Little growth below this night-temperature threshold; not a daytime optimum.
  - id: flowering
    kind: descriptive
    statement: Dry conditions or short days can stimulate flowering; Wisconsin Extension associates flowering
      with bitter leaves.
    applicability:
      conditions: Candidate explanations in the Wisconsin account; not a definitive diagnosis.
    evidence:
    - source_id: wisconsin-malabar
      relation: supports
      locator: Flowering and edible-leaf paragraphs
  - id: rain
    kind: recommendation
    statement: Guam Extension advises reducing or stopping irrigation during heavy rain and avoiding saturated
      soil.
    applicability:
      conditions: Guam soil-grown crop; adjust to actual moisture and drainage.
    evidence:
    - source_id: guam-malabar
      relation: supports
      locator: Page 2, Irrigation
  - id: spread
    kind: recommendation
    statement: Guam Extension recommends removing fruits from the growing area to limit unwanted seedlings.
    applicability:
      conditions: Containment guidance from an extension synthesis; not an independently tested control.
    evidence:
    - source_id: guam-malabar
      relation: supports
      locator: Page 2, Pruning; attributed there to Espiritu 2021
  relations:
  - predicate: applies_to
    target: /crops/malabar-spinach.md
---

# Care for Malabar spinach

## Set up and maintain

Start with established [seed-grown plants](sow-malabar-spinach.md), access to irrigation and an anchored climbing support. Inspect soil moisture and drainage as weather changes. The following combines Wisconsin site guidance with an explicitly labeled Guam rain-response branch; it is an editorial combination, not a trialled package.

<a id="site"></a>
Grow in full sun with fertile, moist, well-drained soil and a sturdy trellis; maintain consistent soil moisture.[^wisconsin-malabar]

<a id="cool-nights"></a>
Wisconsin Extension reports little growth when night temperatures remain below 60°F.[^wisconsin-malabar]

<a id="flowering"></a>
Dry conditions or short days can stimulate flowering; Wisconsin Extension associates flowering with bitter leaves.[^wisconsin-malabar]

<a id="rain"></a>
Guam Extension advises reducing or stopping irrigation during heavy rain and avoiding saturated soil.[^guam-malabar]

<a id="spread"></a>
Guam Extension recommends removing fruits from the growing area to limit unwanted seedlings.[^guam-malabar]

## Investigate and follow up

For slow extension growth, distinguish plants with healthy leaves during cool nights from plants wilting in wet or dry soil. Record night temperatures and soil condition. If cool nights fit the source description, reassess the planting season rather than adding fertilizer solely to force growth; observe new growth as nights warm. Persistent decline despite suitable warmth and moisture needs local crop diagnosis.

If flowers appear, record recent dry spells and season/day length. Restore consistent moisture where dry, without saturating the bed; short-day flowering may remain. Observe subsequent flowers and leaf quality rather than promising reversal of an existing stalk. Leaf spots or unexplained wilt are not diagnosed by this page: seek local extension identification before treatment.

Use [leaf picking](harvest-malabar-spinach.md) for the supported branching action. No universal fertilizer dose is adopted. Before amending, obtain soil/medium results and applicable local crop advice; final pot and soilless nutrient programmes need separate evidence. Record changes and subsequent growth in the garden’s own records. [Crop](../crops/malabar-spinach.md).


[^wisconsin-malabar]: [Susan Mahr — Malabar spinach, Basella alba; Wisconsin Extension](https://hort.extension.wisc.edu/articles/malabar-spinach-basella-alba/).
[^guam-malabar]: [Johnny, Tuquero and Acosta — Malabar Spinach, University of Guam FS 14-21 (2021)](https://www.uog.edu/_resources/files/extension/publications/Malabar_Spinach_30_12_21.pdf).
