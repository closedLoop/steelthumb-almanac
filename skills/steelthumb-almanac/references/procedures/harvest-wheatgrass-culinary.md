---
type: Procedure
title: 'Harvest & Juice Culinary Wheatgrass (Pre-Jointing Cut & Gluten Safety)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/wheatgrass-culinary.md
  claims:
    - id: harv-wheatgrass-pre-jointing-cutoff
      kind: recommendation
      statement: >-
        Clip wheatgrass at 6-12 days—typically 15-20 cm (6-8 in) for sweet
        cold-pressed juicing or 7.5-12.5 cm (3-5 in) for fine culinary shoots—
        always strictly BEFORE stem jointing (Feekes 6 / Zadoks 31) when a
        swollen solid node lifts fibrous culms and incipient spikelet tissues
        upward from the crown.
      confidence: high
      quantity:
        property: cut_height_target_cm
        min: 15
        max: 20
        unit: cm
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Recommends juicing harvest at 6+ in (4-12 in window, 6-10 days) while leaves stay juicy and tender.
        - source_id: johnny_shoots_chart
          relation: qualifies
          note: Targets younger 3-5 inch sweet shoots (7-12 days) for culinary shoots while noting juicing due to tough fiber.
        - source_id: purdue_id422
          relation: supports
          note: Defines Feekes 6 / Zadoks 31 jointing as emergence of the first swollen stem node above ground.
        - source_id: sdstate_wheat
          relation: supports
          note: Confirms jointing (Feekes 6) transitions wheatgrass from lush tillering leaf blades to elongating fibrous stems and enclosed heads.
    - id: harv-wheatgrass-high-cut-juice-yield
      kind: recommendation
      statement: >-
        Hold excess tray moisture cleanly 8-12 hours pre-cut, verify the berry
        carpet is mold-free, and sever blades cleanly ~1 cm (3/8-1/2 inch)
        above the wheat berry crowns with sanitized blades—leaving kernels and
        roots strictly behind—to press ~300-600 mL (10-20 oz) fresh juice per
        1020 tray via slow auger juicer.
      confidence: high
      quantity:
        property: juice_yield_per_1020
        min: 300
        max: 600
        unit: ml
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Advises cutting cleanly close above media without roots/seeds to yield ~10-20 oz fresh juice per 10x20 tray.
        - source_id: johnny_2162sg
          relation: supports
          note: Recommends juicing harvested blades rather than chewing tough grass fiber.
    - id: harv-wheatgrass-celiac-allergy-gate
      kind: recommendation
      statement: >-
        Treat home-cut wheatgrass as unsafe for strict celiac disease (<20 ppm
        threshold) and strictly contraindicated for IgE wheat allergy unless
        batch-verified gluten-free, because stray sprouted kernels, low cuts,
        or late jointing spikelets introduce intact immunogenic wheat gluten.
      confidence: high
      evidence:
        - source_id: glutenfreewatchdog_goodgreens
          relation: supports
          note: Alerts that sprouted wheat grain seeds retain measurable gluten peptides.
        - source_id: glutenfreewatchdog_wheatgrass
          relation: supports
          note: Clarifies FDA gluten-free rules cover only verified pure leaf blades without seeds/heads.
        - source_id: beyondceliac_wheatgrass
          relation: supports
          note: Cautions celiac consumers against unverified wheatgrass cuts and warns wheat-allergic individuals to strictly avoid all wheatgrass.
        - source_id: ars_adrianos_2017
          relation: qualifies
          note: Demonstrates pure separated wheatgrass blades themselves test <LOD/LOQ in R5/G12 ELISA when free of kernels.
sources:
  - id: johnny_2162sg
    title: 'Wheat, Hard Red Winter Organic Shoot Seed (2162SG) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/shoots/wheat-hard-red-winter-organic-shoot-seed-2162SG.html'
  - id: johnny_shoots_chart
    title: 'Shoots Comparison Chart (PDF) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw04f93e41/assets/information/shoots-comparison-chart.pdf'
  - id: sproutpeople_wheatgrass
    title: 'Wheatgrass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/wheatgrass'
  - id: purdue_id422
    title: 'Wheat Growth Stages (ID-422) - Purdue Extension'
    resource: 'https://www.extension.purdue.edu/extmedia/id/id-422.pdf'
  - id: sdstate_wheat
    title: 'Growth Stages of Wheat - South Dakota State University Extension'
    resource: 'https://extension.sdstate.edu/growth-stages-wheat'
  - id: ars_adrianos_2017
    title: 'Immunogenic Gluten Detection in Wheatgrass - USDA ARS (Adrianos et al. 2017)'
    resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=322552'
  - id: glutenfreewatchdog_wheatgrass
    title: 'Wheat Grass Allowed in Gluten-Free Foods Explained - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/wheat-grass-wheat-glucose-syrup-etc-allowed-in-foods-labeled-gluten-free-heres-why/'
  - id: glutenfreewatchdog_goodgreens
    title: 'Sprouted Wheat Kernel Gluten Contamination Alert - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/'
  - id: beyondceliac_wheatgrass
    title: 'Is Wheatgrass Gluten-Free? Celiac & Wheat Allergy Guidance - Beyond Celiac'
    resource: 'https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/wheatgrass/'
---

# Harvest & Juice Culinary Wheatgrass (Pre-Jointing Cut & Gluten Safety)

This harvest procedure applies to [Culinary Wheatgrass](../crops/wheatgrass-culinary.md) grown as clean indoor trays, separate from mature [Bread Wheat](../crops/bread-wheat.md), under water and food-contact rules in [Microgreen Water & Handling](../guides/microgreen-water-and-handling.md).

## 1. Cut Strictly Before Stem Jointing (`Feekes 6 / Zadoks 31`)

<a id="harv-wheatgrass-pre-jointing-cutoff"></a>
1. Check blade height and stem base architecture between **Day 6 and Day 12**:
   - **Juicing blade target:** Clip crisp vibrant-green blades around **`15-20 cm` (`6-8 in`)** (`~6-10 d`) when leaves arch slightly yet feel lush and sweet[^sproutpeople_wheatgrass].
   - **Tender culinary shoot target:** Cut earlier at **`7.5-12.5 cm` (`3-5 in`)** if trimming very finely into culinary garnishes per Johnny's shoot schedule[^johnny_shoots_chart].
2. Gently pinch a lower sheath `1-2 cm` above the grain: **if you feel a hard swollen round joint (first solid stem node—`Feekes 6 / Zadoks 31`) lifting above the crown, you waited too long**[^purdue_id422][^sdstate_wheat]. Jointing sends fibrous woody culms and microscopic developing spikelet tissue upward, spoiling juice sweetness and introducing seed-head gluten contamination risks.

## 2. Clean High Cut & Cold-Pressed Juicing

<a id="harv-wheatgrass-high-cut-juice-yield"></a>
1. Confirm zero musty smell or grey/green fungal mycelium along the grain mat before cutting—if mold colonized the berries, compost the tray intact rather than harvesting above it.
2. Grasp upright grass bundles in one clean hand and slice straight across **`~1 cm` (`3/8-1/2 in`) above the sprouted wheat berries** with a sanitized knife or sharp shears—leave all kernels, husks, and roots untouched in the media tray[^sproutpeople_wheatgrass][^glutenfreewatchdog_goodgreens].
3. Rinse cut blades under cold running potable water immediately prior to juicing (or chill dry and unwashed in clean vented bags `2-5 C` for short holding, rinsing right before pressing).
4. Feed clean blades through a slow **cold-masticating auger wheatgrass juicer** (standard high-speed centrifugal blenders fail on tough grass fiber, and chewing raw mature blades causes digestive upset)[^johnny_2162sg][^sproutpeople_wheatgrass]. Expect **`~300-600 mL` (`10-20 oz`) fresh juice per full `10x20` tray** and drink promptly after juicing. Compost spent root mats outdoors after one single crop—do not keep holding stressed trays indefinitely for stale yellow regrowth.

## 3. Mandatory Celiac & Wheat-Allergy Controls

<a id="harv-wheatgrass-celiac-allergy-gate"></a>
- **Celiac disease (`<20 ppm` threshold):** Even though USDA ARS R5/G12 ELISA testing confirms *pure* kernel-free leaf wheatgrass reads `<LOD/LOQ`, **sprouted wheat berries themselves still retain gluten proteins**[^ars_adrianos_2017][^glutenfreewatchdog_goodgreens][^glutenfreewatchdog_wheatgrass]. Any stray fallen seed, kernel clipping, or incipient jointing head on home kitchen counters or shared commercial juicers creates cross-contact risk; do **not** serve uncertified home wheatgrass to people with celiac disease[^beyondceliac_wheatgrass].
- **IgE wheat allergy:** Exclude all wheatgrass leaves and juice completely (`non-gluten wheat proteins remain hazardous`)[^beyondceliac_wheatgrass].

## Footnotes

[^johnny_2162sg]: https://www.johnnyseeds.com/vegetables/shoots/wheat-hard-red-winter-organic-shoot-seed-2162SG.html
[^johnny_shoots_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw04f93e41/assets/information/shoots-comparison-chart.pdf
[^sproutpeople_wheatgrass]: https://sproutpeople.org/products/wheatgrass
[^purdue_id422]: https://www.extension.purdue.edu/extmedia/id/id-422.pdf
[^sdstate_wheat]: https://extension.sdstate.edu/growth-stages-wheat
[^ars_adrianos_2017]: https://www.ars.usda.gov/research/publications/publication/?seqNo115=322552
[^glutenfreewatchdog_wheatgrass]: https://www.glutenfreewatchdog.org/news/wheat-grass-wheat-glucose-syrup-etc-allowed-in-foods-labeled-gluten-free-heres-why/
[^glutenfreewatchdog_goodgreens]: https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/
[^beyondceliac_wheatgrass]: https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/wheatgrass/
