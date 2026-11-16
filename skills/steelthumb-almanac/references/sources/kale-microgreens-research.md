---
type: Source
title: 'Kale microgreens: research sources and evidence gaps'
description: >-
  Source registry and evidence assessment for Brassica napus ('Red Russian')
  and Brassica oleracea ('Toscano'/'Lacinato') kale microgreens covering taxons,
  seeding schedules, bottom watering, LED physiology, and produce safety.
status: draft
sources:
  - id: grin-bnapus
    title: 'USDA-ARS GRIN-Global: Brassica napus L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7661
  - id: grin-boviridis
    title: 'USDA-ARS GRIN-Global: Brassica oleracea L. var. viridis L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7679
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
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
  - id: johnny-kale-redrussian
    title: 'Johnny''s Selected Seeds: Red Russian Organic Kale Microgreen Seed (363MG)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-red-russian-organic-microgreen-seed-363MG.html
  - id: johnny-kale-toscano
    title: 'Johnny''s Selected Seeds: Toscano Kale Microgreen Seed (2123M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-toscano-microgreen-seed-2123M.html
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Glucosinolates and Morphology in Leafy Brassica (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
  - id: epmc-kale-precision
    title: 'Shaping Kale Morphology and Physiology Using Precision LED Light Recipes (PMC13529345)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13529345/fullTextXML
  - id: epmc-gsl-review
    title: 'Glucosinolates and Isothiocyanates in Sprouts and Microgreens (PMC11750299)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: kale-research-species-and-density-divergence
      kind: descriptive
      statement: >-
        Kale microgreen guidance spans Brassica napus ('Red Russian') and Brassica
        oleracea ('Toscano'/Scotch kales), with sow density divergence between USU Table 1
        (28 g/1020 flat for 8–12 d strong-flavored harvest) and Johnny's/Penn State (10–15 g/1020
        flat for 13–14 d 1st-true-leaf harvest) explained by target growth stage and cultivar
        habit.
      applicability:
        conditions: 1020 tray trials comparing Russian B. napus and Toscano B. oleracea kales
      evidence:
        - source_id: grin-bnapus
          relation: supports
          locator: Brassica napus taxonomic record
        - source_id: grin-boviridis
          relation: supports
          locator: Brassica oleracea var. viridis (syn. acephala) taxonomic record
        - source_id: usu-microgreens
          relation: qualifies
          locator: Table 1 (28 g kale rate, 8–12 d harvest, strong/nutty flavor)
        - source_id: johnny-trial
          relation: supports
          locator: 10 g Red Russian (11 oz, 13.5 d) vs 10.5 g Toscano (13 d)
        - source_id: psu-microgreens
          relation: supports
          locator: Russian 154.6 g vs Toscano 117.9 g at 10–15 g flat density
    - id: kale-research-led-and-phytonutrient-basis
      kind: descriptive
      statement: >-
        Peer-reviewed CEA studies demonstrate that combined red and blue LED spectra and
        150–250 µmol/m²/s PPFD regulate kale shoot vigor, antioxidant/tocopherol retention
        into 4°C storage, and glucosinolate accumulation peaking at the microgreen stage.
      applicability:
        conditions: indoor LED-lit kale microgreens and young seedlings
      evidence:
        - source_id: epmc-light-storage
          relation: supports
          locator: 150–250 µmol/m²/s PPFD and 4°C lit storage in Red Russian kale
        - source_id: epmc-kale-led
          relation: supports
          locator: Red+Blue LED superiority for kale shoot/root traits vs control
        - source_id: epmc-kale-precision
          relation: qualifies
          locator: 75–175 PPFD & R/B/FR ratios in Dwarf Curled Scotch & Red Scarlet kale (35 dpi)
        - source_id: epmc-gsl-review
          relation: supports
          locator: Di Bella et al. peak kale TGSL in microgreens; De Nicola et al. 68.5% Tuscan ITC conversion
    - id: kale-research-remaining-gaps
      kind: hypothesis
      statement: >-
        Side-by-side home vs. greenhouse 1020 yield trials directly comparing B. napus
        'Red Russian' and B. oleracea 'Lacinato'/'Toscano' at identical 10 g, 18 g, and
        28 g densities under quantified PPFD remain sparse.
      applicability:
        conditions: small-scale tray and CEA kale microgreen growers
      evidence:
        - source_id: johnny-trial-disc
          relation: qualifies
          locator: Single-density trial discussion without multi-density factorial table for Toscano
        - source_id: johnny-kale-toscano
          relation: qualifies
          locator: Cultivar sheet omits standalone Toscano tray ounce average
---

# Kale microgreens: research sources and evidence gaps

This evidence ledger catalogs the taxonomic, extension, seed-trial, and peer-reviewed sources behind [Kale microgreens](../crops/kale-microgreens.md), [Establish kale microgreens](../procedures/establish-kale-microgreens.md), and [Harvest kale microgreens](../procedures/harvest-kale-microgreens.md).

## Taxonomy & cultivar divergence

<a id="kale-research-species-and-density-divergence"></a>
- **Two cultivated lineages**: USDA-ARS GRIN-Global anchors `'Red Russian'` in *Brassica napus* (`id=7661`)[^grin-bnapus] and Tuscan/Scotch kales in *Brassica oleracea* var. *viridis* (`id=7679`, syn. var. *acephala*)[^grin-boviridis]; Johnny's cultivar sheets (`363MG`, `2123M`)[^johnny-kale-redrussian][^johnny-kale-toscano] match Penn State greenhouse data showing `'Red Russian'` out-yielding `'Toscano'` (`154.6 g` vs. `117.9 g` per `1020` tray)[^psu-microgreens].
- **Sowing-rate spread**: USU Table 1 specifies `28 g/1020` (`8–12 d`, `1–2 d` cover with `2–5 lb` weight, strong nutty brassica taste)[^usu-microgreens], whereas Johnny's (`10–10.5 g`, `13–13.5 d`)[^johnny-trial][^johnny-trial-disc] and Penn State (`10–15 g`)[^psu-microgreens] sow thinner to keep canopies aired until first true leaf emergence.

## Lighting, subirrigation, and food safety

<a id="kale-research-led-and-phytonutrient-basis"></a>
- **Dry-hypocotyl subirrigation & disease control**: UF/IFAS EDIS HS1164,[^uf-hs1164] USU,[^usu-microgreens] PSU Food Safety,[^psu-safety] PSU Home Guide,[^psu-home] PSU Plant Pathology (`damping-off`),[^psu-damping] UMD,[^umd-microgreens] Johnny's Tech Sheet,[^johnny-prod] and LSU (`root hairs vs. mold`)[^lsu-microgreens] anchor potable bottom-watering, `65–75°F` airflow, and immediate discard of stem-climbing fungal infections; SDSU,[^sdsu-microgreens] UNH,[^unh-fsma] and FDA PSR[^fda-psr] cover untreated food-grade seed and Subpart M vs. covered-produce separation.
- **LED light & glucosinolate density**: `PMC11428605` (150–250 µmol/m²/s on Red Russian),[^epmc-light-storage] `PMC12694474` (Red+Blue kale shoot/root vigor),[^epmc-kale-led] `PMC13529345` (75–175 PPFD & R/B/FR proteomics/metabolomics on *B. oleracea* var. *sabellica*),[^epmc-kale-precision] and `PMC11750299` (kale peak TGSL at microgreen stage & 68.5% Tuscan ITC conversion)[^epmc-gsl-review] provide physiological and phytochemical evidence.

<a id="kale-research-remaining-gaps"></a>
- **Open evidence gap**: Direct multi-density (`10 g / 18 g / 28 g`) trial comparing *B. napus* `'Red Russian'` against *B. oleracea* `'Toscano'`/`'Lacinato'` tray weight yields, stem anthocyanin color under quantified PPFD, and mildness across harvest days `8–15`.

[^grin-bnapus]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7661
[^grin-boviridis]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7679
[^usu-microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^psu-microgreens]: https://extension.psu.edu/growing-microgreens
[^psu-home]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-safety]: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-damping]: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^lsu-microgreens]: https://www.lsuagcenter.com/articles/page1625257098667
[^uf-hs1164]: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-psr]: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^johnny-kale-redrussian]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-red-russian-organic-microgreen-seed-363MG.html
[^johnny-kale-toscano]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-toscano-microgreen-seed-2123M.html
[^epmc-light-storage]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
[^epmc-kale-led]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
[^epmc-kale-precision]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13529345/fullTextXML
[^epmc-gsl-review]: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
