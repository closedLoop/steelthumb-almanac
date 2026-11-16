---
type: Source
title: 'Research compilation: Almond mushroom (Agaricus subrufescens)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-alm-taxonomy-aroma
      kind: descriptive
      statement: 'Peer-reviewed reviews and chemical analyses resolve Agaricus subrufescens Peck (syn. A. blazei ss. Heinemann, invalid A. brasiliensis Wasser et al.) via US-Brazil interfertility and trace the signature sweet almond flavor to stored benzoic acid and benzaldehyde.'
      evidence:
        - source_id: pmc_subrufescens_review
          relation: supports
        - source_id: pmc_firenzuoli_abm
          relation: qualifies
        - source_id: pmc_subrufescens_biochem
          relation: supports
    - id: src-alm-dual-agronomy
      kind: descriptive
      statement: 'Factorial indoor tray trials and Cornell Small Farms outdoor bed guides document both commercial Phase II + 4 cm ruffled casing workflows (28 C spawn run, 20 C priming shock, 26 C fruiting compost) and outdoor 5-inch garden compost/spent-block beds (5 percent spawn rate, optional 1/2-inch casing).'
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
        - source_id: cornell_almond_agaricus
          relation: supports
    - id: src-alm-cadmium-agaritine-safety
      kind: descriptive
      statement: 'Heavy-metal studies quantify extreme cadmium uptake (3.84 mg/kg average, 7.65 mg/kg cap vs 2.58 mg/kg stipe, strain J1 vs J77 divergence, 5.73 percent in vitro GI bioaccessibility), while toxicology and processing literature document 1.8 mg/g DW agaritine and thermal cooking losses in cultivated Agaricus.'
      evidence:
        - source_id: pmc_cd_bioaccess
          relation: supports
        - source_id: pmc_cd_tolerance
          relation: supports
        - source_id: vscht_agaritine_cooking
          relation: qualifies
        - source_id: pmc_fresh_preservation
          relation: qualifies
sources:
  - id: pmc_subrufescens_review
    title: 'PMC3730566: Agaricus subrufescens — A review'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/'
  - id: pmc_firenzuoli_abm
    title: 'PMC2249742: The Medicinal Mushroom Agaricus blazei Murrill — Review of Literature and Pharmaco-Toxicological Problems'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/'
  - id: pmc_subrufescens_agronomy
    title: 'PMC7235075: Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/'
  - id: pmc_subrufescens_biochem
    title: 'PMC9224743: Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/'
  - id: cornell_almond_agaricus
    title: 'Cornell Small Farms: The ABCs of Almond Agaricus Mushrooms'
    resource: 'https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/'
  - id: pmc_cd_tolerance
    title: 'PMC8060259: Effects of cadmium stress on physiological and nutritional traits of Agaricus brasiliensis J1 and J77'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/'
  - id: pmc_cd_bioaccess
    title: 'PMC12846066: Heavy metal accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
  - id: pmc_fresh_preservation
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
---

Research bundle supporting **[almond mushroom (*Agaricus subrufescens*)](../crops/almond-mushroom.md)**.

## Source Coverage Summary

- **Botanical nomenclature, synonymy & volatile aroma:** `PMC3730566`[^pmc_subrufescens_review], `PMC2249742`[^pmc_firenzuoli_abm], and `PMC9224743`[^pmc_subrufescens_biochem] resolve North American *A. subrufescens* Peck and Brazilian/Japanese cultivated *A. blazei ss. Heinemann* / *A. brasiliensis* into one biological species while identifying benzaldehyde and benzoic acid as its sweet almond flavor drivers.<a id="src-alm-taxonomy-aroma"></a>
- **Commercial Phase II & outdoor garden agronomy:** Factorial trials in `PMC7235075`[^pmc_subrufescens_agronomy] and grower guidance from Cornell Small Farms (`cornell_almond_agaricus`[^cornell_almond_agaricus]) document commercial tray parameters (`28 C` run, `20 C` cold shock, `26 C` cropping, `10 g/kg` low-fat supplement, `4 cm` ruffled casing) alongside warm-season garden compost beds (`5 in` deep, `5%` spawn, optional `1/2 in` hydrated-lime peat casing).<a id="src-alm-dual-agronomy"></a>
- **Heavy-metal & phenylhydrazine food safety:** Cadmium trials `PMC8060259`[^pmc_cd_tolerance] and `PMC12846066`[^pmc_cd_bioaccess] establish `3.84 mg/kg` average accumulation (`7.65 mg/kg` cap vs `2.58 mg/kg` stipe), `J1` vs `J77` genotype uptake divergence, and `5.73%` GI bioaccessibility; agaritine measurements (`~1.8 mg/g DW`) in `PMC3730566`[^pmc_subrufescens_review] and `PMC2249742`[^pmc_firenzuoli_abm] are paired transparently with *Agaricus* cooking degradation data (`vscht_agaritine_cooking`[^vscht_agaritine_cooking]) and general fresh-mushroom postharvest respiration limits (`PMC8465629`[^pmc_fresh_preservation]).<a id="src-alm-cadmium-agaritine-safety"></a>

## Source Discrepancies & Extrapolations Retained

1. **Taxonomic split in clinical/older literature:** `PMC3730566`[^pmc_subrufescens_review] and `PMC9224743`[^pmc_subrufescens_biochem] treat *A. subrufescens* Peck as unified, whereas `PMC2249742`[^pmc_firenzuoli_abm] reviews Wasser's morphometric argument for separating Brazilian material as *A. brasiliensis* and notes lingering non-American complex uncertainties (`PMC3730566`). Commercial strain-level nomenclature stays preserved across claims.
2. **Indoor vs outdoor casing necessity:** `PMC7235075`[^pmc_subrufescens_agronomy] treats a `4 cm` limed peat casing + deep day-8 ruffling (`+21%` BE) as core indoor practice, whereas Cornell Small Farms (`cornell_almond_agaricus`[^cornell_almond_agaricus]) presents outdoor `1/2 in` casing as optional when moisture mulch and shade maintain surface dampening (`qualifies` nuance preserved).
3. **Cross-species postharvest & agaritine thermal curves:** Direct cold-chain shelf-life curves (`PMC8465629`[^pmc_fresh_preservation]) and quantitative frying/boiling losses (`vscht_agaritine_cooking`[^vscht_agaritine_cooking]) were generated primarily on *A. bisporus* / *A. hortensis* / *A. bitorquis*; we mark those inferences explicitly rather than fabricating *A. subrufescens*-only test tables.

## Remaining Gaps

- Species-specific postharvest storage longevity at `0–4 C` and benzaldehyde retention kinetics under home refrigeration vs dehydration for *A. subrufescens* caps.
- Soil/compost-to-mushroom cadmium transfer curves specifically for outdoor garden beds built from municipal leaf/yard waste or spent specialty sawdust blocks.
- Controlled human clinical toxicology thresholds differentiating whole-food culinary consumption of cooked fruiting bodies from concentrated water/ethanol supplements.

## Footnotes

[^pmc_subrufescens_review]: Wisitrassameewong et al. (2012) — *Agaricus subrufescens: A review*, *Saudi Journal of Biological Sciences* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/`).
[^pmc_firenzuoli_abm]: Firenzuoli, Gori & Lombardo (2008) — *The Medicinal Mushroom Agaricus blazei Murrill: Review of Literature and Pharmaco-Toxicological Problems* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/`).
[^pmc_subrufescens_agronomy]: Pardo-Giménez et al. (2020) — *Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/`).
[^pmc_subrufescens_biochem]: Almeida et al. (2022) — *Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions*, *Foods* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/`).
[^cornell_almond_agaricus]: Mary Ellen Kozak, Cornell Small Farms Program — *The ABC's of Almond Agaricus Mushrooms* (`https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/`).
[^pmc_cd_tolerance]: Liu et al. (2021) — *Effects of Cd stress on physiological and agronomic traits of Agaricus brasiliensis J1 and J77*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/`).
[^pmc_cd_bioaccess]: Liu et al. (2026) — *Cadmium accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
[^pmc_fresh_preservation]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
