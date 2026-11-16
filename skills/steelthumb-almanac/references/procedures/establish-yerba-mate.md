---
type: Procedure
title: 'Establish yerba mate: stratified seed vs. mini-cuttings, deep clay prep, and shade spacing'
description: Propagate yerba mate by 180-day moist sand seed stratification or single-bud clonal mini-cuttings (contrasting juvenile hormone omission against serial mature rejuvenation), subsoil red clay sites, plant in sun or thinned agroforestry alleys, and control weeds without herbicides.
status: draft
sources:
- id: winhelmann-2022-seed
  title: Winhelmann et al. (2022) — Pretreatments, stratification, and emergence of Ilex paraguariensis seeds
  resource: https://revistas.ufpr.br/floresta/article/download/80411/46235
- id: pimentel-ufsm-cuttings
  title: Pimentel et al. — Mini-cutting propagation and IBA response in Ilex paraguariensis clones
  resource: https://www.scielo.br/j/babt/a/SZ36MBMnvC68WG6LkQcBdDP/?lang=en
- id: duarte-2025-rejuvenation
  title: Duarte et al. (2025) — Rejuvenation of mature Ilex paraguariensis through serial rooted cuttings
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12157841/
- id: embrapa-implantacao
  title: Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf
- id: embrapa-cultivares
  title: Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20
  resource: https://www.embrapa.br/en/web/florestas/erva-mate/cultivares
- id: embrapa-pragas
  title: Embrapa Florestas / SENAR-PR (2023) — Controle de plantas daninhas, pragas e doenças em erva-mate
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160218/1/EmbrapaFlorestas-Senar-2023-PlantasDaninhasPragasDoencasErvaMate.pdf
- id: comolli-2024-mate
  title: Comolli et al. (2024) — Agroforestry with yerba mate in Misiones, Argentina Ultisol/Oxisol soils
  resource: https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1424174/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-stratification
    kind: recommendation
    statement: When raising seedlings from ripe abscised fruit, wash off pulp, discard ~10% floating empty pyrenes in water, and cold/moist-stratify seed in drained sand (or sand buried ~20 cm in acidic well-drained soil) for 180 days before sowing—skipping short 90-day stratifications (0% emergence) and expecting 10.46% emergence from plain sand up to 33% after pH-sequenced digestive-acid pretreatments.
    quantity:
      property: stratification_period
      value: 180
      unit: days
    applicability:
      conditions: Sexual nursery propagation from stored or fresh seed pyrenes; sterile nursery substrates and 1% NaOCl/hot-water tube sanitation cut Rhizoctonia damping-off.
    evidence:
    - source_id: winhelmann-2022-seed
      relation: supports
      locator: Materials & Results Table 2 (180-day germination)
    - source_id: embrapa-pragas
      relation: supports
      locator: Tombamento / Viveiro hygiene (p. 23)
  - id: clonal-minicuttings
    kind: recommendation
    statement: Multiply elite cultivars faster and more uniformly via single-bud mini-cuttings (~2.0 cm, one halved leaf) set in 1:1:1 pine bark:vermiculite:coarse sand under ~85% RH intermittent mist (rooting 2.5–63.4% across clones)—noting UFSM trials advise omitting 2,000 mg/L IBA on responsive minigarden shoots because untreated functional roots match survival at lower cost, whereas mature field mother trees that resist rooting benefit from serial autumn softwood cycles (S1 to S4 raising rooting from 77.5% to 97.5% under experimental IBA+quercetin).
    quantity:
      property: minicutting_length
      value: 2.0
      unit: cm
    applicability:
      conditions: Clonal mini-garden production vs. rejuvenating recalcitrant adult field genotypes.
    evidence:
    - source_id: pimentel-ufsm-cuttings
      relation: supports
      locator: Abstract / Results (hormone omission recommendation)
    - source_id: duarte-2025-rejuvenation
      relation: supports
      locator: Results Fig. 2 (S1–S4 serial rejuvenation)
    - source_id: embrapa-implantacao
      relation: supports
      locator: Miniestaquia summary (p. 16)
  - id: soil-subsoil-planting
    kind: recommendation
    statement: Select deep non-compacted clay sites (>=15% clay, avoiding shallow drought ridges and low waterlogged basins), subsoil compacted Ultisols/Oxisols before transplanting 6–8 month potted stock, and apply fertilizer based on soil tests (remembering ~50 kg NPK leaves per 1,000 kg harvested leaf in agroforestry exports).
    applicability:
      conditions: Preparing South American red clay Ultisol/Oxisol plantations vs. forest-enrichment adensamento rows.
    evidence:
    - source_id: embrapa-implantacao
      relation: supports
      locator: Solos & Planejamento (pp. 14–15)
    - source_id: comolli-2024-mate
      relation: supports
      locator: Subsoiling, potting age, & NPK nutrient export
  - id: spacing-and-canopy-shade
    kind: recommendation
    statement: Space clonal Sistema Erva 20 groves at 3.0 x 1.5 m (4.5 m2/plant) in full sun or light shade <=30%–35% for peak leaf tonnage, OR lay out agroforestry lots in 1.5 x 1.5 m five-row blocks alternating with 3 m alleys (3,700 mate plants/ha) under companion trees pruned high (>4.5 m) and progressively thinned from 741 down to 123 trees/ha to sustain >=50% PAR light permeability.
    quantity:
      property: erva20_area_per_plant
      value: 4.5
      unit: m2
    applicability:
      conditions: Intensive monoculture/light-shade spacing vs. Misiones high-density timber agroforestry layout.
    evidence:
    - source_id: embrapa-cultivares
      relation: supports
      locator: BRS 408/409/Aupaba/Yari spacing specs
    - source_id: embrapa-implantacao
      relation: supports
      locator: Cultivation systems & >35% shade yield caution (p. 8)
    - source_id: comolli-2024-mate
      relation: supports
      locator: Agroforestry layout, thinning, & >=50% PAR
  - id: herbicide-free-weeding
    kind: recommendation
    statement: Maintain a 1 m diameter weed-free ring (coroamento) by hoeing or mulching around young transplants for the first 180 days, then cut weeds at least twice yearly while leaving interrow cover intact (never exposing bare soil to erosion) and keeping brushcutters >=50 cm from trunks—never apply herbicides, as none are registered for yerba mate in Brazil.
    quantity:
      property: seedling_weed_free_ring
      value: 1.0
      unit: m
    applicability:
      conditions: Newly planted field survival vs. herbicide prohibition in Brazilian production.
    evidence:
    - source_id: embrapa-pragas
      relation: supports
      locator: Controle de plantas daninhas (pp. 9–14)
  relations:
  - predicate: applies_to
    target: /crops/yerba-mate.md
---

# Establish yerba mate: stratified seed vs. mini-cuttings, deep clay prep, and shade spacing

Establish verified [yerba mate](../crops/yerba-mate.md) stock in deep, well-drained red clay soils—either from 180-day stratified seed in sanitized nurseries or uniform clonal mini-cuttings—without exposing soil or applying unregistered herbicides.

## Propagation: seed stratification vs. clonal mini-cuttings

<a id="seed-stratification"></a>
For seed production from ripe abscised fruit, macerate pulp under water, discard ~10% floating empty seeds, and moist-stratify in drained sand (or sand buried ~20 cm deep in acidic soil) for **180 days** (90-day lots yield 0%, while 180 days deliver 10.46% in plain sand, 19.28% buried, and up to 33% following neutral+acid bird-gut pretreatments).[^winhelmann-2022-seed] Disinfect reusable nursery tubes in 1% sodium hypochlorite for >=2 h (or 70 °C/3 min or 80 °C/30 s water) with sterile substrate to prevent *Rhizoctonia* damping-off.[^embrapa-pragas]

<a id="clonal-minicuttings"></a>
For genetic uniformity, propagate clonal cultivars using single-bud mini-cuttings (**2.0 cm** stem, one halved leaf) rooted in 1:1:1 pine bark:vermiculite:coarse sand under ~85% RH intermittent mist.[^pimentel-ufsm-cuttings][^embrapa-implantacao] On established clonal mini-gardens, UFSM trials advise omitting 2,000 mg/L IBA because untreated cuttings root functionally (`2.5–63.4%` clone-dependent) with equal field survival at lower cost; conversely, when domesticating stubborn mature adult mother trees, 4 cycles of serial softwood autumn cuttings (S1 to S4 with 20 mM IBA + 500 uM quercetin in research plots) lifted rooting from 77.5% to 97.5% and slashed leaf drop from 40.9% to 5%.[^pimentel-ufsm-cuttings][^duarte-2025-rejuvenation]

## Site prep, agroforestry shade, and weed-free establishment

<a id="soil-subsoil-planting"></a>
Avoid shallow drought-prone ridges and soggy low hollows; select aerated deep red Ultisols/Oxisols (>=15% clay), subsoil compacted hardpans before planting 6–8 month potted stock, and budget soil-test-guided macronutrients (~50 kg NPK exports per 1,000 kg harvested leaf).[^embrapa-implantacao][^comolli-2024-mate]

<a id="spacing-and-canopy-shade"></a>
Match plant geometry and canopy light to your system: plant Sistema Erva 20 clonal lines at `3.0 x 1.5 m` (**4.5 m2/plant**) under full sun or <=30–35% shade for maximum per-hectare yield (`18,000–25,000 kg/ha`), OR establish drought-resilient agroforestry belts in five paired `1.5 x 1.5 m` rows with 3 m alleys (`3,700 mate plants/ha`) beneath native trees thinned from `741 -> 246 -> 123 trees/ha` and high-pruned (>4.5 m) to preserve `>=50% PAR`.[^embrapa-cultivares][^embrapa-implantacao][^comolli-2024-mate]

<a id="herbicide-free-weeding"></a>
Because zero synthetic herbicides are registered for Brazilian *erva-mate*, hoe or mulch a **1.0 m** diameter weed-free ring (*coroamento*) around every transplant for **180 days**, maintain >=2 annual cuts thereafter keeping machines >=50 cm clear of bark, and retain interrow living mulch/spontaneous vegetation to curb erosion and shelter beneficial insects.[^embrapa-pragas]

[^winhelmann-2022-seed]: [Winhelmann et al. (2022) — Pretreatments, stratification, and emergence of Ilex paraguariensis seeds](https://revistas.ufpr.br/floresta/article/download/80411/46235).
[^pimentel-ufsm-cuttings]: [Pimentel et al. — Mini-cutting propagation and IBA response in Ilex paraguariensis clones](https://www.scielo.br/j/babt/a/SZ36MBMnvC68WG6LkQcBdDP/?lang=en).
[^duarte-2025-rejuvenation]: [Duarte et al. (2025) — Rejuvenation of mature Ilex paraguariensis through serial rooted cuttings](https://pmc.ncbi.nlm.nih.gov/articles/PMC12157841/).
[^embrapa-implantacao]: [Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf).
[^embrapa-cultivares]: [Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20](https://www.embrapa.br/en/web/florestas/erva-mate/cultivares).
[^embrapa-pragas]: [Embrapa Florestas / SENAR-PR (2023) — Controle de plantas daninhas, pragas e doenças em erva-mate](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160218/1/EmbrapaFlorestas-Senar-2023-PlantasDaninhasPragasDoencasErvaMate.pdf).
[^comolli-2024-mate]: [Comolli et al. (2024) — Agroforestry with yerba mate in Misiones, Argentina Ultisol/Oxisol soils](https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1424174/pdf).
