---
type: Procedure
title: 'Establish kale microgreens: dry broadcast, weighted cover, and dry-hypocotyl subirrigation'
description: >-
  Sanitary 1020 flat preparation, stage-matched un-soaked kale seed sowing,
  brief weighted blackout, and strict bottom-watering with horizontal airflow and
  Red+Blue LED lighting to keep kale hypocotyls dry and compact.
status: draft
sources:
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-damping
    title: 'Penn State Extension: Damping Off'
    resource: https://extension.psu.edu/damping-off
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: lsu-microgreens
    title: 'LSU AgCenter: Microgreens Root Hairs vs. Mold'
    resource: https://www.lsuagcenter.com/articles/page1625257098667
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Glucosinolates and Morphology in Leafy Brassica (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kale-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: kale-establish-tray-sanitation
      kind: recommendation
      statement: >-
        Clean and sanitize both solid and perforated 1020 trays in two steps, then fill
        with sterile pasteurized fine mix or fiber mats pre-wetted with generic E. coli-free
        potable water and free of animal manure amendments.
      applicability:
        conditions: pre-sowing setup for Brassica napus and B. oleracea kale flats
      evidence:
        - source_id: psu-safety
          relation: supports
          locator: Two-step soap + sanitizer workflow, potable water, manure exclusion
        - source_id: psu-home
          relation: supports
          locator: Pre-sowing flat wash, diluted bleach soak, fine seed-starting mix
    - id: kale-establish-unsoaked-sow
      kind: recommendation
      statement: >-
        Sow untreated organic or microgreen-tested kale seed dry without presoaking at
        10–15 g per 1020 flat for aired 1st-true-leaf cuts (10 g Red Russian, 10.5 g
        Toscano), increasing up to 28 g only for forced-air early cotyledon harvests.
      applicability:
        conditions: dry broadcasting onto leveled damp medium in 1020 trays
      quantity:
        property: sow_rate_per_1020_flat
        unit: g
        min: 10
        max: 28
        basis: dry untreated kale seed per 10x20 inch flat
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Untreated or certified organic food-grade seed mandate
        - source_id: johnny-prod
          relation: supports
          locator: 10–12 small seeds/in² even coverage without presoak
        - source_id: johnny-trial
          relation: qualifies
          locator: 10 g Red Russian and 10.5 g Toscano per 1020 tray for true leaf cut
        - source_id: psu-microgreens
          relation: supports
          locator: 10–15 g/1020 greenhouse seeding range
        - source_id: usu-microgreens
          relation: qualifies
          locator: Table 1 (no presoak; 28 g/flat high-density fast schedule)
    - id: kale-establish-short-cover-and-weight
      kind: recommendation
      statement: >-
        Cover freshly sown kale trays cleanly for 1–2 days (up to 3 days if cool) at
        72–74°F using a 2–5 lb nesting weight during the first half followed by an inverted
        blackout dome until hypocotyls anchor and raise, removing covers promptly within
        1–2 days of germination.
      applicability:
        conditions: dark germination phase of kale microgreens
      quantity:
        property: blackout_duration
        unit: d
        min: 1
        max: 3
        basis: days covered before transition to full rack lighting
      evidence:
        - source_id: usu-microgreens
          relation: supports
          locator: Table 1 kale cover (1–2 d, half weighted 2–5 lb, half inverted dome, 74°F)
        - source_id: umd-microgreens
          relation: supports
          locator: Fast Brassica germ (~36 h at 72°F)
        - source_id: lsu-microgreens
          relation: supports
          locator: Prompt cover removal within 1–2 d post-germination to avoid stem mold
    - id: kale-establish-bottom-water-airflow-lighting
      kind: recommendation
      statement: >-
        Once uncovered, halt overhead misting completely and water exclusively through the
        bottom tray to keep kale hypocotyls dry, running gentle continuous horizontal fans
        at 65–75°F (avoiding >75–77°F wet damping-off windows) under 12–18 h bright LEDs
        (150–250 µmol/m²/s Red+Blue spectrum).
      applicability:
        conditions: post-germination canopy growth until kale harvest
      quantity:
        property: ambient_growing_temperature
        unit: degF
        min: 65
        max: 75
        basis: post-emergence growing air temperature range
      evidence:
        - source_id: uf-hs1164
          relation: supports
          locator: Subirrigation after germination keeps stem/leaf canopy dry; optional light N dip
        - source_id: johnny-prod
          relation: supports
          locator: Bottom watering, 65–75°F range, horizontal fans, bright light for sturdy color
        - source_id: psu-damping
          relation: supports
          locator: Moist overcrowding and >25°C (77°F) elevate Pythium/Rhizoctonia damping-off
        - source_id: epmc-light-storage
          relation: supports
          locator: 150–250 µmol/m²/s LED PPFD for Red Russian kale antioxidant quality
        - source_id: epmc-kale-led
          relation: supports
          locator: Combined red and blue LED benefit on kale shoot/root vigor
---

# Establish kale microgreens

This establishment procedure covers sanitary tray prep, dry broadcasting, brief weighted germination, and dry-hypocotyl subirrigation for [Kale microgreens](../crops/kale-microgreens.md) using the dual-tray architecture in [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Two-step tray sanitation and clean medium

<a id="kale-establish-tray-sanitation"></a>
1. Scrub reusable perforated inner trays, solid reservoir flats, domes, weights, and cutting gear with warm soapy water, then apply a food-grade sanitizer (diluted bleach or peroxyacetic acid per label) and air-dry completely.[^psu-safety][^psu-home]
2. Load the perforated tray with `2–4 cm` of clean pasteurized fine seed-starting mix, coco coir, or a fresh cellulose/hemp mat; hydrate uniformly with generic *E. coli*-free potable water and level flat without standing puddles (**zero raw manure or uncomposted organic amendments**).[^psu-safety][^psu-home]

## 2. Dry broadcast without presoaking

<a id="kale-establish-unsoaked-sow"></a>
1. Confirm **untreated food-grade or organic microgreen seed**—reject fungicidal or pelleted field seed so persistent coats cannot contaminate raw shoots.[^sdsu-microgreens]
2. Weigh dry seed matched to your harvest goal (never presoak small *Brassica* seeds that clump when wet):[^usu-microgreens]
   - **`10–15 g` per `1020` flat** (`10 g` for vigorous *B. napus* `'Red Russian'`; `10.5 g` for upright *B. oleracea* `'Toscano'`) when growing `12–15 d` for open first true leaves.[^johnny-trial][^psu-microgreens]
   - Up to **`28 g` per `1020` flat** only under strong continuous rack airflow when targeting fast `8–10 d` cotyledon trays.[^usu-microgreens]
3. Broadcast evenly (`~10–12 seeds/in²`), press gently for seed-to-medium contact, and give one light top mist of potable water solely to initiate imbibition.[^johnny-prod][^uf-hs1164]

## 3. Brief weighted cover (`1–3 days`)

<a id="kale-establish-short-cover-and-weight"></a>
1. Set an empty sanitized tray directly on the seed bed with **`~2–5 lb` (`1–2 kg`)** top weight for the first `24–36 h` (`72–74°F` ideal germination) so emerging radicles anchor cleanly rather than pushing whole seed carpets up, then flip to a dark inverted dome for the remainder of `1–3 d` total cover.[^usu-microgreens][^umd-microgreens]
2. Uncover immediately once yellow-pale shoots stand upright together—**never leave blackout covers or humidity domes closed past `1–2 days` after sprouting**, and check that root fuzz remains tightly bound to exposed roots rather than webbing upward onto stems.[^lsu-microgreens]

## 4. Dry-hypocotyl bottom watering, airflow, and LED light

<a id="kale-establish-bottom-water-airflow-lighting"></a>
1. **Bottom-water exclusively from emergence onward:** pour potable water into the lower solid reservoir tray (`5–15 min` soak, drain free water) so delicate kale hypocotyls and glaucous cotyledons never remain wet; if seedlings in very nutrient-poor mats push to true leaf and pale slightly, UF/IFAS notes an optional brief `~30 s` `80 ppm N` dip on the bottom tray only.[^uf-hs1164][^psu-safety]
2. **Enforce airflow and temperature limits:** hold **`65–75°F` (`18–24°C`)** (`~72°F` day / `68°F` night in USU guidance) with continuous gentle horizontal fan movement across trays; wet crowding above `75–77°F` drives rapid *Pythium* and *Rhizoctonia* damping-off.[^johnny-prod][^usu-microgreens][^psu-damping]
3. **Illuminate strongly:** give `12–18 h/d` bright full-spectrum or Red+Blue LED light (`150–250 µmol/m²/s PPFD`), which builds compact rose-violet stems on `'Red Russian'`, maximizes shoot/root vigor (`PMC12694474`), and boosts α-tocopherol and phenolics before [Harvest kale microgreens](../procedures/harvest-kale-microgreens.md) (`PMC11428605`).[^epmc-light-storage][^epmc-kale-led]

[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping]: Penn State Extension, *Damping Off*: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^usu-microgreens]: USU Extension, *Grow Your Own Microgreens* (Table 1 weighted cover, dry germ, fan, bottom water): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED PPFD 150–250 µmol/m²/s in kale microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
[^epmc-kale-led]: LED Red, Blue, and Red+Blue spectral response in leafy Brassicas (PMC12694474): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
