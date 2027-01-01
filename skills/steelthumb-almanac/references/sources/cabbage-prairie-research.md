---
type: Source
title: Prairie cabbage source comparison
description: USask route scope, direct-sowing disagreement and linked nursery differences.
status: draft
sources:
- id: usask-cabbage
  title: University of Saskatchewan — Cabbage, undated gardening guide
  resource: https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/cabbage.php
- id: usask-transplants-2018
  title: University of Saskatchewan — Growing your own transplants, 2 February 2018
  resource: https://gardening.usask.ca/articles-and-lists/articles-how-to/growing-your-own-transplants.php
- id: usask-hardening-2018
  title: University of Saskatchewan — Hardening off seedlings, 7 February 2018
  resource: https://gardening.usask.ca/articles-and-lists/articles-how-to/hardening-off-seedlings.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: direct-seed
    kind: descriptive
    statement: USask’s cabbage page permits prairie direct sowing in its opening tips and Timing section
      but calls transplants necessary in its outdoor introduction.
    applicability:
      conditions: Internal page disagreement; no direct-sown route or national recommendation inferred.
    evidence:
    - source_id: usask-cabbage
      relation: supports
      locator: Opening tips; Growing outdoors introduction; Timing
---

# Prairie cabbage source comparison

Inspected original HTML on 2027-01-01: the undated USask cabbage page and its linked general transplant and hardening articles, dated 2 and 7 February 2018. The [sowing](../procedures/sow-cabbage-prairies.md), [transplanting](../procedures/transplant-cabbage-prairies.md) and [harvest](../procedures/harvest-cabbage-prairies.md) tasks form a partial prairie sequence. General watering/handling is explicitly combined with cabbage-specific guidance; no trial of the combination is asserted.

<a id="direct-seed"></a>
USask’s cabbage page permits prairie direct sowing in its opening tips and Timing section but calls transplants necessary in its outdoor introduction.[^usask-cabbage]

The new sequence uses transplants, without declaring direct sowing impossible. Obtain local cultivar-season evidence before adding a direct-sown branch. Far-north and Ontario conditions require separate research.

The crop page says to begin outdoor hardening at least three days before planting; the dedicated article describes a weather-dependent seven-to-ten-day transition, beginning with one sheltered outdoor hour and adding an hour daily. These statements differ in scope and do not establish that three days always completes acclimatization. The general article’s frost-free endpoint is not silently substituted for cabbage’s cold-tolerant timing.[^usask-hardening-2018]

The crop page describes twice-weekly 20-20-20 feeding after true leaves, following label directions; the general transplant article describes weekly quarter-to-half label strength. Resolve medium charge and actual seedling-product instructions before adopting either schedule. The general page also has inconsistent temperature-unit text; those settings were not imported.[^usask-transplants-2018]

USask broadly discourages cabbage containers and alternative systems. That does not erase the separately scoped RHS compact-summer pot branch. Its historical cultivar list derives from 1989–2016 trials and is explicitly called outdated; neither that list nor the linked North Dakota list is adopted as a current seed recommendation. Nutrition/health, etymology, preservation and storage assertions on the page were not adopted.

Next inspect current cultivar packets, local nursery nutrition and hardening completion, field nutrition/irrigation and pest-exclusion details. Original summaries are MIT; external text and images retain their rights. No images redistributed, independent review or household outcome asserted.


[^usask-cabbage]: [University of Saskatchewan — Cabbage, undated gardening guide](https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/cabbage.php).

[^usask-transplants-2018]: [University of Saskatchewan — Growing your own transplants, 2 February 2018](https://gardening.usask.ca/articles-and-lists/articles-how-to/growing-your-own-transplants.php).

[^usask-hardening-2018]: [University of Saskatchewan — Hardening off seedlings, 7 February 2018](https://gardening.usask.ca/articles-and-lists/articles-how-to/hardening-off-seedlings.php).
