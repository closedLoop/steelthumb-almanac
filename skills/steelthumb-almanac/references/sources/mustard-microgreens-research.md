---
type: Source
title: 'Mustard microgreens: research sources and evidence gaps'
description: >-
  Source registry and evidence assessment for Brassica juncea and Sinapis alba
  mustard microgreens across extension food safety, seeding density trials,
  diagnostics, and controlled-environment lighting studies.
status: draft
sources:
  - id: grin-bjuncea
    title: 'USDA-ARS GRIN-Global: Brassica juncea (L.) Czern.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7654
  - id: grin-salba
    title: 'USDA-ARS GRIN-Global: Sinapis alba L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=33963
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-damping
    title: 'Penn State Extension: Damping Off'
    resource: https://extension.psu.edu/damping-off
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
  - id: lsu-microgreens
    title: 'LSU AgCenter: Microgreens Root Hairs vs. Mold'
    resource: https://www.lsuagcenter.com/articles/page1625257098667
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: fda-psr
    title: 'FDA: FSMA Final Rule on Produce Safety'
    resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: johnny-garnet-giant
    title: 'Johnny''s Selected Seeds: Garnet Giant Mustard Microgreen Seed (2797M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mustard-garnet-giant-microgreen-seed-2797M.html
  - id: johnny-ruby-streaks
    title: 'Johnny''s Selected Seeds: Ruby Streaks Mustard Microgreen Seed (2740M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mustard-ruby-streaks-microgreen-seed-2740M.html
  - id: epmc-mustard-edible
    title: 'Edible Substrates for Ready-to-Eat Microgreen Pots: Brassica juncea vs. Sinapis alba (PMC12787699)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
  - id: epmc-white-candy
    title: 'Seeding Density and LED Spectra in Sinapis alba Microgreens (PMC10780592)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
  - id: epmc-gsl-review
    title: 'Glucosinolates and Isothiocyanates in Sprouts and Microgreens (PMC11750299)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: mustard-research-density-discrepancy
      kind: descriptive
      statement: >-
        Published mustard sowing rates diverge between intensive rapid-cotyledon schedules
        (12–28 g per 1020 flat) and aired first-true-leaf commercial trials (8–15 g per 1020
        flat) primarily because of seed size (Sinapis alba vs. Brassica juncea) and harvest
        stage rather than contradiction in crop tolerance.
      applicability:
        conditions: published 1020 tray seeding trials across university and seed-house sources
      evidence:
        - source_id: johnny-trial
          relation: supports
          locator: 8 g Garnet Giant and 9.5 g Ruby Streaks per 1020 tray at first true leaf
        - source_id: psu-microgreens
          relation: supports
          locator: 10–15 g/1020 tray (201 g / 0.44 lb Red Rain over 2 weeks)
        - source_id: usu-microgreens
          relation: qualifies
          locator: 28 g intensive Brassica tray protocol for rapid 8–12 day turnover
        - source_id: johnny-trial-disc
          relation: supports
          locator: Explanation linking higher seed rates to earlier cotyledon harvest
    - id: mustard-research-food-safety-convergence
      kind: descriptive
      statement: >-
        US Extension and federal regulatory documents agree on untreated seed, sanitized
        trays, generic E. coli-free water, subirrigation after germination, and cutting
        strictly above substrate, though home vs. commercial guidance varies on whether to
        wash cut microgreens right before eating.
      applicability:
        conditions: US extension and FDA produce-safety guidance for fresh-cut microgreens
      evidence:
        - source_id: psu-safety
          relation: supports
          locator: Commercial postharvest wash avoidance to limit pathogen spread and rot
        - source_id: psu-home
          relation: supports
          locator: Dry crisper storage and rinse right before consumption
        - source_id: umd-microgreens
          relation: qualifies
          locator: Rinse microgreens thoroughly before eating raw
        - source_id: unh-fsma
          relation: supports
          locator: FSMA covered produce vs. Subpart M sprouts line at harvest cut
        - source_id: fda-psr
          relation: supports
          locator: Subpart M sprouts safety framework
    - id: mustard-research-remaining-gaps
      kind: hypothesis
      statement: >-
        Side-by-side 1020 soilless coir vs. cellulose-pad trials comparing Sinapis alba
        seed weights and 2-day vs. 3-day weighted blackout durations against cotyledon harvest
        yields remain under-documented in open extension literature.
      applicability:
        conditions: small-scale tray and CEA mustard microgreen operations
      evidence:
        - source_id: epmc-mustard-edible
          relation: qualifies
          locator: Gellan gum 9-day data exist for S. alba vs B. juncea without weight comparison
        - source_id: epmc-white-candy
          relation: qualifies
          locator: Cellulose-pad S. alba trial omitted top weighting to allow vertical germination
---

# Mustard microgreens: research sources and evidence gaps

This registry documents the primary taxonomic, extension, seed-trial, and peer-reviewed sources supporting [Mustard microgreens](../crops/mustard-microgreens.md), [Establish mustard microgreens](../procedures/establish-mustard-microgreens.md), and [Harvest mustard microgreens](../procedures/harvest-mustard-microgreens.md).

## Taxonomic & cultivar basis

- **USDA-ARS GRIN-Global** resolves both core botanical groups: *Brassica juncea* (Indian/brown/red mustard, `id=7654`)[^grin-bjuncea] and *Sinapis alba* (white/yellow mustard, `id=33963`)[^grin-salba].
- **Cultivar seed trials & flavor chemistry**: Johnny's variety sheets detail spicy serrated `'Ruby Streaks'` (`2740M`)[^johnny-ruby-streaks] and contrasting `'Garnet Giant'` (`2797M`)[^johnny-garnet-giant]; open-access comparative trials confirm *S. alba*'s larger 9-day cotyledons vs. *B. juncea*'s higher flavonoid/carotenoid density[^epmc-mustard-edible] and *Brassica* glucosinolate hydrolysis behavior (`PMC11750299`)[^epmc-gsl-review].

## Density, blackout, and lighting divergence

<a id="mustard-research-density-discrepancy"></a>
- Commercial and extension schedules differ cleanly by harvest target: Johnny's (`8–9.5 g/1020`, `10–12 seeds/in²`)[^johnny-prod][^johnny-trial][^johnny-trial-disc] and Penn State (`10–15 g/1020`, `'Red Rain'` `201 g / 0.44 lb`)[^psu-microgreens] optimize airy spacing for `10–15 d` first-true-leaf cuts, whereas intensive protocols (`28 g/1020` in USU Table 1)[^usu-microgreens] and `+50%` high-density CEA pads (`+37%` productivity in `'White Candy'`)[^epmc-white-candy] target faster `~7–10 d` harvest before overcrowding triggers rot.
- Controlled LED trials (`150–250 µmol/m²/s`)[^epmc-light-storage] document antioxidant dynamics through `4°C` storage, while Maryland notes `~36 h` rapid germination at `72°F` (`~15,000 seeds/oz`)[^umd-microgreens] and UF/IFAS clarifies early misting vs. post-emergence subirrigation[^uf-hs1164].

## Food safety, diagnostics, and open gaps

<a id="mustard-research-food-safety-convergence"></a>
- **Seed, water, & tray safety**: SDSU (`untreated/organic seed`, hygiene)[^sdsu-microgreens], Penn State (`2-step clean & sanitize`, *E. coli*-free water, raw manure exclusion, dry cold storage vs. postharvest wash risk)[^psu-microgreens][^psu-home][^psu-safety], PSU Plant Pathology (`>25°C / 77°F` + wet overcrowding damping-off risk, contrasting nursery fungicide advice against edible-microgreen seed prohibitions)[^psu-damping], LSU (`root hairs vs. mold` stem-climbing check and immediate tray discard)[^lsu-microgreens], UNH Extension (`FSMA boundary`),[^unh-fsma] and FDA (`Subpart M`)[^fda-psr] collectively establish the full safety protocol.

<a id="mustard-research-remaining-gaps"></a>
- **Next evidence priorities**: controlled `1020` tray comparison on coir/peat vs. hemp/cellulose pads testing *Sinapis alba* dry-seed density (`10 g` vs. `16 g` vs. `22 g`) and `2 d` vs. `3 d` weighted blackout under home-rack LEDs vs. commercial horizontal airflow.

[^grin-bjuncea]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7654
[^grin-salba]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=33963
[^psu-microgreens]: https://extension.psu.edu/growing-microgreens
[^psu-home]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-safety]: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-damping]: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^usu-microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^lsu-microgreens]: https://www.lsuagcenter.com/articles/page1625257098667
[^uf-hs1164]: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-psr]: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^johnny-garnet-giant]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mustard-garnet-giant-microgreen-seed-2797M.html
[^johnny-ruby-streaks]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mustard-ruby-streaks-microgreen-seed-2740M.html
[^epmc-mustard-edible]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
[^epmc-light-storage]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
[^epmc-white-candy]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
[^epmc-gsl-review]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
