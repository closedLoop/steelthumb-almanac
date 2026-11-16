---
type: Crop
title: Guayusa
description: Humid Andean-Amazonian foothill evergreen caffeinated holly (Ilex guayusa) maintained clonally by stem cuttings and suckers under Kichwa chakra agroforestry shade for green-dried or hearth-dried leaf infusions.
status: draft
sources:
- id: grin-guayusa
  title: USDA-ARS GRIN-Global — Ilex guayusa Loes.
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=411941
- id: noriega-2025-guayusa
  title: Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/
- id: espinosa-2026-guayusa
  title: Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/
- id: alvarado-2025-guayusa
  title: Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon
  resource: https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf
- id: jeelani-2026-guayusa
  title: Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Guayusa (Ilex guayusa Loes., Aquifoliaceae; Kichwa wayusa, Shuar wais) is a large Amazonian-Andean foothill evergreen tree reaching 10 to 15 m in cultivation (and up to 25 m wild), bearing broad leathery leaves (15 to 21 cm by 5 to 7.5 cm) and green berries (~1 cm); unlike temperate-subtropical Ilex paraguariensis and North American Ilex vomitoria, guayusa is endemic to the humid western Amazon (primarily Ecuador, Colombia, Peru, and Acre, Brazil) and yields Ecuador roughly 98% of world supply.
    applicability:
      conditions: Western Amazonian foothill agroforestry and botanical taxonomy; never confuse wayusa with unrelated Solanaceae ritual plant chiriguayusa (Brunfelsia grandiflora).
    evidence:
    - source_id: grin-guayusa
      relation: supports
      locator: Taxon Ilex guayusa Loes. / Common Names / Distribution
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Botanical characterization / Global market
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Vernacular taxonomy separation
  - id: sterile-dioecious-cloning
    kind: descriptive
    statement: Although botanically dioecious, cultivated Ilex guayusa rarely flowers or sets fertile seed (documented seed germination around 14% alongside embryonic immaturity and pollinator scarcity from millennia of vegetative domestication), so producers propagate stands almost exclusively via clonal branch cuttings, suckers, or laboratory micropropagation.
    applicability:
      conditions: Domesticated Amazonian populations versus scarce wild fertile trees.
    evidence:
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Reproductive biology & propagation
    - source_id: alvarado-2025-guayusa
      relation: supports
      locator: Germplasm conservation / Seed limitation
  - id: humid-acidic-habitat
    kind: descriptive
    statement: Guayusa grows in perhumid equatorial climates averaging ~24 degC and 2,000 to 5,000 mm annual rainfall from 0 to 1,500 m asl (occasionally to 2,600 m), adapting to eroded acidic Amazonian sandy-loam soils (pH 4.3 to 5.0 with elevated aluminum) while performing best in fertile dark organic topsoil under multi-species agroforestry shade rather than barren yellow clay.
    quantity:
      property: soil_ph
      min: 4.3
      max: 5.0
      unit: pH
    applicability:
      conditions: Ecuadorian Amazonian and Andean foothill chakra soils; test soil heavy-metal burden on disturbed or mining-adjacent ground before food production.
    evidence:
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Agro-ecological parameters
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Chakra site and soil preferences
  - id: chakra-longevity-shade
    kind: descriptive
    statement: Managed within diverse 0.25 to 1.5 ha Kichwa chakras (50 to 90 companion species), guayusa shows high perennial durability (56 to 100+ years) and thrives under moderate filtered canopy—whereas farmers report slower early vigor and chlorosis in exposed full-sun monocultures and excessive moss/epiphyte fouling under overly dark adjacent trees.
    applicability:
      conditions: Tropical polyculture vs. open monoculture observation in Napo Province, Ecuador.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Agroforestry structure / Canopy & longevity
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Shade-regulated seedling growth
  - id: non-blanched-safety
    kind: descriptive
    statement: Unlike yerba mate's high-heat sapeco blanching and heavy-twig standards, commercial guayusa is processed similarly to green tea (cleaning, resting, controlled oven drying without official pharmacopeial standards yet) alongside traditional sun, indoor, or hearth-adjacent (tulpa) drying; moderate infusions are non-emetic (ritual Wayus vomiting arises from consuming ~2 L of hyper-concentrated decoctions plus mechanical throat purging), aqueous extracts hold EFSA Novel Food and FDA GRAS status, and raw concentrated ethanolic extracts show far higher bioassay cytotoxicity (LC50 300 ug/mL vs. >10,000 ug/mL aqueous).
    applicability:
      conditions: Food-grade herbal beverage vs. ethanolic dietary concentrates and open hearth-smoke hygiene caution.
    evidence:
    - source_id: jeelani-2026-guayusa
      relation: supports
      locator: Introduction / Regulatory & processing comparison
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Ethnopharmacology & acute toxicology
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Traditional drying methods
---

# Guayusa

<a id="identity"></a>
Guayusa (*Ilex guayusa* Loes., Aquifoliaceae; Kichwa *wayusa*, Shuar *wais*) is an evergreen tropical holly tree of the humid western Amazon Basin (Ecuador, Colombia, Peru, and Acre, Brazil) reaching 10 to 15 m in cultivation and up to 25 m wild, with broad leathery leaves (15 to 21 cm by 5 to 7.5 cm) and green 1 cm berries.[^grin-guayusa][^noriega-2025-guayusa] Ecuador generates roughly 98% of global supply.[^noriega-2025-guayusa] Keep nomenclature distinct from unrelated subtropical yerba mate (*I. paraguariensis*), North American yaupon holly (*I. vomitoria*), and Napo ritual lookalike *chiriguayusa* (*Brunfelsia grandiflora*, Solanaceae).[^espinosa-2026-guayusa]

<a id="sterile-dioecious-cloning"></a>
Even though *I. guayusa* is botanically dioecious, millennia of vegetative propagation combined with embryonic immaturity and pollinator scarcity have left cultivated trees nearly sterile—regional collections document sporadic flowering and roughly 14% seed germination—forcing propagation almost entirely onto clonal branch cuttings, basal suckers, or tissue-culture multiplication.[^noriega-2025-guayusa][^alvarado-2025-guayusa]

<a id="humid-acidic-habitat"></a>
Guayusa thrives at 0 to 1,500 m elevation (reaching 2,600 m in Andean valleys) under warm ~24 °C perhumid rainfall of 2,000 to 5,000 mm/year.[^noriega-2025-guayusa] While Amazonian sites feature weathered acidic sandy loams (**pH 4.3 to 5.0**) with elevated aluminum, growers actively prefer dark organic *chakra* topsoil over yellow clay and should screen disturbed soils for heavy-metal uptake.[^noriega-2025-guayusa][^espinosa-2026-guayusa]

<a id="chakra-longevity-shade"></a>
Grown in diversified 0.25 to 1.5 ha Kichwa *chakras* containing 50 to 90 useful species, guayusa persists for **56 to 100+ years**.[^espinosa-2026-guayusa] Moderate canopy shade supports early establishment and shoot branching,[^noriega-2025-guayusa] whereas Napo farmers associate full-sun monocultures with chlorosis and slow vigor, and overly dense neighboring shade with mossy/epiphyte trunk fouling.[^espinosa-2026-guayusa]

<a id="non-blanched-safety"></a>
Unlike yerba mate, guayusa has no pharmacopeial monograph yet, omits *sapeco* scorch-blanching in commercial lines, and follows a green-tea-style sequence (wash, short rest, controlled oven dry, macerate);[^jeelani-2026-guayusa] traditional households also sun-dry, air-dry threaded *sartas* garlands, or dry near a *tulpa* fire.[^espinosa-2026-guayusa] Moderate tea is non-emetic (ritual Achuar vomiting followed rapid ~2 L hyper-concentrated decoctions and manual purging to cap caffeine uptake), aqueous dried-leaf extracts hold EFSA Novel Food and FDA GRAS acceptance (rat LD50 >5,000 mg/kg), whereas crude ethanolic concentrates show substantially higher brine-shrimp cytotoxicity (`LC50 300 ug/mL` vs. `>10,000 ug/mL` aqueous).[^noriega-2025-guayusa][^jeelani-2026-guayusa]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select disease-free clonal woody branch cuttings (~35 cm) or basal suckers from verified *I. guayusa* mother trees (do not rely on scarce seed, ~14% germination); see [Establish guayusa](../procedures/establish-guayusa.md) |
| Site / Soil / pH | Tropical/Andean foothill climates (0–1,500 m, ~24 °C, 2,000–5,000 mm rain); acidic pH 4.3–5.0 sandy-loam tolerance, best in dark organic forest soils; avoid planting near agrochemical drift and test heavy metals on disturbed soils |
| Planting / Spacing / Propagules | Plant ~35 cm stem stakes or rooted clones year-round under moist filtered *chakra* shade; modeled commercial density ~625 plants/ha (4 x 4 m) vs. home corner/boundary placement accommodating extensive hard lateral roots; see [Establish guayusa](../procedures/establish-guayusa.md) |
| Care / Pruning / Sanitation | Weed manually by machete (zero herbicides on tea plots); balance mid-level agroforestry shade to encourage vegetative shoots without excessive moss buildup; prune crown heights to keep plucking reachable |
| Diagnostics / Investigate | Check sunny monoculture chlorosis vs. over-shaded mossy trunk/foliar epiphyte fouling; inspect rooting failures in ~50%-efficiency stem beds; verify dark large coriaceous leaf traits (15–21 cm) vs. *Brunfelsia*; see [Harvest and dry guayusa](../procedures/harvest-guayusa.md) |
| Harvest & Postharvest | First selective harvest 4–7 months to 1–3 years (then roughly every 4 months); pick clean mature dark-green morning leaves; choose clean ambient/green-tea oven drying (~4%–stable dry weight) or *sartas* loops rather than direct wood smoke; see [Harvest and dry guayusa](../procedures/harvest-guayusa.md) |
| Safety / Lookalikes | Do not confuse with *chiriguayusa* (*Brunfelsia grandiflora*); moderate tea is safe/non-emetic; aqueous extracts hold EFSA/FDA GRAS status, while high-dose concentrates & open hearth smoke carry toxicity/PAH caution |
| Sources & Gaps | [Source inspection](../sources/guayusa-research.md) records clonal banking needs, lacking pharmacopeial monograph, and unvalidated monoculture chlorosis physiology |

Controlled tropical fertigation schedules and exact quantitative *tulpa* hearth smoke PAH residue assays remain outside this initial scope. No supplied field report is attached.

[^grin-guayusa]: [USDA-ARS GRIN-Global — Ilex guayusa Loes.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=411941).
[^noriega-2025-guayusa]: [Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa](https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/).
[^espinosa-2026-guayusa]: [Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/).
[^alvarado-2025-guayusa]: [Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon](https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf).
[^jeelani-2026-guayusa]: [Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves](https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/).
