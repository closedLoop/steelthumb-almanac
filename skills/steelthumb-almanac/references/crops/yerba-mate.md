---
type: Crop
title: Yerba mate
description: Subtropical South American forest evergreen holly (Ilex paraguariensis) grown in acidic red clay forest soils under light/agroforestry shade or full sun, propagated by 180-day stratified seed or clonal mini-cuttings, and cured via sapeco blanching plus clean indirect drying vs. smoky traditional kilns.
status: draft
sources:
- id: grin-mate
  title: USDA-ARS GRIN-Global — Ilex paraguariensis A. St.-Hil.
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19756
- id: embrapa-implantacao
  title: Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf
- id: embrapa-cultivares
  title: Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20
  resource: https://www.embrapa.br/en/web/florestas/erva-mate/cultivares
- id: comolli-2024-mate
  title: Comolli et al. (2024) — Agroforestry with yerba mate in Misiones, Argentina Ultisol/Oxisol soils
  resource: https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1424174/pdf
- id: winhelmann-2022-seed
  title: Winhelmann et al. (2022) — Pretreatments, stratification, and emergence of Ilex paraguariensis seeds
  resource: https://revistas.ufpr.br/floresta/article/download/80411/46235
- id: oranuba-2019-pah
  title: Oranuba et al. (2019) — Polycyclic aromatic hydrocarbons in yerba mate and cancer risk review
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6443446/
- id: lopes-2018-mate-biomarker
  title: Lopes et al. (2018) — Exposure to PAHs from mate drinking in southern Brazil (n=244)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5835188/
- id: awlqadr-2026-mate
  title: Awlqadr et al. (2026) — Phytochemical, nutritional, and toxicological profile of yerba mate
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13468038/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Yerba mate (Ilex paraguariensis A. St.-Hil., Aquifoliaceae; Portuguese erva-mate) is a subtropical evergreen tree reaching ~18 m wild (maintained at 3 to 6 m in cultivation) with serrate leaves (7 to 12 by 3 to 5 cm) and 4–5-seeded red berries, native to ~540,000 km2 across southern Brazil (PR, SC, RS, MS, small niches SP/MG/RJ), northeastern Argentina (Misiones, Corrientes), and eastern Paraguay—strictly distinct from tropical Amazonian Ilex guayusa and North American Ilex vomitoria.
    applicability:
      conditions: Paraná-Uruguay Atlantic subtropical Araucaria forest belt (Cfa/Cfb climates, 500 to 1,500 m asl, 1,500 to 2,000 mm annual rain, 15 to 18 degC mean temperature).
    evidence:
    - source_id: grin-mate
      relation: supports
      locator: Taxon / Distribution / Common Names
    - source_id: embrapa-implantacao
      relation: supports
      locator: Natural distribution & climate (pp. 12–13)
    - source_id: awlqadr-2026-mate
      relation: supports
      locator: Botanical morphology
  - id: dioecious-cultivars
    kind: descriptive
    statement: Because Ilex paraguariensis is dioecious and unselected seedling progenies segregate unevenly, Embrapa pairs improved seminal lines (such as biclonal smooth-blend Cambona 4 or SCSBRS Caá-rari) with vegetatively cloned mini-cutting cultivars (such as mild BRS 408, BRS 409, female BRS BLD Aupaba, and female BRS BLD Yari) selected specifically for smooth flavor and leaf-mass yield.
    applicability:
      conditions: Commercial Sistema Erva 20 plantation establishment where seed heterogeneity depresses yield and uniformity.
    evidence:
    - source_id: embrapa-cultivares
      relation: supports
      locator: Seminal and clonal cultivar descriptions
    - source_id: embrapa-implantacao
      relation: supports
      locator: Seedling vs. mini-cutting propagation (p. 16)
  - id: red-acid-clay-shade
    kind: descriptive
    statement: Yerba mate naturally colonizes acidic, aluminum-rich deep red subtropical clays (Ultisols and red Oxisols, >=15% clay) and tolerates shading throughout its lifecycle; however, cultivated stands require deep non-compacted aeration, soil-test macronutrient balancing (N, P, K, Ca, Mg), and managed shade below roughly 35% (or >=50% PAR permeability via thinned agroforestry trees) because excessive overcast shade cuts yield while agroforestry buffers heat/drought stress (-20% vs. >30% monoculture loss in 2021–2022) and nearly halves pest insect abundance.
    quantity:
      property: minimum_soil_clay_fraction
      value: 15
      unit: percent
    applicability:
      conditions: Contrasting Brazilian Erva 20 full-sun/light-shade intensification (<=35% shade) against Misiones multi-strata timber agroforestry (>=50% PAR).
    evidence:
    - source_id: embrapa-implantacao
      relation: supports
      locator: Cultivation systems & Soil requirements (pp. 7–14)
    - source_id: comolli-2024-mate
      relation: supports
      locator: Site Ultisol/Oxisol agroforestry & PAR thinning
  - id: slow-seed-vs-clones
    kind: descriptive
    statement: "Sexually dispersed yerba mate fruits are pyrenes with hard lignified endocarps and immature embryos (morphophysiological dormancy): fresh seeds without cold/moist stratification show 0% emergence even after acid soaks and require ~180 days of moist sand stratification (reaching 10.46% to 33% emergence in trials), driving commercial nurseries toward clonal mini-cuttings."
    quantity:
      property: seed_stratification_duration
      value: 180
      unit: days
    applicability:
      conditions: Seed propagation in nurseries vs. clonal propagation; excludes unstratified direct sowing.
    evidence:
    - source_id: winhelmann-2022-seed
      relation: supports
      locator: Abstract / Table 2 (180-day stratification)
    - source_id: embrapa-implantacao
      relation: supports
      locator: Propagation methods (p. 16)
  - id: smoke-pah-hot-drink-risk
    kind: descriptive
    statement: Traditional direct wood-smoke drum curing loads dry yerba mate with high polycyclic aromatic hydrocarbons (>25 to 603 ng/g benzo[a]pyrene; >150 to 2,230 ng/g PAH4 vs. 2.5 ng/g PAH4 in unsmoked/indirect-air samples), elevating human PAH biomarker metabolites comparable to smokers in heavy southern Brazilian drinkers—and regular hot mate drinking (>65 degC) is additionally classified IARC Group 2A (probably carcinogenic to humans) for thermal esophageal injury, so indirect unsmoked air drying and moderate sip temperatures (<65 degC) or cold tereré are safer options.
    applicability:
      conditions: Postharvest drying choice and human beverage consumption; dry leaves also carry oxalic acid up to 1.18 g/100 g and methylxanthines (8.7–17.5 mg/g caffeine).
    evidence:
    - source_id: oranuba-2019-pah
      relation: supports
      locator: PAH levels in smoked vs. non-smoked mate & IARC Group 2A
    - source_id: lopes-2018-mate-biomarker
      relation: supports
      locator: Rio Grande do Sul urinary PAH biomarkers (n=244)
    - source_id: awlqadr-2026-mate
      relation: supports
      locator: Phytochemistry, oxalic acid, & toxicological caution
---

# Yerba mate

<a id="identity"></a>
Yerba mate (*Ilex paraguariensis* A. St.-Hil., Aquifoliaceae; Portuguese *erva-mate*) is a subtropical evergreen tree reaching ~18 m wild (pruned to 3 to 6 m in groves) with serrate leaves (7 to 12 by 3 to 5 cm) and 4–5-seeded red berries, native across ~540,000 km² of southern Brazil, northeastern Argentina, and eastern Paraguay in 500 to 1,500 m Cfa/Cfb forest climates.[^grin-mate][^embrapa-implantacao][^awlqadr-2026-mate] It is distinct in ecology, seed dormancy, and curing from equatorial Amazonian *I. guayusa* and North American *I. vomitoria*.

<a id="dioecious-cultivars"></a>
Because *I. paraguariensis* is dioecious and unselected wild seed lots produce uneven canopies and bitter flavor variance, breeding programs pair progeny-tested seed populations (`Cambona 4` biclonal smooth-taste blend, `SCSBRS Caá-rari`) with vegetatively cloned cultivars (`BRS 408`, `BRS 409`, female `BRS BLD Aupaba`, female `BRS BLD Yari`) distributed via mini-cuttings.[^embrapa-cultivares][^embrapa-implantacao]

<a id="red-acid-clay-shade"></a>
Native stands colonize acidic, aluminum-rich deep red clay soils (Ultisols and red Oxisols with >=15% clay) in the *Araucaria* forest understory, avoiding shallow droughty ledges and waterlogged basins; however, cultivated yield still depends on subsoiled non-compacted rooting depth plus soil-test-guided macronutrients (N, P, K, Ca, Mg).[^embrapa-implantacao][^comolli-2024-mate] Extension models diverge cleanly on light intensity: intensive Brazilian Sistema Erva 20 warns that shade exceeding ~35% slows response and reduces yield (`BRS 408/409` peak at <=30% shade, while `BRS BLD Aupaba` drops from 25,000 to 15,000 kg/ha under 30–50% shade), whereas Misiones Ultisol/Oxisol agroforestry uses progressively thinned native timber canopies (>=50% PAR permeability) to cushion heat/drought (-20% vs. >30% monoculture loss in 2021–2022) and roughly halve insect pest damage.[^embrapa-implantacao][^embrapa-cultivares][^comolli-2024-mate]

<a id="slow-seed-vs-clones"></a>
Yerba mate seeds are encased inside hard lignified pyrenes with immature embryos (morphophysiological dormancy): direct-sown fresh seed gives 0% emergence even after acid scarification and requires roughly **180 days** of moist sand stratification (reaching 10.46% to 33% emergence), pushing professional nurseries toward uniform clonal mini-cuttings (*miniestaquia*).[^winhelmann-2022-seed][^embrapa-implantacao]

<a id="smoke-pah-hot-drink-risk"></a>
Curing involves quick thermal flame-blanching (*sapeco*) followed by drying: traditional direct wood-smoke drum kilns deposit high levels of carcinogenic polycyclic aromatic hydrocarbons (`>25 to 603 ng/g` benzo[a]pyrene; `>150 to 2,230 ng/g` PAH4 vs. `2.5 ng/g` PAH4 in unsmoked/indirectly dried batches), raising urinary PAH biomarkers in southern Brazilian mate drinkers to levels rivaling smokers.[^oranuba-2019-pah][^lopes-2018-mate-biomarker] Furthermore, regular very hot mate (`>65 °C`) carries IARC Group 2A esophageal risk, so unsmoked indirect-heat curing, cooler water (`<65 °C`), or cold *tereré* substantially lowers toxicant load (also note dry leaves contain caffeine `8.7–17.5 mg/g` and oxalic acid up to `1.18 g/100 g`).[^oranuba-2019-pah][^awlqadr-2026-mate]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Choose clonal mini-cutting cultivars (`BRS 408`, `BRS 409`, `BRS BLD Aupaba`, `BRS BLD Yari`) or progeny-tested seed lines (`Cambona 4`, `SCSBRS Caá-rari`) matching local Cfa/Cfb frost risk; see [Establish yerba mate](../procedures/establish-yerba-mate.md) |
| Site / Soil / pH | 500–1,500 m elevation, 1,500–2,000 mm rainfall; deep aerated clay soils (>=15% clay; Ultisols/red Oxisols); tolerates acidic pH + Al, yet amend N/P/K/Ca/Mg per soil test; maintain <=35% shade (high-yield sun/Erva 20) or >=50% PAR (agroforestry) |
| Planting / Spacing / Propagules | Plant 6–8 mo pots after subsoiling at `3 x 1.5 m` (4.5 m²/plant commercial standard) or `1.5 x 1.5 m` paired rows + 3 m alleys with nurse trees (`3,700 mate/ha`); stratify seed 180 days or root single-bud mini-cuttings; see [Establish yerba mate](../procedures/establish-yerba-mate.md) |
| Care / Pruning / Sanitation | Keep a 1 m weed-free circle around seedlings for 180 days (zero registered herbicides/fungicides); leave interrow cover intact and mow >=50 cm from trunks; use 5-stage pruning without winter frost exposure or excessive summer pruning |
| Diagnostics / Investigate | Watch spring/hot-season globose shoot galls (*Gyropsylla spegazziniana* ampola—avoid excess N & summer cuts), frass-plugged base tunnels (*Hedypathes betulinus*), nocturnal defoliation (*Thelosia camina*), and nursery collar collapse (*Rhizoctonia*/*Colletotrichum*); see [Harvest, sapeco, and cure yerba mate](../procedures/harvest-yerba-mate.md) |
| Harvest & Postharvest | Cut foliage every ~18 months avoiding summer/frost stress (target <=10% twigs for Argentine Pharmacopoeia; leaf-only >=1.0% caffeine EP); run *sapeco* blanching (60% -> 35% moisture) and prefer indirect clean-air drying (90–110 °C, 3 h -> ~6% moisture) over wood-smoke drums; see [Harvest, sapeco, and cure yerba mate](../procedures/harvest-yerba-mate.md) |
| Safety / Lookalikes | Avoid smoky PAH-laden direct-kiln mate and scalding water (>65 °C, IARC Group 2A); monitor total caffeine & oxalate (up to 1.18 g/100 g dry leaf) |
| Sources & Gaps | [Source inspection](../sources/yerba-mate-research.md) details nursery IBA contradictions, seed dormancy limits, agroforestry PAR thinning, and kiln PAH profiles |

Commercial lime/gypsum rate tables by base saturation, industrial *barbacuá* aging chambers, and Argentine clone catalogs remain outside this initial scope. No supplied field report is attached.

[^grin-mate]: [USDA-ARS GRIN-Global — Ilex paraguariensis A. St.-Hil.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19756).
[^embrapa-implantacao]: [Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf).
[^embrapa-cultivares]: [Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20](https://www.embrapa.br/en/web/florestas/erva-mate/cultivares).
[^comolli-2024-mate]: [Comolli et al. (2024) — Agroforestry with yerba mate in Misiones, Argentina Ultisol/Oxisol soils](https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1424174/pdf).
[^winhelmann-2022-seed]: [Winhelmann et al. (2022) — Pretreatments, stratification, and emergence of Ilex paraguariensis seeds](https://revistas.ufpr.br/floresta/article/download/80411/46235).
[^oranuba-2019-pah]: [Oranuba et al. (2019) — Polycyclic aromatic hydrocarbons in yerba mate and cancer risk review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6443446/).
[^lopes-2018-mate-biomarker]: [Lopes et al. (2018) — Exposure to PAHs from mate drinking in southern Brazil (n=244)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5835188/).
[^awlqadr-2026-mate]: [Awlqadr et al. (2026) — Phytochemical, nutritional, and toxicological profile of yerba mate](https://pmc.ncbi.nlm.nih.gov/articles/PMC13468038/).
