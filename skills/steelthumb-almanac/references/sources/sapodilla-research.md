---
type: Source
title: 'Sapodilla Research Bibliography and Source Gaps'
description: >-
  Verified botanical, extension, postharvest, toxicological, and invasive-species bibliography
  and unresolved research gaps for Manilkara zapota (sapodilla).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: sapodilla-research-coverage
      kind: descriptive
      statement: >-
        Verified primary evidence for Manilkara zapota integrates USDA-ARS GRIN-Global taxonomy,
        UF/IFAS Extension Home Landscape manual HS1 (cultivars, salinity/freeze tolerance, August N
        cutoff, Fe drench, CFF vulnerability), UF/IFAS Invasive Plant Assessment, Purdue Morton
        pomology (Asian Mimusops hexandra rootstocks, saponin seed toxicity), Singapore NParks,
        UH-CTAHR propagation/postharvest guides (F_N-36, F_N-49), and peer-reviewed PMC ripening
        and phytochemical studies.
      evidence:
        - source_id: grin_sapodilla
          relation: supports
          locator: GRIN Taxon 102614
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.1-10
        - source_id: ifas_assessment_sapodilla
          relation: supports
          locator: Zone Conclusions 2007-2022
        - source_id: morton_sapodilla
          relation: supports
          locator: Purdue NewCROP chapter
        - source_id: ctahr_fn36
          relation: supports
          locator: F_N-36 p.10-12 & Table 1
        - source_id: pmc_sapodilla_ripening
          relation: supports
          locator: PMC13745804 Tables 3-5
    - id: sapodilla-research-gaps
      kind: descriptive
      statement: >-
        Key unresolved evidence gaps for sapodilla include why marcottage succeeds readily in
        Philippine/Indian practice yet fails in South Florida commercial nurseries, quantitative
        cultivar self-incompatibility pollination matrices across Florida and Asian clones, and
        controlled irrigation-salinity thresholds separated cleanly from sea-salt spray survival.
      evidence:
        - source_id: edis_sapodilla
          relation: qualifies
          locator: HS1 p.2-3 (Marcottage ineffectiveness; unknown saline irrigation limit)
        - source_id: morton_sapodilla
          relation: qualifies
          locator: Section Propagation & Culture (Marcottage success; brackish irrigation)
        - source_id: ctahr_fn49
          relation: qualifies
          locator: Table 1 (Seed XX vs Grafting/Air Layer X rating mismatch)
sources:
  - id: grin_sapodilla
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102614
  - id: edis_sapodilla
    resource: https://journals.flvc.org/edis/en/article/download/116064/114247
  - id: ifas_assessment_sapodilla
    resource: https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
  - id: morton_sapodilla
    resource: https://hort.purdue.edu/newcrop/morton/sapodilla.html
  - id: nparks_sapodilla
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
  - id: ctahr_fn36
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_sapodilla_ripening
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13745804/
  - id: pmc_sapodilla_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13257147/
  - id: pmc_sapotaceae_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
---

# Sapodilla Research Bibliography and Source Gaps

<a id="sapodilla-research-coverage"></a>
Primary literature assembled for [Sapodilla](../crops/sapodilla.md) (*Manilkara zapota*, Sapotaceae) synthesizes USDA-ARS GRIN-Global nomenclature[^grin_sapodilla], South Florida home-orchard production, fertility schedules, cultivar tables, and Caribbean fruit fly susceptibility from UF/IFAS HS1[^edis_sapodilla], Central/South Florida invasive designations from UF/IFAS Assessment[^ifas_assessment_sapodilla], international cultivar, chicle, Indian *Mimusops hexandra* rootstock, and seed saponin toxicology notes from Morton[^morton_sapodilla], Singapore NParks morphological/hazard records[^nparks_sapodilla], Hawaii UH-CTAHR propagation and chilling-injury guides[^ctahr_fn36][^ctahr_fn49], peer-reviewed artificial ripening heavy-metal risk quantification[^pmc_sapodilla_ripening], and Sapotaceae phytochemical syntheses[^pmc_sapodilla_review][^pmc_sapotaceae_review].

## Remaining Gaps & Open Questions

<a id="sapodilla-research-gaps"></a>
- **Regional propagation divergence (`Florida grafting vs Asian marcotting`)**: Florida extension reports marcottage (`air-layering`) is ineffective and relies on late-summer/early-fall veneer/cleft grafting or chip budding on sapodilla stock (`ctahr_fn49` even marks Seed `XX` broadly across general summaries), whereas Philippine and Indian literature documents routine air-layering (`2-yr` fruiting) and superior vigor on *Mimusops hexandra* (`khirni`) rootstocks[^edis_sapodilla][^morton_sapodilla][^ctahr_fn49]. Direct side-by-side rootstock trials comparing *M. zapota* vs *M. hexandra* across alkaline calcareous vs wet monsoon soils remain underrepresented in open extension PDFs.
- **Self-incompatibility cultivar matrix**: UF/IFAS warns some sapodilla clones are self-incompatible and require cross-pollination[^edis_sapodilla], yet a modern paired-pollinizer compatibility chart across `'Prolific'`, `'Alano'`, `'Hasyá'`, `'Makok'`, `'Tikal'`, and `'Oxkutzcab'` is absent from verified public extension tables.
- **Saline irrigation vs sea-spray limits**: Morton reports soil `ECe 14.20` tolerance and occasional brackish-water use in India to slow vegetative growth[^morton_sapodilla], while UF/IFAS explicitly flags tolerance to saline irrigation water as **unknown** despite proven sea-spray survival[^edis_sapodilla].
- **Chilling threshold nuance (`unripe vs firm-ripe`)**: UH-CTAHR warns holding below `15 °C` (`59 °F`) causes chilling injury in unripe fruit, whereas Morton notes `35 °F` (`1.7 °C`) holding for 6 weeks on already firm-ripe sapodillas (`F_N-36` Table 1 prints `57–59 °F` for `14–21 d`)[^ctahr_fn36][^morton_sapodilla]; modern cultivar-specific cold-chain curves need formal validation.

[^grin_sapodilla]: USDA-ARS GRIN-Global Taxonomy, *Manilkara zapota* (L.) P. Royen (Taxon 102614), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102614
[^edis_sapodilla]: Balerdi, C.F., Crane, J.H., & Maguire, I. (rev. Oct 2005), *Sapodilla Growing in the Florida Home Landscape*, UF/IFAS Extension HS1 (MG057), https://journals.flvc.org/edis/en/article/download/116064/114247
[^ifas_assessment_sapodilla]: UF/IFAS Assessment, *Manilkara zapota*, https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
[^morton_sapodilla]: Morton, J.F. (1987), *Sapodilla*, Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/sapodilla.html
[^nparks_sapodilla]: Singapore NParks Flora & Fauna Web, *Manilkara zapota*, https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
[^ctahr_fn36]: Love, K., Chen, N., & Paull, R.E. (July 2014), *Harvest and Postharvest Tips*, UH-CTAHR F_N-36, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
[^ctahr_fn49]: Love, K. et al. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_sapodilla_ripening]: Nasir, A. et al. (2026), *Quality Attributes and Health Risk Assessment of Sapodilla Subjected to Artificial Ripening*, PMC13745804, https://pmc.ncbi.nlm.nih.gov/articles/PMC13745804/
[^pmc_sapodilla_review]: Siddiqa, A. et al. (2026), *Manilkara zapota: Phytochemistry to Therapeutics and Food Relevance*, PMC13257147, https://pmc.ncbi.nlm.nih.gov/articles/PMC13257147/
[^pmc_sapotaceae_review]: Ibarra-Manzanares, Z.G. et al. (2025), *Sapotaceae Family Fruits from Central America*, PMC12609538, https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
