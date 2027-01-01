---
type: Procedure
title: Cook whole teff on the stovetop
description: Separate OSU basic-grain and cooked-cereal branches, with sticking checks and a cooling
  route.
status: draft
sources:
- id: osu-stovetop-teff
  title: Oregon State University Extension / Food Hero — Stovetop Teff, March 2022; inspected 31
    December 2026
  resource: https://extension.oregonstate.edu/imported-publication/stovetop-teff
- id: foodhero-grains2022
  title: Oregon State University / Food Hero — Cook Whole Grains on the Stovetop, ©2022, two-page
    sheet
  resource: https://foodhero.org/sites/foodhero-prod/files/documents/GrainsInfoSheet_100622.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rinse
    kind: recommendation
    statement: Rinse the measured teff before cooking.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: 'Ingredients: teff, rinsed'
  - id: plain-water
    kind: recommendation
    statement: For the basic method, measure 1½ cups water for 1 cup teff.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: Ingredients
    quantity:
      property: water_to_grain_volume_ratio
      unit: ratio
      value: 1.5
      basis: Water volume divided by dry grain volume; not a mass ratio.
  - id: plain-boil
    kind: recommendation
    statement: Boil the water, add teff, then bring it back to a boil.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: Directions 2
  - id: plain-simmer
    kind: recommendation
    statement: Lower the heat, cover and simmer for 8–10 minutes.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: Directions 3
    quantity:
      property: covered_simmer_duration
      unit: min
      min: 8
      max: 10
      basis: Basic method after return to boil; separate from covered rest.
  - id: plain-rest
    kind: recommendation
    statement: Remove from heat, fluff with a fork, cover again and rest for 5 minutes.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: Directions 4
    quantity:
      property: off_heat_covered_rest
      unit: min
      value: 5
      basis: Basic method after simmering, not part of simmer duration.
  - id: cereal-water
    kind: recommendation
    statement: For cooked cereal, use 3 cups water for 1 cup teff.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: 'Notes: cooked cereal; original grain quantity in Ingredients'
    quantity:
      property: water_to_grain_volume_ratio
      unit: ratio
      value: 3
      basis: Cooked-cereal branch; water volume divided by dry grain volume.
  - id: cereal-simmer
    kind: recommendation
    statement: Cook the cereal on low, stirring occasionally, until the water is absorbed and the
      mixture thickens, about 20–30 minutes.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: 'Notes: cooked cereal'
    quantity:
      property: cereal_low_heat_duration
      unit: min
      min: 20
      max: 30
      basis: Approximate cereal cooking duration; absorption and thickening remain the stated cues.
  - id: cereal-adjust
    kind: recommendation
    statement: Add more water if needed to reach the cereal texture you want.
    applicability:
      conditions: Whole edible teff grain in a household saucepan; OSU Food Hero directions, not
        flour, injera fermentation or a cultivar-specific cooking trial.
    evidence:
    - source_id: osu-stovetop-teff
      relation: supports
      locator: 'Notes: cooked cereal'
  - id: sticking
    kind: recommendation
    statement: For grain sticking to the pot, turn off the heat, add a little water, cover and wait
      for absorption to loosen it.
    applicability:
      conditions: General Food Hero whole-grain cooking advice applied to household teff; not a remedy
        for burned, contaminated or spoiled food.
    evidence:
    - source_id: foodhero-grains2022
      relation: supports
      locator: PDF p. 2, Whole-Grain Cooking Tips, second bullet
  relations:
  - predicate: applies_to
    target: /crops/teff.md
---

# Cook whole teff on the stovetop

Choose plain cooked grain or a softer cereal before measuring water. This procedure follows OSU Food Hero’s two branches for [teff](../crops/teff.md). It does not turn freshly threshed material into verified food grain: identity, cleaning and food suitability must already be resolved. Use edible whole grain, not treated planting seed, forage material or flour.

Have a large saucepan with lid, matching volume measures, spoon, fork, timer, clean water and a strainer that retains the grain. Package-specific directions and equipment limits need checking before starting. No pan capacity, altitude correction or mass conversion is supplied here. Handwashing and clean equipment precede preparation; these are household handling prerequisites.

<a id="rinse"></a>
Rinse the measured teff before cooking.[^osu-stovetop-teff]

Rinsing is a preparation step, not a validation of a questionable lot. Keep the measured cooking water distinct from rinse water; no extra soak or toasting stage is added to this selected route.

## Basic cooked grain

<a id="plain-water"></a>
For the basic method, measure 1½ cups water for 1 cup teff.[^osu-stovetop-teff]

<a id="plain-boil"></a>
Boil the water, add teff, then bring it back to a boil.[^osu-stovetop-teff]

<a id="plain-simmer"></a>
Lower the heat, cover and simmer for 8–10 minutes.[^osu-stovetop-teff]

<a id="plain-rest"></a>
Remove from heat, fluff with a fork, cover again and rest for 5 minutes.[^osu-stovetop-teff]

Serve or use promptly after the rest. The source’s headline cook time is not an additional timed stage. These directions do not promise completely separate rice-like kernels or a fixed cooked yield.

## Cooked-cereal alternative

<a id="cereal-water"></a>
For cooked cereal, use 3 cups water for 1 cup teff.[^osu-stovetop-teff]

Use the recipe’s water-to-boil and grain-addition sequence above, then follow this alternative low-heat stage instead of the basic simmer/rest schedule. The cereal note does not specify a lid position; no tested lid-dependent result is claimed.

<a id="cereal-simmer"></a>
Cook the cereal on low, stirring occasionally, until the water is absorbed and the mixture thickens, about 20–30 minutes.[^osu-stovetop-teff]

<a id="cereal-adjust"></a>
Add more water if needed to reach the cereal texture you want.[^osu-stovetop-teff]

Record the starting quantity and any additions if you want to repeat the texture. The source supplies no correction increment; inspect absorption and consistency, rather than treating elapsed minutes alone as the finish cue. This plain cereal is not presented as a regional Ethiopian or Eritrean recipe.

## When the result differs

<a id="sticking"></a>
For grain sticking to the pot, turn off the heat, add a little water, cover and wait for absorption to loosen it.[^foodhero-grains2022]

Editorial checks: confirm which branch, volumes and heat setting were used. Observe whether the added water loosens the grain before scraping or escalating heat. If food scorches or equipment overheats, stop heating; the loosening advice is not a method for rescuing burned food. For persistent hard grain, consult the grain supplier or extension service about the lot, altitude and equipment before improvising a larger batch. Record the result and adjustments; no successful kitchen trial is claimed here.

## Serve or cool

For food that will not be eaten promptly, follow [prompt cooling and monitored refrigeration](cool-cooked-food-leftovers.md). That linked task includes hot-exposure limits and failure handling. It does not establish a teff-specific keeping period. Do not borrow a dry-grain storage period for cooked cereal.

See [cooking source comparisons](../sources/teff-cooking-research.md) for the different Utah and Oldways methods. Grain drying/storage, flour milling, fermentation, injera and attributed regional dishes remain separate research tasks.


[^osu-stovetop-teff]: [Oregon State University Extension / Food Hero — Stovetop Teff, March 2022; inspected 31 December 2026](https://extension.oregonstate.edu/imported-publication/stovetop-teff).

[^foodhero-grains2022]: [Oregon State University / Food Hero — Cook Whole Grains on the Stovetop, ©2022, two-page sheet](https://foodhero.org/sites/foodhero-prod/files/documents/GrainsInfoSheet_100622.pdf).
