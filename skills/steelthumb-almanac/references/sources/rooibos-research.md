---
type: Source
title: 'Rooibos (Aspalathus linearis) Primary Research Dossier'
description: 'Source evaluation, primary provenance notes, and verified open gaps for rooibos fynbos cultivation, phosphorus sensitivity, diseases, and tea curing.'
status: draft
sources:
  - id: grin_rooibos
    title: 'USDA-ARS GRIN-Global: Aspalathus linearis (Burm. f.) R. Dahlgren'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=310979'
  - id: sanbi_rooibos
    title: 'SANBI PlantZAfrica: Aspalathus linearis'
    resource: 'https://pza.sanbi.org/aspalathus-linearis'
  - id: kraaij_2025
    title: 'Population Ecology and Harvesting of Rooibos (Aspalathus linearis) and Its Ecotypes in the Wild, South Africa'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12325480/'
  - id: beckett_2026
    title: 'Transcriptome Profiling of Leaves and Roots from Rooibos (Aspalathus linearis) Using Oxford Nanopore Sequencing'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13259414/'
  - id: vanheerden_2019
    title: 'Organic and mineral fertilizer field trial on rooibos tea under Northern Cape climatic conditions'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/105771'
  - id: bahramisharif_2012
    title: 'Pythium species associated with rooibos, and the influence of management practices on disease development'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/20406'
  - id: lambers_2006
    title: 'Root Structure and Functioning for Efficient Acquisition of Phosphorus: Matching Morphological and Physiological Traits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/'
  - id: lambers_2013
    title: 'Phosphorus nutrition of phosphorus-sensitive Australian native plants: threats to plant communities in a global biodiversity hotspot'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4732436/'
  - id: lemaire_2016
    title: 'Biogeographical Patterns of Legume-Nodulating Burkholderia spp.: from African Fynbos to Continental Scales'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/'
  - id: omoruyi_2023
    title: 'Biocontrol of Fusarium Species Utilizing Indigenous Rooibos and Honeybush Extracts'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/'
  - id: pmc13002457
    title: 'Optimized extraction of polyphenols from rooibos tea (Aspalathus linearis) and their biological activities'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13002457/'
  - id: pmc12938106
    title: 'Fermented and Unfermented Rooibos (Aspalathus linearis) Exhibit Selective Protection Against Hepatic Stress in Rats Exposed to Fumonisin B1'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12938106/'
  - id: openuct_muofhe
    title: 'N2 fixation and rhizosphere ecology of Aspalathus linearis subsp. linearis (rooibos tea)'
    resource: 'https://open.uct.ac.za/handle/11427/19646'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations: []
  claims: []
---

# Rooibos (*Aspalathus linearis*) Primary Research Dossier

Source dossier backing [Rooibos (*Aspalathus linearis*)](../crops/rooibos.md), inspected on 2026-11-14.

## Source Corpus & Coverage

- **Taxonomy & South African Botanical Profile:** Verified USDA-ARS GRIN-Global taxon entry (`id=310979`)[^grin_rooibos] paired with SANBI PlantZAfrica morphology, seasonality, looper pests, and red curing summary.[^sanbi_rooibos]
- **Ecotypes, Nursery Schedule & Field Harvesting:** Kraaij & Pretorius (2025) provides empirical field survey separation of resprouting lignotuber ecotypes vs. obligate reseeders and wild sickle cutting tolerances (`>=2 cm` stub, `<70%` crown).[^kraaij_2025] Beckett & Hesse (2026) documents commercial Feb–Mar seedbed sowing, Jun–Aug `10–30 cm` transplanting at `8,000–10,000 plants/ha`, `>1 m` taproots with `0–30 cm` cluster roots, year-1 topping, and year-2 to year-5/6 annual harvests.[^beckett_2026]
- **Fynbos Soil Acidity, Phosphorus Toxicity & Rhizobia:** Lambers et al. (2006, 2013) establish cluster-root carboxylate P mining and the physiology of phosphate toxicity on ancient P-impoverished soils.[^lambers_2006][^lambers_2013] Van Heerden (2019) adds nuanced Northern Cape drought field evidence confirming seedling P-toxicity sensitivity while testing `3.3–60 mg P/kg` on 1-year-old stands (`30–60 mg P/kg` depressed production).[^vanheerden_2019] Lemaire et al. (2016) documents *Burkholderia* nodulation specificity in Cape Crotalarieae.[^lemaire_2016] Muofhe (1997) thesis record confirms Cederberg N2-fixation rhizosphere focus.[^openuct_muofhe]
- **Disease Diagnostics & Postharvest Chemistry:** Bahramisharif (2012) quantifies nursery oomycete complexes across 19 nurseries (`81%` *Pythium irregulare*, plus *P. myriotylum*, *P. pyrilobum*, *Phytophthora cinnamomi*) and oat/compost suppression.[^bahramisharif_2012] Omoruyi & Volschenk (2023), plus 2026 HPLC/UHPLC studies, quantify oxidized red vs. unfermented green polyphenols (`7.731` vs `18.883 g/100 g` extract) and aspalathin-to-flavone transformation.[^omoruyi_2023][^pmc13002457][^pmc12938106]

## Unresolved Gaps & Inspection Notes

- **Direct field soil pH limits:** Secondary South African production brochures (`nda.gov.za`, failed SSL handshake during fetch) commonly cite `pH 4.5–5.5`; full-text Thesis PDFs (`openuct_muofhe`, `vanheerden_2019`) were not downloaded in full beyond repository abstracts/metadata, so exact numeric soil pH thresholds are deferred until a non-SSL-blocked official DALRRD/ARC extension PDF is verified.
- **Seedbed sowing depth anomaly & scarification curves:** SANBI PlantZAfrica prints `5–10 cm` sowing depth for March seedbeds, likely an editorial unit error for `5–10 mm`; formal scarification time/concentration germination tables (hot water vs. mechanical abrasion vs. H2SO4) remain unverified from HTTP 200 sources.
- **Tea-court curing telemetry & Diaporthe dieback:** Exact heap sweating temperatures/durations, target finished moisture (`<10%`), green-rooibos blanching/steaming conditions, and field *Diaporthe*/*Phomopsis* stem dieback management (`10.3114/sim.55.1.65` returned HTTP 403) remain open research targets.

[^grin_rooibos]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=310979
[^sanbi_rooibos]: https://pza.sanbi.org/aspalathus-linearis
[^kraaij_2025]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12325480/
[^beckett_2026]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13259414/
[^vanheerden_2019]: https://scholar.sun.ac.za/handle/10019.1/105771
[^bahramisharif_2012]: https://scholar.sun.ac.za/handle/10019.1/20406
[^lambers_2006]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2806175/
[^lambers_2013]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4732436/
[^lemaire_2016]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/
[^omoruyi_2023]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/
[^pmc13002457]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13002457/
[^pmc12938106]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12938106/
[^openuct_muofhe]: https://open.uct.ac.za/handle/11427/19646
