---
type: Source
title: 'Research compilation: Wood ear mushrooms (Auricularia heimuer, A. cornea, A. auricula-judae)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-wea-taxonomy-clarification
      kind: descriptive
      statement: 'Multi-gene phylogeny and cultivation reviews distinguish East Asian cultivated black wood ear (Auricularia heimuer) and warmer hairy wood ear (A. cornea, long misnamed A. polytricha) from true European wild A. auricula-judae, clarifying commercial spawn mislabeling across Western catalogs.'
      evidence:
        - source_id: pmc_auricularia_phylogeny
          relation: supports
        - source_id: pmc_heimuer_review
          relation: supports
        - source_id: pmc_cornea_bag
          relation: supports
    - id: src-wea-dual-decomposer-agronomy
      kind: descriptive
      statement: 'Peer-reviewed sawdust-bag cultivation modeling, hybrid breeding trials, and Field & Forest dormant log manuals document both 121 C sterilized wood-bran bag systems (28 C spawn run, V-pores/slits, 15 to 20 C priming shock or 22 to 28 C fruiting at 85 to 90 percent RH) and unsterilized outdoor 3 to 8 inch hardwood logs receiving 1 inch per week moisture.'
      evidence:
        - source_id: pmc_heimuer_review
          relation: supports
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: supports
        - source_id: fieldforest_wood_ear_log
          relation: supports
    - id: src-wea-safety-soak-and-gyromitra
      kind: descriptive
      statement: 'Hong Kong CFS advisories, clinical bongkrekic acid case literature, US FDA Bad Bug Book warnings, LC-MS Gyromitra toxin assays, Penn State preservation guidance, and general fresh-mushroom shelf-life reviews establish non-negotiable food-safety bounds around refrigerated/brief wood-ear rehydration, dry preservation, and wild false-morel exclusion.'
      evidence:
        - source_id: cfs_bongkrekic_acid
          relation: supports
        - source_id: pmc_bongkrekic_case
          relation: supports
        - source_id: fda_bad_bug_book
          relation: supports
        - source_id: pmc_gyromitra_als
          relation: supports
        - source_id: psu_preserve
          relation: qualifies
        - source_id: pmc_postharvest_spoilage
          relation: qualifies
sources:
  - id: pmc_auricularia_phylogeny
    title: 'PMC8625027: Global Diversity and Updated Phylogeny of Auricularia (Auriculariales, Basidiomycota)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8625027/'
  - id: pmc_heimuer_review
    title: 'PMC9685806: Research progress of Auricularia heimuer on cultivation physiology and molecular biology'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/'
  - id: pmc_cornea_bag
    title: 'PMC9942997: Modeling cultivation substrate of Auricularia cornea Native to Iran'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/'
  - id: pmc_hybrid_auricularia
    title: 'PMC10643175: Interspecies hybridization between Auricularia cornea and Auricularia heimuer'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/'
  - id: fieldforest_wood_ear_log
    title: 'Field and Forest Products: How to Grow Wood Ear Mushrooms on Logs'
    resource: 'https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/'
  - id: cfs_bongkrekic_acid
    title: 'Hong Kong Centre for Food Safety (2024): Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods'
    resource: 'https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html'
  - id: pmc_bongkrekic_case
    title: 'PMC11661036: Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/'
  - id: fda_bad_bug_book
    title: 'US FDA Bad Bug Book (2nd Ed.): Gyromitrin and Mushroom Toxins'
    resource: 'https://www.fda.gov/media/83271/download'
  - id: pmc_gyromitra_als
    title: 'PMC11103407: False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
  - id: pmc_postharvest_spoilage
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
---

This source compilation underpins the **[wood ear](../crops/wood-ear.md)** crop hub and its establishment, care, and harvest/food-safety procedures, strictly separating **cultivated primary wood-decaying fungi fruiting bodies** (*Auricularia* spp.) from true plants and from composted secondary-decomposer *Agaricus* crops.

## Source Synthesis

### 1. Taxonomy & Species Disambiguation
<a id="src-wea-taxonomy-clarification"></a>
Recent phylogenetic and industrial mycological literature resolves longstanding Western misnaming across cultivated jelly fungi:[^pmc_auricularia_phylogeny][^pmc_heimuer_review][^pmc_cornea_bag]
- ***Auricularia heimuer*** is the primary black wood ear cultivated at multi-million-ton scale in East Asia (`>7.06 million t` in 2020) rather than European wild *A. auricula-judae*.[^pmc_auricularia_phylogeny][^pmc_heimuer_review]
- ***Auricularia cornea*** covers cultivated hairy wood ear ("Maomuer", including white/albino strains) long mislabeled *A. polytricha* (true *A. polytricha* equals *A. nigricans*).[^pmc_auricularia_phylogeny][^pmc_cornea_bag]
- ***Auricularia auricula-judae*** remains an older catalog umbrella term in North American/European spawn guides despite phylogenetic separation from East Asian crops and native North American wild taxa (*A. angiospermarum*, *A. americana*).[^pmc_auricularia_phylogeny]

### 2. Primary-Decomposer Bag & Log Agronomy
<a id="src-wea-dual-decomposer-agronomy"></a>
Evidence across sawdust bag experiments and commercial hardwood log manuals defines two contrasting low-input vs high-throughput systems, neither using composted manure or a peat/limestone casing layer:[^pmc_heimuer_review][^pmc_cornea_bag][^pmc_hybrid_auricularia][^fieldforest_wood_ear_log]
- **Sterilized supplemented sawdust bags:** Primary lignocellulose mixes target roughly `35–45%` cellulose, `20–30%` hemicellulose, and `15–20%` lignin, shifting optimal substrate `C:N` from `~20:1` during vegetative colonization to `30–40:1` during fruiting.[^pmc_heimuer_review] Tested bag mixes (`70% beech + 30% wheat bran + 1% CaCO3` at `pH 6.5`, `70%` water vs `40% flake + 37.5% powdered sawdust + 11% bran + 10% corncob + 1% gypsum + 0.5% lime` at `pH 7`, `58–60%` water) require **`121 C` steam autoclaving (`90–120 min`)** against *Trichoderma*, *Penicillium*, *Aspergillus*, *Neurospora*, *Alternaria*, and *Mucor*, followed by `~28 C` dark colonization (`19.7 d`), vertical slits or `V`-pores (`~2 cm` apart), optional `15–20 C` 3-day cool shock, and `22–28 C` fruiting at `85–90% RH` + `2000 lux` 12 h light (`7–9 d` to pinning; `131.7 g/bag` / `53.1%` BE).[^pmc_heimuer_review][^pmc_cornea_bag][^pmc_hybrid_auricularia]
- **Outdoor hardwood logs:** Field & Forest grower instructions document resting `3–8 in` dormant deciduous bolts `2–8 weeks`, drilling `1 in` holes on diamond spacing, waxing holes without sealing cut log ends, keeping elevated logs shaded from birds/woodpeckers, providing `1 in/week` rainfall/irrigation, and using `95% RH` only when forcing colonized logs indoors.[^fieldforest_wood_ear_log]

### 3. Rehydration, Preservation & Wild Lookalike Boundaries
<a id="src-wea-safety-soak-and-gyromitra"></a>
Food-safety authority warnings and clinical toxicology clarify two lethal risks alongside routine postharvest handling:
- **Bongkrekic acid control:** Hong Kong CFS advisories and clinical case reports trace fatal poisonings (up to `50–60%` mortality) to *Auricularia* dried ears soaked at ambient room temperature (`>24 hours` to `5 days`), allowing *Burkholderia gladioli* pv. *cocovenenans* (`30–37 C` growth, `22–30 C` toxin synthesis) to generate heat-stable bongkrekic acid unaffected by boiling.[^cfs_bongkrekic_acid][^pmc_bongkrekic_case]
- **Preservation & storage boundaries:** General mushroom extension guidance (`psu_preserve`) and fresh postharvest reviews (`pmc_postharvest_spoilage`) support `8–10 h` unblanched dehydration, `5–9 min` citric-blanched freezing, strict pressure canning, and `5–7 d` (`4 C`) vs `1–3 d` (`20–25 C`) fresh holding (`qualifies` where data cover cultivated fruiting bodies broadly rather than *Auricularia*-specific cultivars).[^psu_preserve][^pmc_postharvest_spoilage]
- **Wild *Gyromitra* exclusion:** FDA *Bad Bug Book* and French LC-MS surveys quantify volatile gyromitrin (`909–2,444 mg/kg` DW *G. esculenta*, `1,067–11,237 mg/kg` DW *G. venenata* vs undetectable in *G. gigas*), MMH hydrolysis (`~6 h` onset, `2–4%` fatality, slow-`NAT2` DNA risk), and soil-born hollow-stem brain-cap morphology completely distinct from laterally wood-anchored commercial *Auricularia*.[^fda_bad_bug_book][^pmc_gyromitra_als][^psu_preserve]

## Discrepancies & Remaining Evidence Gaps

- **Bag moisture & cool-shock variation across species:** *A. cornea* (`PMC9942997`) optimized `70%` substrate moisture with a `15–20 C` 3-day cool shock, whereas the *A. cornea × A. heimuer* hybrid trial (`PMC10643175`) used `58–60%` moisture and continuous `22–28 C` fruiting with coarser hardwood flake porosity; both figures are preserved alongside substrate/strain context.
- **Unresolved *A. heimuer* strain yield matrices in English literature:** Peer-reviewed English trials comparing cold- vs warm-fruiting *A. heimuer* strain curves under uniform shed vs arch layouts remain sparse (`PMC9685806` notes even physiological causes of "red ears" and "rotten ears" remain incompletely resolved).
- **Outdoor *Auricularia* log multi-year flush benchmarks:** Controlled yield-per-log kg data across tree species (oak vs beech vs maple) and US climate zones lack university extension replicated trials, leaving supplier benchmarks unquantified beyond establishment protocols.

## Footnotes

[^pmc_auricularia_phylogeny]: Wu et al. (2021) — *Global Diversity and Updated Phylogeny of Auricularia* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8625027/`).
[^pmc_heimuer_review]: Zhang & Wang (2022) — *Research progress of Auricularia heimuer on cultivation physiology and molecular biology* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/`).
[^pmc_cornea_bag]: Jahedi et al. (2023) — *Modeling cultivation substrate of Auricularia cornea Native to Iran* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/`).
[^pmc_hybrid_auricularia]: Qian et al. (2023) — *Interspecies hybridization between Auricularia cornea and Auricularia heimuer* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/`).
[^fieldforest_wood_ear_log]: Field & Forest Products — *How to Grow Wood Ear Mushrooms on Logs* (`https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/`).
[^cfs_bongkrekic_acid]: Hong Kong Centre for Food Safety (2024) — *Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods* (`https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html`).
[^pmc_bongkrekic_case]: Shi et al. (2024) — *Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/`).
[^fda_bad_bug_book]: US FDA *Bad Bug Book* (2nd Ed.) — *Gyromitrin and Mushroom Toxins* (`https://www.fda.gov/media/83271/download`).
[^pmc_gyromitra_als]: Lagrange et al. (2024) — *False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
[^pmc_postharvest_spoilage]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
