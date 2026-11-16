---
title: 'Guarana: Paullinia cupana'
type: Crop
status: draft
categories:
- herb-spice-flower
- crop
summary: Perennial Amazonian Sapindaceae woody climbing shrub grown in hot, humid, well-drained upland loam via clonal semi-herbaceous cuttings for caffeine-rich roasted seeds.
updated: '2026-11-14'
sources:
- id: npgs-grin-guarana
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Paullinia cupana Kunth'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27031
  license: Public Domain
- id: embrapa-sistema-2005
  title: 'Cultura do Guaranazeiro no Amazonas (4th ed., Sistemas de Produção 2)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf
  license: Institutional publication
- id: embrapa-rondonia-2011
  title: 'Instruções para o cultivo do guaranazeiro em Rondônia (Embrapa Folder)'
  resource: https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf
  license: Institutional publication
- id: embrapa-brasil50-2023
  title: 'Brasil em 50 Alimentos: Guaraná (Embrapa 2023)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf
  license: Institutional publication
- id: nascimento-2023-review
  title: 'Guarana propagation strategies: a review (Brazilian Journal of Biology)'
  resource: https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en
  license: CC-BY
- id: arruda-2007-cuttings
  title: 'Enraizamento de estacas herbáceas de guaranazeiro em diferentes substratos (Ciênc. agrotec. 31(1):236–241)'
  resource: https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt
  license: CC-BY
- id: bentes-2002-anthracnose
  title: 'Histologia da interação Colletotrichum guaranicola e Paullinia cupana var. sorbilis (Fitopatol. Bras.)'
  resource: https://www.scielo.br/j/fb/a/GscC6FzGPQTpBckw4SGMQFj/?lang=pt
  license: CC-BY
- id: nina-ufam-roasting
  title: 'Processos de secagem e torrefação na qualidade do pó de sementes de guaraná da cv. BRS Maués'
  resource: https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop:
    scientific_name: Paullinia cupana
    common_names:
    - Guarana
    - Brazilian guarana
    - Guaranazeiro
    family: Sapindaceae
    lifecycle: perennial
    growth_habit: woody-climbing-shrub
  claims:
  - id: guarana-identity-taxonomy
    kind: descriptive
    statement: Guarana is Paullinia cupana Kunth (Sapindaceae), a perennial allogamous woody climbing liana in forest habitat that is trained or managed as a spreading shrub in commercial Brazilian groves under P. cupana var. sorbilis (synonymized under P. cupana by some taxonomists).
    evidence:
    - source_id: npgs-grin-guarana
      relation: supports
    - source_id: nascimento-2023-review
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: supports
  - id: guarana-climate-range
    kind: descriptive
    statement: Optimal commercial growth requires hot, humid tropical upland conditions with mean annual temperature between 23 and 28 °C, around 80% relative humidity, and 1,500 to 3,000 mm annual rainfall punctuated by a defined dry period that triggers flowering.
    applies_when: Established groves in lowland tropical Amazonian, southern Bahian, or northern Mato Grosso growing regions.
    quantity:
      property: mean_annual_temperature
      unit: degC
      min: 23
      max: 28
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
    - source_id: nascimento-2023-review
      relation: supports
  - id: guarana-drainage-requirement
    kind: recommendation
    statement: Plant only on deep, stone-free, medium-to-clayey terra firme soils that never pool water around the root crown, because guarana dies rapidly upon root-zone waterlogging and shallow root hypoxia.
    applies_when: Site selection and planting-pit finishing in both nurseries and permanent groves.
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: arruda-2007-cuttings
      relation: supports
  - id: guarana-recalcitrant-seed-warning
    kind: descriptive
    statement: Guarana seeds are recalcitrant—they lose germination viability rapidly if desiccated or chilled—and even freshly stratified seeds germinate slowly and unevenly over 60 to 180 days because the embryo lacks an externally differentiated radicle at capsule split.
    applies_when: Seed collection from dehiscent capsules without specialized clonal mist nurseries.
    quantity:
      property: seed_germination_window
      unit: d
      min: 60
      max: 180
    evidence:
    - source_id: nascimento-2023-review
      relation: supports
    - source_id: arruda-2007-cuttings
      relation: supports
  - id: guarana-clonal-vs-seed-yield
    kind: recommendation
    statement: Commercial groves favor semi-herbaceous rooted cuttings of anthracnose-resistant Embrapa clones over unselected seed because clones establish in 7–9 months, fruit at year 2 with >95% year-4 survival, and yield 1.0–1.5 kg dry seed/plant/year from year 3 versus ~150–298 kg/ha national averages and ~20% year-4 survival in unselected seedling plots; however, anthracnose-resistant seed cultivar BRS-Noçoquém provides an accessible seed alternative despite a 12-month nursery cycle.
    applies_when: Propagator selection for Amazonian plantations with high Colletotrichum guaranicola pressure.
    quantity:
      property: clonal_dry_seed_yield_per_plant
      unit: kg/plant/yr
      min: 1.0
      max: 1.5
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: qualifies
  - id: guarana-spacing-and-pitting
    kind: recommendation
    statement: Space permanent plants at 5 × 5 m (400 plants/ha) in pits measuring 40 × 40 × 40 cm prepared 30 days early and mounded flush or slightly proud of grade to prevent rain pooling.
    applies_when: Field establishment on flat well-drained or terraced sloping capoeira land.
    quantity:
      property: field_spacing
      unit: m
      value: 5
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
  - id: guarana-goblet-pruning
    kind: recommendation
    statement: Perform a cleaning prune right after harvest (January–February) to clear dead wood and exhausted fruiting laterals, followed by a fruiting prune between mid-April and mid-May that removes 50% of shoots and shortens the remaining shoots by 50% into an open goblet shape, shedding susceptible immature flush before wet-season anthracnose peaks.
    applies_when: Producing groves in seasonal Amazonian rainfall regimes.
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
  - id: guarana-diagnostic-differentiation
    kind: descriptive
    statement: Separate Colletotrichum guaranicola anthracnose (circular-to-elliptic necrotic lesions and vein-curling distortion strictly on immature young leaves, appearing 5–7 days after inoculation) from Liothrips adisi thrips (distortion plus deformed young fruit and shoot tips on dry-season flush), Fusarium decemcellulare superbrotamento (clustered witches'-broom shoot/inflorescence proliferation halting flowering), and Ganoderma philippii red root rot (unilateral then total canopy yellowing with reddish-brown root/collar necrosis tracing to buried decaying stumps).
    applies_when: Routine weekly nursery and monthly grove scouting.
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: bentes-2002-anthracnose
      relation: supports
  - id: guarana-harvest-roasting-caffeine
    kind: descriptive
    statement: Hand-pick dehiscent capsules twice weekly (or whole clusters once at least 50% of capsules split), ferment under clean covered conditions up to 3 days to loosen the white aril and shell, wash and sieve-grade (6 mm), then slow-roast 4–5 h in clay pans or ~3.5 h in metal pans to the audible crack ('ponto de estalo') at 5–7% moisture for extract grades (8–12% for bastão sticks); seeds contain 2–6% caffeine (roughly double to triple coffee), requiring labeled stimulant caution.
    quantity:
      property: seed_caffeine_concentration
      unit: '% dry_weight'
      min: 2
      max: 6
    evidence:
    - source_id: embrapa-rondonia-2011
      relation: supports
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: supports
    - source_id: nina-ufam-roasting
      relation: supports
---

# Guarana (*Paullinia cupana*)

Guarana is an Amazonian Sapindaceae woody climber managed in commercial Brazilian cultivation as a multi-stemmed, goblet-pruned shrub grown exclusively for its high-caffeine seeds. Unlike orthodox temperate crops, guarana presents two tightly linked horticultural bottlenecks: **recalcitrant seeds** that rapidly lose viability if dried or chilled and emerge slowly over two to six months, and severe **allogamous segregation plus anthracnose mortality** in unselected seed plantations.

## Quick Reference

| Area | Baseline Guidance |
| :--- | :--- |
| **Material** | Selected anthracnose-resistant Embrapa clones (`BRS-Amazonas`, `BRS-Maués`, `BRS-CG611`, `BRS-CG648`, `BRS-CG882`, `BRS-CG612`) via single-node semi-herbaceous cuttings; seed cultivar `BRS-Noçoquém` when mist propagation is unavailable. |
| **Site / Soil / pH** | 23–28 °C mean annual temperature, ~80% RH, 1,500–3,000 mm/yr rainfall with a defined dry season to trigger flowering; deep, stone-free sandy-clay *terra firme* loam with rapid internal drainage (no flooding or surface water pooling). Exact soil pH bounds remain an evidence gap in primary manuals. |
| **Planting / Spacing** | Establish during peak rains (Dec–Mar) on overcast days at 5 × 5 m (400 plants/ha) in 40 × 40 × 40 cm pits amended 30 days ahead and mounded flush with grade; shade newly set transplants with 3 crossed 1-m palm fronds (1 east, 2 west). |
| **Fertility & Pruning** | Split N-P-K-Mg-B-Zn fertilization in Jan (post-cleaning prune), Apr (post-fruiting prune), and May (pre-flowering). Cleaning prune Jan–Feb; heavy goblet fruiting prune mid-Apr to mid-May removing 50% of shoots and cutting remaining shoots back 50%. |
| **Diagnostics / Investigate** | **Young-leaf necrotic spots + curling (mature leaves spared):** *Colletotrichum guaranicola* anthracnose. **Inflorescence drying + deformed young fruits/leaves in dry season:** *Liothrips adisi* thrips. **Dense witches'-broom shoots suppressing bloom:** *Fusarium decemcellulare* (`superbrotamento`) — prune 10 cm below affected node. **One-sided yellowing + red-brown collar rot near old stumps:** *Ganoderma philippii* — uproot and burn. |
| **Harvest & Storage** | Pick ripe yellow-to-red dehiscent capsules twice weekly once ≥50% of cluster capsules split; clean heap-ferment ≤3 days, depulp white aril, wash, sieve at 6 mm, and slow-roast 3.5–5 h to crack (`5–7%` moisture for extract/rama; `8–12%` for `bastão`). Store cooled roasted seed in aerated jute/natural-fiber sacks up to 18 months. |
| **Safety / Quality** | Seeds contain **2%–6% natural caffeine** (~2–3× roasted *Coffea* beans) plus theobromine and theophylline. Ferment on clean cement/tile floors enclosed from animals to avoid filth contamination; label stimulant dosage clearly and avoid scorching in metal roasting pans. |
| **Sources & Gaps** | Anchored on Embrapa Amazônia Ocidental (2005, 2011, 2023), SciELO Brazil propagation/pathology studies, UFAM roasting research, and USDA-ARS NPGS GRIN. Optimal soil pH targets and non-chemical mist/biocontrol thrips thresholds remain gaps. See [Guarana Research Sources](../sources/guarana-research.md). |

## Identity & Botanical Context

<a id="guarana-identity-taxonomy"></a>
Guarana is *Paullinia cupana* Kunth in the soapberry family Sapindaceae, domesticated along the Madeira–Tapajós interfluve by the Sateré-Mawé indigenous people, who transformed a sprawling forest liana into a manageable cultivated shrub and created smoke-dried *bastão* paste processing [^npgs-grin-guarana] [^nascimento-2023-review] [^embrapa-brasil50-2023]. Horticultural and Brazilian breeding literature routinely separates Brazilian *P. cupana* var. *sorbilis* (Mart.) Ducke (`2n = 210` polyploid) from tendril-bearing Upper Orinoco populations in Venezuela and Colombia (*P. cupana* var. *typica*), whereas USDA GRIN treats var. *sorbilis* as a taxonomic synonym of *P. cupana* [^npgs-grin-guarana] [^nascimento-2023-review].

## Climate, Soil & Seed Recalcitrance Constraints

<a id="guarana-climate-range"></a>
Guarana thrives in hot, humid lowland tropics averaging 23–28 °C with roughly 80% relative humidity and 1,500–3,000 mm annual precipitation, provided a distinct dry season occurs mid-year (July–September in central Amazonas) to synchronize flowering [^embrapa-sistema-2005] [^embrapa-rondonia-2011] [^nascimento-2023-review]. Commercial groves concentrate in Amazonas, Bahia, Rondônia, Mato Grosso, Pará, and Acre [^embrapa-brasil50-2023] [^nascimento-2023-review].

<a id="guarana-drainage-requirement"></a>
Soil physical drainage outweighs almost every other site trait. Groves require deep, stone-free, medium-to-clayey *terra firme* upland soils on flat or gently sloping ground; the plant dies rapidly if standing water accumulates at the collar, and cutting roots suffer hypoxic paralysis in dense, poorly aerated media [^embrapa-sistema-2005] [^arruda-2007-cuttings]. Previously cleared secondary regrowth (*capoeira*) or old pasture—ripped to break compaction layers and cleared of decaying forest stumps that harbor *Ganoderma*—is strongly preferred over primary forest [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

<a id="guarana-recalcitrant-seed-warning"></a>
**Recalcitrant seed limitation:** Unlike storable agronomic seeds, guarana seeds are **recalcitrant**—they cannot survive significant desiccation or low-temperature cold storage and rapidly lose germination capacity after leaving the capsule [^arruda-2007-cuttings] [^nascimento-2023-review]. Even when depulped and stratified immediately after harvest, germination starts around 60–67 days and drags out unevenly to 177–180 days (faster in sawdust at 40–70 days than sand at 90–150 days) because the embryo lacks a differentiated radicle at harvest [^nascimento-2023-review]. Combined with insect-pollinated allogamy, traditional unselected seed plots produce uneven plants averaging just ~150 g dry seed/plant/year (~150 kg/ha in Amazonas), lose ~80% of stands to disease by year 4, and wait 4 years to begin bearing [^embrapa-sistema-2005] [^arruda-2007-cuttings] [^nascimento-2023-review].

<a id="guarana-clonal-vs-seed-yield"></a>
To overcome both seed recalcitrance and anthracnose devastation, Embrapa recommends semi-herbaceous clonal cuttings of resistant cultivars such as `BRS-Amazonas`, `BRS-Maués`, `BRS-CG611`, `BRS-CG648`, `BRS-CG882`, and `BRS-CG612`, which finish nursery rooting in 7–9 months (versus ≥12 months from seed), maintain >95% field survival at year 4, start fruiting in year 2, and average 1.0–1.5 kg/plant/year from year 3 onward [^embrapa-sistema-2005] [^embrapa-rondonia-2011]. In late 2021 Embrapa also released `BRS-Noçoquém`, the first anthracnose-resistant **seed-propagated** cultivar, offering smallholders a lower-cost establishment option where mist nurseries are unavailable, while still requiring a ~12-month nursery period [^embrapa-brasil50-2023] [^nascimento-2023-review].

## Linked Field Procedures

- [Establish Guarana](../procedures/establish-guarana.md) — covers clonal mist nursery substrate (`4:1` forest topsoil:sand or poultry-manure + sieved charcoal), `2,000 ppm` IBA debate, 90-day intermittent misting, 40 cm pit prep, and initial palm-frond shading.
- [Harvest and Process Guarana](../procedures/harvest-guarana.md) — covers twice-weekly dehiscent pod picking, clean ≤3-day aril fermentation, 6 mm washing/sieving, clay vs. metal roasting, bastão vs. extract moisture targets, and jute-sack storage.

## Orchard Care, Pruning & Diagnostics

<a id="guarana-spacing-and-pitting"></a>
Standard orchard geometry uses 5 × 5 m spacing (400 plants/ha) with 40 × 40 × 40 cm pits excavated and backfilled 30 days ahead of rainy-season planting, keeping the top of the nursery root ball level with surrounding soil and avoiding depressed "basins" that trap rainwater [^embrapa-sistema-2005] [^embrapa-rondonia-2011]. Maintain a shallow hand-weeded or mulched ring (`coroamento`, keeping mulch off the woody stem) around young plants for the first two years while mowing or intercropping between rows so weeds stay ≤40 cm without cutting shallow feeder roots [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

<a id="guarana-goblet-pruning"></a>
Mature canopy architecture relies on two distinct annual prunes matched to Amazonian wet–dry cycles:
1. **Cleaning prune (January–February, immediately after harvest):** Cut out dead, broken, diseased, and ground-dragging shoots plus spent floral rachises and leftover capsules; head back overly long vegetative runners by one-third to keep alleyways open [^embrapa-sistema-2005] [^embrapa-rondonia-2011].
2. **Fruiting prune (mid-April to mid-May):** Remove basal skirt growth first, thin 50% of all new shoots, and cut back the remaining shoots by 50%—removing succulent tips—so the canopy forms an open **goblet (`formato de taça`)** that synchronizes new flush during drier weather less conducive to anthracnose and makes harvesting accessible [^embrapa-sistema-2005] [^embrapa-rondonia-2011].

<a id="guarana-diagnostic-differentiation"></a>
Accurate field scouting separates four major disorders:
- **Anthracnose (*Colletotrichum guaranicola*):** Attacks *only* young expanding leaves (mature foliage is resistant), producing circular-to-elliptic necrotic lesions that curl and deform leaflets along veins (`5–7 days` post-infection) and eventually causing dieback [^embrapa-sistema-2005] [^bentes-2002-anthracnose]. Scout susceptible clones weekly after pruning; resistant `BRS` clones delay parenchymal colonization by ~48 hours and require little or no fungicide [^bentes-2002-anthracnose] [^embrapa-sistema-2005].
- **Guarana thrips (*Liothrips adisi*):** Multiplies rapidly at dry-season onset on the undersides of tender shoots, inflorescences, and young fruits, causing premature flower drying, scarred deformed capsules, and defoliation rather than isolated leaf lesions [^embrapa-sistema-2005]. Time any approved foliar applications after 16:00 when bee pollinators are absent [^embrapa-sistema-2005].
- **Witches'-broom / *Superbrotamento* (*Fusarium decemcellulare*):** Induces tight, abnormal clusters of repeated vegetative shoots or malformed floral buds that almost completely prevent flowering [^embrapa-sistema-2005]. Inspect every 30 days from February through September and prune out green affected shoots at least **10 cm below** the lowest symptomatic bud, removing prunings from the grove [^embrapa-sistema-2005].
- **Red root rot (*Ganoderma philippii*):** Causes one-sided canopy yellowing progressing to total wilting alongside reddish-brown root/collar necrosis when roots contact buried colonized forest wood; uproot and burn infected trees, do not replant the same hole, and never wound roots or collars during weeding [^embrapa-sistema-2005].

## Harvest, Roasting & Stimulant Safety

<a id="guarana-harvest-roasting-caffeine"></a>
Guarana capsules ripen unevenly on each cluster, shifting from green to yellow-orange or bright red and splitting along one to three valves to expose glossy black seeds partly wrapped in a bright white aril ("human eye" appearance) [^embrapa-sistema-2005] [^embrapa-brasil50-2023]. Left too long after dehiscence, seeds drop to wet soil and spoil, requiring twice-weekly harvest passes [^embrapa-sistema-2005].

Processing separates the pericarp and slippery white aril via up to 3 days of clean heap fermentation and water washing, size-grades at 6 mm, and then slow-roasts in clay or iron pans to **5–7% moisture** (for commercial extract/`rama`) or **8–12%** (for traditional Sateré-Mawé smoke-dried *bastão* bars) [^embrapa-sistema-2005] [^nina-ufam-roasting]. Seeds typically contain **2%–6% caffeine** (often 3.5%–4%, roughly 2–3× *Coffea* beans) along with trace theobromine, theophylline, and condensed catechins/polyphenols; caffeine remains thermally stable under clay or iron roasting, whereas excess solar drying leaves undesirable residual moisture [^embrapa-rondonia-2011] [^embrapa-brasil50-2023] [^nina-ufam-roasting].

[^npgs-grin-guarana]: USDA-ARS NPGS GRIN-Global — *Paullinia cupana* Kunth ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27031))
[^embrapa-sistema-2005]: Pereira JCR (ed.) 2005 — *Cultura do Guaranazeiro no Amazonas* (4th ed., Embrapa Amazônia Ocidental) ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf))
[^embrapa-rondonia-2011]: Costa & Ferreira 2011 — *Instruções para o cultivo do guaranazeiro em Rondônia* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf))
[^embrapa-brasil50-2023]: Embrapa 2023 — *Brasil em 50 Alimentos: Guaraná* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf))
[^nascimento-2023-review]: Nascimento et al. — *Guarana propagation strategies: a review* ([scielo.br](https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en))
[^arruda-2007-cuttings]: Arruda et al. 2007 — *Enraizamento de estacas herbáceas de guaranazeiro* ([scielo.br](https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt))
[^bentes-2002-anthracnose]: Bentes & Matsuoka 2002 — *Histologia da interação Colletotrichum guaranicola e Paullinia cupana* ([scielo.br](https://www.scielo.br/j/fb/a/GscC6FzGPQTpBckw4SGMQFj/?lang=pt))
[^nina-ufam-roasting]: Nina et al. UFAM/Embrapa — *Processos de secagem e torrefação na qualidade do pó de sementes de guaraná cv. BRS Maués* ([alice.cnptia.embrapa.br](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf))
