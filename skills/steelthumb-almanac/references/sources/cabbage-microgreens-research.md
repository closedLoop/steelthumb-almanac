---
type: Source
title: 'Cabbage microgreens: research sources and evidence gaps'
description: >-
  Source registry and evidence ledger for Brassica oleracea var. capitata red
  and purple cabbage microgreens across taxonomy, sow-density trials, LED
  anthocyanin lighting, damping-off pathology, and raw produce food safety.
status: draft
sources:
  - id: grin-bocapitata
    title: 'USDA-ARS GRIN-Global: Brassica oleracea L. var. capitata L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7672
  - id: johnny-cabbage-red
    title: 'Johnny''s Selected Seeds: Red Cabbage Microgreen Seed (2230M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: johnny-chart
    title: 'Johnny''s Selected Seeds: Microgreens Comparison Chart PDF'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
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
  - id: epmc-red-cabbage-foam
    title: 'Red Cabbage Microgreen Bioactive Properties and Anthocyanins (PMC12949662)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
  - id: epmc-gsl-review
    title: 'Glucosinolates in Red Cabbage Microgreens vs. Mature Heads (PMC11750299)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
  - id: epmc-microgreens-rev
    title: 'Microgreens Nutritional Density and Microbial Recalls Review (PMC12662059)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12662059/fullTextXML
  - id: epmc-brassica-metab
    title: 'Light Intensity and Blue LED Effects on Brassica Microgreens (PMC12552544)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Brassica oleracea var. capitata Cabbage Seedlings (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
  - id: epmc-led-safety
    title: 'LED Lighting Effects on Microgreen Nutrition and Microbial Safety (PMC13341295)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13341295/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: cabbage-research-density-and-pigment-synthesis
      kind: descriptive
      statement: >-
        Seed-house and extension trials converge on slightly higher 1020 seed mass for
        compact red cabbage (10.5–15 g/1020 at 1st true leaf vs 8 g broad-leaf mustard)
        while peer-reviewed CEA studies confirm bright Red+Blue LEDs drive purple
        anthocyanin accumulation (240–300 mg/100 g DW), elevated glucosinolates/β-carotene
        relative to mature heads, and +69% dry biomass across 100–600 µmol/m²/s PPFD.
      applicability:
        conditions: controlled indoor trays of Brassica oleracea var. capitata f. rubra
      evidence:
        - source_id: grin-bocapitata
          relation: supports
          locator: USDA GRIN Brassica oleracea var. capitata record
        - source_id: johnny-trial
          relation: supports
          locator: 10.5 g Red Cabbage vs 8 g Garnet Giant mustard true-leaf flat rates
        - source_id: johnny-chart
          relation: supports
          locator: Side-by-side Brassica microgreen days-to-harvest and flavor traits
        - source_id: psu-microgreens
          relation: supports
          locator: Red Cabbage 106.1 g / 0.23 lb greenhouse yield over 2 wk
        - source_id: epmc-red-cabbage-foam
          relation: supports
          locator: De Freitas (2020) anthocyanins 240–300 mg/100 g DW & Red+Blue LED setup
        - source_id: epmc-brassica-metab
          relation: supports
          locator: Jones-Baumgardt et al. (2019) +69% cabbage dry weight under higher PPFD
        - source_id: epmc-kale-led
          relation: supports
          locator: Blue & Red+Blue LED effect on var. capitata cabbage leaves and GSLs
        - source_id: epmc-gsl-review
          relation: supports
          locator: Huang et al. (2016) 17.2 vs. 8.3 µmol GSL/g DW in red cabbage microgreens
        - source_id: epmc-microgreens-rev
          relation: supports
          locator: Ebert (2022) β-carotene concentration ratio & microbial recall risks
    - id: cabbage-research-treated-seed-conflict
      kind: descriptive
      statement: >-
        Penn State Extension's general nursery damping-off advisory recommends fungicide-treated
        seed for long-season transplants, directly conflicting with raw microgreen food-safety
        rules from SDSU Extension and Penn State's microgreen guide that prohibit chemical seed
        treatments because coats persist into consumed shoots.
      applicability:
        conditions: separating transplant nursery practices from culinary microgreens
      evidence:
        - source_id: psu-damping
          relation: contradicts
          locator: Nursery recommendation of fungicide-treated seed
        - source_id: sdsu-microgreens
          relation: supports
          locator: Explicit prohibition of chemically treated/dyed seed for microgreens
        - source_id: psu-microgreens
          relation: supports
          locator: Organic/non-treated seed rule due to attached seed coats
    - id: cabbage-research-remaining-gaps
      kind: hypothesis
      statement: >-
        Exact indoor PPFD saturation thresholds (e.g., 100 vs. 250 vs. 400 µmol/m²/s)
        balancing maximum crimson anthocyanin stem pigmentation against compact height and
        zero light-stress scorch remain uncalibrated on standardized home 1020 racks.
      applicability:
        conditions: home shop-light vs commercial vertical-rack LED setups
      evidence:
        - source_id: johnny-prod
          relation: qualifies
          locator: Qualitative low-light color washout warning without PPFD numbers
        - source_id: epmc-led-safety
          relation: qualifies
          locator: Review notes Red Cabbage PHYTOFY LED work and pathogen safety gaps under LEDs
---

# Cabbage microgreens: research sources and evidence gaps

This evidence ledger documents the primary botanical, extension, seed-trial, and peer-reviewed sources backing [Cabbage microgreens](../crops/cabbage-microgreens.md), [Establish cabbage microgreens](../procedures/establish-cabbage-microgreens.md), and [Harvest cabbage microgreens](../procedures/harvest-cabbage-microgreens.md).

## Taxonomy, sow density, and anthocyanin LED data

<a id="cabbage-research-density-and-pigment-synthesis"></a>
- **Taxonomic & seed-house base**: USDA-ARS GRIN-Global defines *Brassica oleracea* L. var. *capitata* L. (`id=7672`)[^grin-bocapitata]; Johnny's cultivar guide (`2230M`),[^johnny-cabbage-red] Comparison Chart,[^johnny-chart] Yield Trial Sheet (`10.5 g`, `8.5 oz`, `13.5 d`),[^johnny-trial] Trial Discussion,[^johnny-trial-disc] and Penn State (`106.1 g / 0.23 lb`)[^psu-microgreens] establish slightly denser dry seed mass relative to `8 g` broad-leaved mustards, contrasting with USU Table 1 (`28 g` intensive early-cut Brassicas).[^usu-microgreens]
- **Anthocyanins, GSLs & LED response**: `PMC12949662` documents compact `4.8 cm` shoots and `240–300 mg/100 g DW` anthocyanins under Red+Blue LEDs;[^epmc-red-cabbage-foam] `PMC12694474` isolates *B. oleracea* var. *capitata* leaf/chlorophyll/glucosinolate gains under Blue & R+B LEDs;[^epmc-kale-led] `PMC12552544` cites `+69%` dry-weight gain from `100→600 µmol/m²/s`;[^epmc-brassica-metab] `PMC11750299` reports `17.2 vs. 8.3 µmol/g DW` total GSLs vs. mature cabbage;[^epmc-gsl-review] and `PMC12662059` cites `11.5 vs. 0.044 mg/100 g FW` β-carotene alongside fresh-cut recall risks.[^epmc-microgreens-rev]

## Treated-seed boundary, damping-off control, and open gaps

<a id="cabbage-research-treated-seed-conflict"></a>
- **Damping-off vs. raw-seed conflict**: Penn State's greenhouse damping-off reference pinpoints *Pythium*/*Rhizoctonia*/*Fusarium* thresholds above `25°C` (`77°F`) in wet crowded flats[^psu-damping]—matching Johnny's `>75°F` alert[^johnny-prod]—but its nursery suggestion to sow fungicide-treated seed directly conflicts with raw microgreen rules from SDSU[^sdsu-microgreens] and Penn State Microgreens,[^psu-microgreens] which forbid treated seed coats on consumed shoots. UF/IFAS HS1164,[^uf-hs1164] UMD,[^umd-microgreens] PSU Food Safety & Home Guides,[^psu-safety][^psu-home] LSU (`root hairs vs. mold`),[^lsu-microgreens] UNH,[^unh-fsma] and FDA PSR[^fda-psr] complete the clean water, subirrigation, airflow, and above-substrate harvest stack.

<a id="cabbage-research-remaining-gaps"></a>
- **Open evidence gap**: Direct dose-response curves mapping home-rack `PPFD` (`100` vs. `250` vs. `400 µmol/m²/s`) and blue-light share against hypocotyl anthocyanin saturation and microbial load outcomes (also highlighted as an active research need in `PMC13341295`).[^epmc-led-safety]

[^grin-bocapitata]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7672
[^johnny-cabbage-red]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
[^johnny-prod]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^johnny-chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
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
[^epmc-red-cabbage-foam]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
[^epmc-gsl-review]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
[^epmc-microgreens-rev]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12662059/fullTextXML
[^epmc-brassica-metab]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
[^epmc-kale-led]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
[^epmc-led-safety]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13341295/fullTextXML
