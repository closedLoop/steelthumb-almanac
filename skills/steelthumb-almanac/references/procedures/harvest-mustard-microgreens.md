---
type: Procedure
title: 'Harvest mustard microgreens: root-hair check, clean above-substrate cut, and cold storage'
description: >-
  Pre-harvest mold vs root-hair verification, spicy cotyledon-stage (7–10 d) vs
  first-true-leaf (10–15 d) harvest timing, dry-canopy above-substrate shearing,
  and raw food-safety storage for mustard microgreens.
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
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: lsu-microgreens
    title: 'LSU AgCenter: Microgreens Root Hairs vs. Mold'
    resource: https://www.lsuagcenter.com/articles/page1625257098667
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: epmc-mustard-edible
    title: 'Edible Substrates for Ready-to-Eat Microgreen Pots: Brassica juncea vs. Sinapis alba (PMC12787699)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/mustard-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: mustard-harvest-cotyledon-vs-true-leaf-window
      kind: recommendation
      statement: >-
        Harvest dense mustard microgreens at full cotyledon expansion (typically 7–10
        days after sowing, ~5 cm height) for crisp spicy flavor and clean yield, or
        extend to 10–15 days for emerging first true leaves only on lower-density trays
        (8–10 g per 1020 flat).
      applicability:
        conditions: indoor mustard microgreen flats at 65–75°F with bright light
      quantity:
        property: days_to_cotyledon_harvest
        unit: d
        min: 7
        max: 10
        basis: days from dry sowing to crisp spicy cotyledon harvest
      evidence:
        - source_id: epmc-mustard-edible
          relation: supports
          locator: 9-day cotyledon harvest metrics for red, green, and white mustard
        - source_id: johnny-trial
          relation: qualifies
          locator: 12.5 d Garnet Giant and 14.5 d Ruby Streaks average for 1st-true-leaf harvest
        - source_id: johnny-trial-disc
          relation: supports
          locator: Earlier harvest justifies higher density without stand collapse
        - source_id: psu-microgreens
          relation: supports
          locator: 2-week Red Rain mustard yield (201 g / 0.44 lb per 1020 tray)
    - id: mustard-harvest-mold-gate-and-sanitized-cut
      kind: recommendation
      statement: >-
        Inspect tray crowns prior to cutting and reject any flat showing webby mold climbing
        stems or damping-off patches; withhold top water before harvest so canopies are
        dry, wash hands, and shear stems cleanly 0.5–1.5 cm above the substrate with
        sanitized scissors or knives to exclude roots, seed coats, and potting media.
      applicability:
        conditions: harvest preparation and cutting step for culinary mustard microgreens
      evidence:
        - source_id: lsu-microgreens
          relation: supports
          locator: Discard and restart policy for mold-affected trays vs safe root hairs
        - source_id: sdsu-microgreens
          relation: supports
          locator: Handwashing and clean scissors/knife hygiene at harvest
        - source_id: psu-safety
          relation: supports
          locator: Keep substrate and roots strictly out of harvested produce
        - source_id: unh-fsma
          relation: supports
          locator: Cutting above soil/media defines microgreens vs whole-eaten sprouts
        - source_id: uf-hs1164
          relation: supports
          locator: Above-medium harvest height (~2 in shoot)
    - id: mustard-harvest-storage-and-wash-timing
      kind: recommendation
      statement: >-
        Chill harvested mustard shoots unwashed in clean, covered containers near 4°C
        because postharvest washing shortens shelf life and risks spreading surface
        contaminants; if home washing is desired, rinse thoroughly in potable water
        immediately before eating raw.
      applicability:
        conditions: short-term cold storage (up to 5–10 days) and raw culinary preparation
      evidence:
        - source_id: psu-home
          relation: supports
          locator: Unwashed crisper storage extends keeping quality; wash right before use
        - source_id: psu-safety
          relation: supports
          locator: Discouraging commercial postharvest wash unless necessary
        - source_id: umd-microgreens
          relation: qualifies
          locator: Refrigerate up to 10 d and rinse with cold water before consumption
        - source_id: epmc-light-storage
          relation: supports
          locator: 4°C 5-day cold storage and low-level light effect on phenolic/carotenoid retention
---

# Harvest mustard microgreens

This harvest procedure covers pre-cut inspection, spicy cotyledon vs. first-true-leaf cut timing, sanitized above-substrate shearing, and postharvest cold storage for [Mustard microgreens](../crops/mustard-microgreens.md) grown in [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Pre-harvest diagnostic & hygiene gate

<a id="mustard-harvest-mold-gate-and-sanitized-cut"></a>
1. **Bottom-only watering cutoff**: allow the canopy surface to dry cleanly for `8–12 hours` before harvest (keep sub-irrigating only if bottom pads feel dry) so stems cut crisp without matting.[^psu-safety]
2. **Final mold vs. root-hair check**: confirm bright translucent-white root fuzz stays strictly below the hypocotyls along the substrate; if dull gray/white hyphae climb stems or patch collapses with musty odor, **discard the entire flat and sanitize equipment**—never trim "around" mold on a ready-to-eat raw tray.[^lsu-microgreens]
3. **Personal and tool sanitation**: scrub hands cleanly and sanitize harvest shears, chef knives, or serrated harvest blades plus catching totes before starting.[^sdsu-microgreens][^psu-safety]

## 2. Spicy cotyledon (`7–10 d`) vs. first-true-leaf (`10–15 d`) cut

<a id="mustard-harvest-cotyledon-vs-true-leaf-window"></a>
1. **Cotyledon cut (`7–10 days`):** ideal for densely sown *Sinapis alba* or *Brassica juncea* trays (`12–28 g/1020 flat`) once seed leaves spread wide and flat (`~5 cm` / `2 in` tall) and seed coats have shed; delivers clean horseradish-pepper punch (`B. juncea` hotter, `S. alba` milder and meatier) before canopy crowding sets in.[^epmc-mustard-edible][^johnny-trial-disc][^uf-hs1164]
2. **First true leaf (`10–15 days`):** best on thinner trays (`8–15 g/1020 flat`, e.g., `'Garnet Giant'` averaging `12.5 d` / `9.5 oz`, `'Ruby Streaks'` `14.5 d` / `9 oz`, or `'Red Rain'` `201 g` / `0.44 lb` over `2 wk`) if frilled/laciniate purple-red leaf character is desired.[^johnny-trial][^psu-microgreens]
3. **Clean cut strictly above substrate**: gather upright stems gently and shear evenly **`0.5–1.5 cm` (`~0.25–0.5 in`) above the medium/pad line**, leaving roots, remaining seed coats, and substrate completely behind so no soil particles enter the harvest bin.[^psu-safety][^unh-fsma]

## 3. Dry cold storage (`~4°C`) and kitchen rinsing

<a id="mustard-harvest-storage-and-wash-timing"></a>
1. Pack dry, clean-cut shoots loosely in sanitized ventilated clamshells or paper-towel-lined crisper containers at **`~4°C` (`39°F`)**—**do not wash before storage** unless soil contamination requires it, because wet leaves bruise, spread surface microbes, and decay rapidly.[^psu-home][^psu-safety]
2. In refrigerated retail/CEA trials (`4°C` up to `5 d`), low white LED display lighting (`~10 µmol/m²/s`) compared to dark storage altered total phenolic and carotenoid retention depending on cultivation PPFD.[^epmc-light-storage] Home growers can keep clean dry-cut mustard crisp up to `~5–10 days` and rinse gently in cold potable water immediately before plating raw.[^umd-microgreens][^psu-home] See [microgreen water and handling](../guides/microgreen-water-and-handling.md) for broader cross-crop wash protocols.

[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion*: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^epmc-mustard-edible]: Martínez-Hernández et al. (2026), *Brassica juncea* vs. *Sinapis alba* 9-day cotyledon traits (PMC12787699): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED cultivation PPFD and 4°C storage effects on mustard microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
