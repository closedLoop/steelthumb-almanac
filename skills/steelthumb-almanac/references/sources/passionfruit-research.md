---
type: Source
title: 'Passionfruit Research Notes: Sources, Conflicting Practice, and Knowledge Gaps'
description: 'Source ledger for Passiflora edulis covering Hawaii extension circular AEC-345, Florida FSHS horticultural trials, Morton Fruits of Warm Climates, GRIN-Global taxonomy, NParks, and 2026 Mediterranean pathology literature.'
status: draft
sources:
- id: uh_aec345
  title: 'Passion Fruit Culture in Hawaii (Circular 345, UH Cooperative Extension)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf'
- id: fshs_morton_pf
  title: 'Yellow Passionfruit Ideal for Florida Home Gardens (Proc. Fla. State Hort. Soc. 80:320-330)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/100313/96281'
- id: fshs_knight_pf
  title: 'Characters Needed for Commercially Successful Passion Fruit (Proc. Fla. State Hort. Soc. 105:280-282)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/92925/89114/0'
- id: morton_pf
  title: 'Fruits of Warm Climates: Passionfruit (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/passionfruit.html'
- id: grin_pf
  title: 'Passiflora edulis Sims - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26962'
- id: nparks_pf
  title: 'Passiflora edulis Sims - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3332'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pf-src-pruning-conflict
    kind: descriptive
    statement: 'Primary extension records diverge on annual passionfruit pruning: Australian/NZ and Florida garden recommendations head laterals annually to keep canopies off soil and stimulate current-season fruiting wood, whereas South African trials cited in UH Circular 345 recorded roughly 35% higher years 3-4 yields on unpruned vines and Ceylon warned yellow passionfruit resents heavy cuts.'
    applicability:
      conditions: 'Cross-regional pruning literature synthesis'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'South African unpruned trial comparison & Ceylon note'
    - source_id: morton_pf
      relation: qualifies
      locator: 'Australian and New Zealand pruning recommendations'
  - id: pf-src-vine-vs-drop-conflict
    kind: descriptive
    statement: 'Hawaii, Florida, and Australian guides mandate gathering naturally abscised passionfruit off cleared ground, whereas Morton records Indian and Israeli growers sometimes vine-picking purple fruit upon full color change to curtail ground rot and insect damage.'
    applicability:
      conditions: 'Cross-regional harvest timing literature synthesis'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Ground-drop gathering requirement'
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'Florida drop harvest guidelines'
    - source_id: morton_pf
      relation: qualifies
      locator: 'India and Israel full-color vine-picking practice'
---
This source ledger documents verified references supporting the [passionfruit](../crops/passionfruit.md) OKF bundle, highlighting areas where climatic or cultivar evidence conflicts or leaves gaps.

## Inspected Primary Sources

1. **UH Cooperative Extension Circular 345 (`uh_aec345`):** Comprehensive 33-page monograph (*Passion Fruit Culture in Hawaii*, Akamine et al.) providing experimental floral anthesis timings (dawn–noon purple vs. noon–10 PM yellow), self-incompatibility set rates (1% self vs. 53% cross across 1,816 blooms), carpenter bee (*Xylocopa sonorina*) vs. honeybee efficiency, pollen bursting on wet blooms, 8–10 ft trellis engineering (`>= 300 lb` crossbar loading), and *Alternaria* / *Pythium* / broad mite diagnostics.[^uh_aec345]
2. **Florida FSHS 1967 (`fshs_morton_pf`):** Julia F. Morton's field observations for home growers covering grafting purple onto *Fusarium*-resistant yellow rootstocks above mulch/soil, lower 3 ft trunk freeze protection, collar sensitivity to mowers/trimmers, ~70-day fruit drop maturity, and oval vs. round juice yield differences.[^fshs_morton_pf]
3. **USDA-ARS Miami FSHS 1992 (`fshs_knight_pf`):** Robert J. Knight, Jr.'s breeding benchmarks identifying 3–6 year orchard turnover and self-compatible short-coupled hybrids such as `'Possum Purple'` where carpenter bee populations are insufficient.[^fshs_knight_pf]
4. **Morton 1987 (`morton_pf`):** *Fruits of Warm Climates* synthesis establishing the pH `6.5–7.5` target, elevation contrasts between purple and yellow forms, the India/Israel vine-picking comparison, and unripe cyanogenic glycoside hazard declining to trace levels by full maturity.[^morton_pf]
5. **USDA-ARS GRIN-Global (`grin_pf`) & NParks (`nparks_pf`):** Verified botanical nomenclature (*Passiflora edulis* Sims) and tropical landscape sun/drainage profile.[^grin_pf][^nparks_pf]
6. **Frontiers in Plant Science 2026 (`frontiers_med_2026`):** Contemporary Mediterranean tropical-fruit review warning that vegetative stem cuttings spread passionfruit viruses (PeSV, PaCV, CMV) and highlighting *Fusarium nirenbergiae* vascular wilt risk.[^frontiers_med_2026]

## Preserved Conflicts & Research Gaps

- <a id="pf-src-pruning-conflict"></a>**Pruning intensity conflict:** Australian/NZ practice and many backyard guides prune lateral shoots annually to stimulate current-season blooms and keep trellises clean, yet UH Circular 345 preserves South African data where **unpruned vines outyielded pruned vines by ~35% in years 3–4** alongside Ceylon's warning against severe cuts on yellow passionfruit.[^uh_aec345][^morton_pf] Both protocols are documented explicitly without flattening either into dogma.
- <a id="pf-src-vine-vs-drop-conflict"></a>**Drop collection vs. full-color vine pick:** Hawaii and Florida rely on natural drop off bare alleys (never green picks), whereas Morton notes India and Israel pick purple fruit off the vine once fully colored when soil rot or insects threaten ground fruit.[^uh_aec345][^fshs_morton_pf][^morton_pf]
- **Unresolved gaps for future cycles:** Quantitative S-allele cross-compatibility matrices across named modern yellow/purple cultivars, container root-volume limits for frost-zone growers, and cold-storage CA/chilling-injury thresholds beyond open-crate ambient holding remain insufficiently quantified in the inspected open-access sources.

[^uh_aec345]: E. K. Akamine et al., *Passion Fruit Culture in Hawaii* (UH Cooperative Extension Circular 345) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf`).
[^fshs_morton_pf]: Julia F. Morton, *Yellow Passionfruit Ideal for Florida Home Gardens* (*Proc. Fla. State Hort. Soc.* 80:320-330, 1967) (`https://journals.flvc.org/fshs/en/article/download/100313/96281`).
[^fshs_knight_pf]: Robert J. Knight, Jr., *Characters Needed for Commercially Successful Passion Fruit* (*Proc. Fla. State Hort. Soc.* 105:280-282, 1992) (`https://journals.flvc.org/fshs/en/article/download/92925/89114/0`).
[^morton_pf]: Julia F. Morton, *Fruits of Warm Climates: Passionfruit* (Purdue NewCROP) (`https://hort.purdue.edu/newcrop/morton/passionfruit.html`).
[^grin_pf]: USDA-ARS GRIN-Global Taxonomy, *Passiflora edulis* Sims (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26962`).
[^nparks_pf]: NParks Flora & Fauna Web, *Passiflora edulis* Sims (`https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3332`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
