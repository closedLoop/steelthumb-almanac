---
type: Procedure
title: 'Harvest and Cure Rooibos (Red vs Green Processing)'
description: 'Cut young Aspalathus linearis shoots cleanly without killing bushes and process either enzymatically oxidized red tea or unfermented high-aspalathin green tea.'
status: draft
sources:
  - id: sanbi_rooibos
    title: 'SANBI PlantZAfrica: Aspalathus linearis'
    resource: 'https://pza.sanbi.org/aspalathus-linearis'
  - id: kraaij_2025
    title: 'Population Ecology and Harvesting of Rooibos (Aspalathus linearis) and Its Ecotypes in the Wild, South Africa'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12325480/'
  - id: beckett_2026
    title: 'Transcriptome Profiling of Leaves and Roots from Rooibos (Aspalathus linearis) Using Oxford Nanopore Sequencing'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13259414/'
  - id: omoruyi_2023
    title: 'Biocontrol of Fusarium Species Utilizing Indigenous Rooibos and Honeybush Extracts'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/'
  - id: pmc13002457
    title: 'Optimized extraction of polyphenols from rooibos tea (Aspalathus linearis) and their biological activities'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13002457/'
  - id: pmc12938106
    title: 'Fermented and Unfermented Rooibos (Aspalathus linearis) Exhibit Selective Protection Against Hepatic Stress in Rats Exposed to Fumonisin B1'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12938106/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/rooibos.md
  claims:
    - id: harvest-rooibos-schedule-and-cutting
      kind: recommendation
      statement: 'Begin first commercial rooibos harvest 12-18 months after establishment (February-March of Year 2) and harvest young shoots once annually during summer-autumn (December-April, or every second year on wild bushes) for 3-5 productive years, leaving older basal wood intact (>=2 cm above prior cuts and <70% crown volume on wild plants).'
      quantity:
        property: plantation-productive-years
        min: 3
        max: 5
        unit: yr
        basis: 'cultivated commercial stand harvesting span after first year-2 crop'
      evidence:
        - source_id: beckett_2026
          relation: supports
          locator: 'Section 1 Introduction (Year 2 Feb-Mar first harvest, 3-5 yr annual harvest)'
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Grow and Use sections (12-18 mo start, Dec-Apr annual cutting of young branches up to 5 yr)'
        - source_id: kraaij_2025
          relation: supports
          locator: 'Section 1 Introduction (wild sickle cut >=2 cm above prior cut, <70% volume)'
    - id: harvest-rooibos-red-oxidation-cure
      kind: recommendation
      statement: 'To produce traditional red rooibos, chop bound young shoots very fine, bruise leaf cells, moisten with water and aerate, allow heaps to sweat (ferment) until the leaf mass oxidizes from green to brick red-brown, then spread thinly on drying yards to sun-dry before sifting and grading.'
      evidence:
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Use section (cutting, binding, chopping fine, bruising, watering/airing, sweating in heaps, sun-drying, sifting)'
        - source_id: pmc13002457
          relation: supports
          locator: 'Introduction (cutting, bruising, controlled oxidation converting aspalathin into flavones and brown polymers)'
    - id: harvest-rooibos-green-unfermented-cure
      kind: recommendation
      statement: 'To produce green (unfermented) rooibos, skip bruising, watering, and heap sweating and dry cut shoots rapidly so native dihydrochalcones (aspalathin and nothofagin) are preserved at roughly double the total extractable polyphenol level of red rooibos.'
      evidence:
        - source_id: omoruyi_2023
          relation: supports
          locator: 'Results: HPLC-DAD (18.883 g/100 g unfermented vs 7.731 g/100 g fermented total polyphenols)'
        - source_id: pmc13002457
          relation: supports
          locator: 'Introduction (green rooibos avoids oxidation and retains native aspalathin and nothofagin)'
        - source_id: pmc12938106
          relation: supports
          locator: 'Introduction (dihydrochalcone conversion into quercetin/luteolin/isoorientin derivatives during oxidation)'
---

# Harvest and Cure Rooibos

Harvesting and contrasting red vs. green curing procedure for [Rooibos (*Aspalathus linearis*)](../crops/rooibos.md).

## Harvest Window & Bush Longevity

1. <a id="harvest-rooibos-schedule-and-cutting"></a>**Time the first cut carefully:** Make the initial commercial cut `12–18 months` after field establishment (typically February–March of the second growth year).[^sanbi_rooibos][^beckett_2026] Thereafter, shear young leafy shoots once annually in warm dry weather between December and April (`~3–5` productive harvest years before replanting commercial Red Type stands).[^sanbi_rooibos][^beckett_2026]
2. **Preserve perennial wood:** Cut only young green-red shoots with sickles or shears, leaving older woody framework behind so bushes flush again (`>= 2 cm` above previous cuts and removing `< 70%` of plant volume on biennial wild harvests).[^sanbi_rooibos][^kraaij_2025] Bind cut shoots cleanly in sheaves for immediate transport to the processing yard.[^sanbi_rooibos]

## Postharvest Route A — Traditional Fermented Red Rooibos

1. <a id="harvest-rooibos-red-oxidation-cure"></a>**Chop and bruise:** Pass bound fresh sheaves through a cutter to chop fine needles and twigs, then mechanically bruise the cut leaf mass so cellular enzymes mix with polyphenols and oxygen.[^sanbi_rooibos][^pmc13002457]
2. **Wet and sweat in heaps:** Moisten the bruised cut cleanly with water, turn to aerate, and mound into fermentation heaps.[^sanbi_rooibos] Enzymatic oxidation transforms `aspalathin` and `nothofagin` into `isoorientin`, `orientin`, oxidized flavanones, and brown polymeric pigments, shifting the cut from green to a rich red-brown with sweet aroma.[^sanbi_rooibos][^omoruyi_2023][^pmc13002457] *(Gap: exact target heap depth, core temperature, and fermentation duration hours require verification from primary tea-court processing manuals.)*
3. **Sun-dry, sift, and grade:** Spread oxidized red tea evenly across clean drying yards in full sun until dry, then sift, separate woody stem fractions, grade by cut length/color/aroma, and bag.[^sanbi_rooibos]

## Postharvest Route B — Unfermented Green Rooibos

1. <a id="harvest-rooibos-green-unfermented-cure"></a>**Prevent enzymatic browning:** For green rooibos, bypass bruising, watering, and heap sweating immediately after harvest and dry clean cut shoots rapidly.[^pmc13002457][^omoruyi_2023]
2. **Retain native dihydrochalcones:** Unfermented processing preserves heat- and oxygen-sensitive `aspalathin` and `nothofagin` intact, yielding roughly `2.4x` the total extractable aqueous polyphenols (`18.883 g/100 g` extract vs `7.731 g/100 g` in fermented extract) with a lighter herbal-green cup.[^omoruyi_2023][^pmc12938106]

## Brewing Baseline

- Standard hot-water infusion prepares red or green rooibos with freshly boiled water (`90 °C, 10 min` optimized phenolic extraction in laboratory water-bath testing, or `2 g / 100 mL` steeped cleanly without boiling away volatile aroma).[^pmc13002457][^pmc12938106]

[^sanbi_rooibos]: SANBI PlantZAfrica profile for *Aspalathus linearis* (Marcini Govender, June 2007).
[^kraaij_2025]: Kraaij & Pretorius (2025), *Ecology and Evolution*, PMC12325480.
[^beckett_2026]: Beckett & Hesse (2026), *Plants*, PMC13259414.
[^omoruyi_2023]: Omoruyi & Volschenk (2023), *Applied and Environmental Microbiology*, PMC10269529.
[^pmc13002457]: Rooibos aqueous polyphenol optimization & UHPLC-QTOF-MS study (2026), PMC13002457.
[^pmc12938106]: Marnewick et al. (2026), *Toxicology Reports / PMC12938106* (fermented vs unfermented rooibos extracts).
