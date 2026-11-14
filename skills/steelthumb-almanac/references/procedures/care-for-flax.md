---
type: Procedure
title: Care for seed flax
description: Weed, nutrition and damage checks without assuming a universal irrigation regime.
status: draft
sources:
- id: ndsu-flax
  title: NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)
  resource: https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota
- id: poland-organic-flax
  title: Institute of Natural Fibres and Medicinal Plants — Instrukcja uprawy lnu oleistego w systemie
    ekologicznym, w warunkach niedoboru wody (Poznań, 2022)
  resource: https://iwnirz.pl/storage/files/projekty/krajowe/20221115-len_oleisty_w_warunkach_suszy_instrukcja_dla_rolnik%C3%B3w_2022-sig.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nutrition
    kind: recommendation
    statement: Use soil testing to guide fertilizer application.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Fertilizing Flax, opening sentence
  - id: weeds
    kind: recommendation
    statement: Choose relatively clean ground because flax competes poorly with weeds.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Weed Control, opening paragraph
  - id: heat-canker
    kind: descriptive
    statement: Hot soil surfaces can injure young flax at the stem base; injured seedlings may fall and
      die.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Diseases, heat canker paragraph
  - id: grasshoppers
    kind: descriptive
    statement: Grasshoppers can chew stems below flax bolls, causing the bolls to fall.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Insects — Grasshoppers
  - id: poland-rotation
    kind: recommendation
    statement: The Polish organic guide requires at least six years between flax crops on the same field
      to reduce Fusarium risk.
    applicability:
      conditions: Polish 2022 organic oilseed-flax guidance under water shortage; not a global or container
        recipe.
    evidence:
    - source_id: poland-organic-flax
      relation: supports
      locator: PDF page 3, Uprawa roli; page 5, Ochrona przed chorobami
    quantity:
      property: minimum_flax_rotation_interval
      unit: year
      value: 6
      basis: Minimum return interval in this organic source; not a guaranteed disease-free interval.
  - id: poland-seed-health
    kind: recommendation
    statement: Use certified planting seed free from pathogens, weed seed and other contamination in the
      Polish organic route.
    applicability:
      conditions: Polish 2022 organic oilseed-flax guidance under water shortage; not a global or container
        recipe.
    evidence:
    - source_id: poland-organic-flax
      relation: supports
      locator: PDF page 5, Ochrona przed chorobami
  relations:
  - predicate: applies_to
    target: /crops/flax.md
---

# Care for seed flax

Retain the seed label and [sowing record](sow-flax.md). Inspect emergence, weeds, soil moisture and developing bolls through the season.

<a id="nutrition"></a>
Use soil testing to guide fertilizer application.[^ndsu-flax]

<a id="weeds"></a>
Choose relatively clean ground because flax competes poorly with weeds.[^ndsu-flax]

<a id="heat-canker"></a>
Hot soil surfaces can injure young flax at the stem base; injured seedlings may fall and die.[^ndsu-flax]

<a id="grasshoppers"></a>
Grasshoppers can chew stems below flax bolls, causing the bolls to fall.[^ndsu-flax]

Editorial investigation: distinguish plants cut or injured at soil level from intact plants with wilt, and distinguish dropped bolls from empty bolls still attached. Examine stems and look for insects or feeding marks; the listed symptoms are possible explanations, not unique diagnoses. Record recent heat, soil condition and affected patches. Seek local diagnosis when evidence does not distinguish insect damage, heat injury and root disease. Compare subsequent plants after correcting an identified cause.

Remove competing weeds without damaging the crop; hand-weeding is a disclosed adaptation from field weed-control guidance. Nutrient product/rate and site irrigation amount/frequency remain inputs to resolve. The BBGP sheet's account of no irrigation in its seasonal conditions is not adopted as a general no-water rule. This collection does not prescribe pesticides or promise that additional fertilizer repairs a damaged stand.

[Harvest](harvest-flax.md) · [Crop hub](../crops/flax.md).


[^ndsu-flax]: [NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)](https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota).

## Polish organic prevention

<a id="poland-rotation"></a>
The Polish organic guide requires at least six years between flax crops on the same field to reduce Fusarium risk.[^poland-organic-flax]

<a id="poland-seed-health"></a>
Use certified planting seed free from pathogens, weed seed and other contamination in the Polish organic route.[^poland-organic-flax]

Apply these within the [Polish regional route](../guides/flax-poland.md). A rotation interval and seed certificate support prevention; they do not identify the cause of an already declining crop. Retain seed-lot documentation and field history, and seek a diagnostic assessment where symptoms persist. The six-year interval does not replace other regions' disease-specific advice.

[^poland-organic-flax]: [Institute of Natural Fibres and Medicinal Plants — Instrukcja uprawy lnu oleistego w systemie ekologicznym, w warunkach niedoboru wody (Poznań, 2022)](https://iwnirz.pl/storage/files/projekty/krajowe/20221115-len_oleisty_w_warunkach_suszy_instrukcja_dla_rolnik%C3%B3w_2022-sig.pdf).
