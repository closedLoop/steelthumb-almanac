---
type: Procedure
title: 'Harvest & Juice Culinary Barleygrass (Pre-Jointing Cut & Hordein Warning)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/barleygrass-culinary.md
  claims:
    - id: harv-barleygrass-pre-jointing-window
      kind: recommendation
      statement: >-
        Harvest barleygrass strictly at 7-15 days post-sowing (typically 8-10
        days indoors at 15-20 cm / 6-8+ inches height) BEFORE stem elongation
        and jointing nodes emerge, capturing peak blade flavones (saponarin/
        lutonarin) and chlorophylls while culms stay tender.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 7
        max: 15
        unit: days
      evidence:
        - source_id: pmc13304514_rzeski
          relation: supports
          note: Identifies 7-15 day pre-jointing barley leaf peak for saponarin/lutonarin (2-8 mg/g DW) and chlorophyll (3-8 mg/g DW).
        - source_id: mumms_barley_hull
          relation: supports
          note: Recommends 8-10 day cut on hull-on barley grass trays.
        - source_id: sproutpeople_barley
          relation: supports
          note: Harvests 6+ inches (4-12 in range) around Days 6-10 before blades turn woody.
    - id: harv-barleygrass-clean-cut-blend
      kind: recommendation
      statement: >-
        Verify dense mats are free of Fusarium or musty 3-Octanone odors first,
        then slice clean crisp blades ~1 cm (3/8-1/2 inch) strictly above
        attached barley hulls and grain kernels; masticate fresh via cold auger
        juicer either straight or blended ~4:1 wheatgrass:barleygrass to soften
        earthy bitterness.
      confidence: high
      quantity:
        property: cut_height_above_grains_cm
        value: 1.0
        unit: cm
      evidence:
        - source_id: sproutpeople_barley
          relation: supports
          note: Cuts cleanly above seeds/roots for fresh auger juicing and recommends blending 4:1 wheatgrass:barleygrass.
        - source_id: mumms_barley_hull
          relation: supports
          note: Notes pure barleygrass tastes earthier and less sweet than wheatgrass.
        - source_id: pmc12312696_kong
          relation: supports
          note: Documents Fusarium proliferation and off-odor 3-Octanone risk requiring strict pre-cut spoilage checks.
    - id: harv-barleygrass-celiac-hordein-exclusion
      kind: recommendation
      statement: >-
        Do NOT serve uncertified home barleygrass blades or juice to anyone
        with celiac disease or barley allergy: clinging hulls/kernels, low
        trimming, or early culms risk hordein contamination, and barley carries
        no mandatory US FDA Top 9 allergen warning on mixed foods.
      confidence: high
      evidence:
        - source_id: beyondceliac_barley
          relation: supports
          note: Designates barley grass extremely high risk for celiac disease and notes FDA Top 9 exclusion.
        - source_id: glutenfreewatchdog_goodgreens
          relation: supports
          note: Alerts that cereal sprouts/grass blends with seed material trigger gluten-free testing failures.
        - source_id: pmc11547711_gluten
          relation: supports
          note: Reinforces strict gluten/hordein cross-contact avoidance below 20 ppm in celiac diets.
sources:
  - id: mumms_barley_hull
    title: 'Barley, Hulls On Grass & Sprouting Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/barley-hulls-on'
  - id: sproutpeople_barley
    title: 'Barley Grass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/barley-grass'
  - id: pmc12312696_kong
    title: 'Tracking and Treating Fungal Contamination in Indoor-Growing Barley Sprouts - Kong et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/'
  - id: pmc13304514_rzeski
    title: 'Young Barley (Hordeum vulgare L.) Preparations: Phytochemistry to Clinical Relevance - Rzeski & Rzeska (2026)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/'
  - id: beyondceliac_barley
    title: 'Is Barley Gluten-Free? Hordein & Barley Grass Guidance - Beyond Celiac'
    resource: 'https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/barley/'
  - id: glutenfreewatchdog_goodgreens
    title: 'Sprouted Cereal Kernel Gluten Contamination Alert - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/'
  - id: pmc11547711_gluten
    title: 'Gluten Unraveled: Terminology, Diagnosis and Cross-Contact - PMC (2024)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/'
---

# Harvest & Juice Culinary Barleygrass (Pre-Jointing Cut & Hordein Warning)

This harvest procedure applies to [Culinary Barleygrass](../crops/barleygrass-culinary.md) raised cleanly in indoor trays, distinct from mature grain [Barley](../crops/barley.md), under water-quality and sanitation safeguards in [Microgreen Water & Handling](../guides/microgreen-water-and-handling.md).

## 1. Cut Strictly Pre-Jointing (`7-15 Days`)

<a id="harv-barleygrass-pre-jointing-window"></a>
1. Monitor grass height daily between **Day 7 and Day 15** (`typical indoor juicing cut at 8-10 days`, reaching **`15-20 cm` / `6-8 in`**, broader range `10-30 cm` / `4-12 in`)[^pmc13304514_rzeski][^mumms_barley_hull][^sproutpeople_barley].
2. Gently feel lower sheaths above the hull bed: harvest cleanly **before stiff stem jointing nodes rise upward**—the young pre-jointing barley leaf stage concentrates peak C-glycosyl flavones (**saponarin / lutonarin**) and chlorophylls before tough lignified culms dilute palatability[^pmc13304514_rzeski].

## 2. Clean Inspection Cut & Cold Auger Juicing

<a id="harv-barleygrass-clean-cut-blend"></a>
1. Inspect the grain carpet smell and hull layer right before cutting: if **musty `3-Octanone` off-odors** or pinkish/white/grey *Fusarium*-style mold webbing appears on damp hulls, **discard the entire tray** cleanly[^pmc12312696_kong].
2. Slice upright healthy blades straight across **`~1 cm` (`3/8-1/2 in`) strictly above all barley hulls, sprouted berries, and coir substrate** with a sanitized knife—keep zero husks in harvested greens[^sproutpeople_barley].
3. Rinse cut blades briefly under cold running potable water just prior to juicing, extract slowly through a **cold-masticating auger grass juicer**, and serve immediately (or blend roughly **`4:1` wheatgrass:barleygrass** if pure barleygrass feels overly earthy compared with sweet wheatgrass)[^sproutpeople_barley][^mumms_barley_hull]. Compost single-use spent coir root mats after harvest.

## 3. Mandatory Hordein / Celiac & Labeling Warning

<a id="harv-barleygrass-celiac-hordein-exclusion"></a>
- **Do NOT serve uncertified home barleygrass to people with celiac disease or non-celiac gluten/barley sensitivity:** *Hordeum vulgare* kernels carry **hordein** (gluten), attached sprouted grain husks and incipient jointing tissues cause serious cross-contact risk, and Beyond Celiac classifies barley grass as **extremely high risk** without verified `<20 ppm` batch ELISA certification[^beyondceliac_barley][^glutenfreewatchdog_goodgreens][^pmc11547711_gluten].
- **US Allergen-Labeling Note:** Because barley is **not** among the US FDA Top 9 major allergens, always disclose barleygrass explicitly by crop name on shared bottles, smoothies, or dried powders rather than generic "green blend" wording[^beyondceliac_barley].

## Footnotes

[^mumms_barley_hull]: https://sprouting.com/products/barley-hulls-on
[^sproutpeople_barley]: https://sproutpeople.org/products/barley-grass
[^pmc12312696_kong]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/
[^pmc13304514_rzeski]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/
[^beyondceliac_barley]: https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/barley/
[^glutenfreewatchdog_goodgreens]: https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/
[^pmc11547711_gluten]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/
