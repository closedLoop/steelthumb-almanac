---
type: Crop
title: Yaupon holly
description: Drought-, flood-, and salt-hardy North American native evergreen caffeinated holly (Ilex vomitoria) grown for edible roasted or green leaf tea while excluding toxic berries and ornamental non-yaupon hollies.
status: draft
sources:
- id: grin-yaupon
  title: USDA-ARS GRIN-Global — Ilex vomitoria Aiton
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19791
- id: usda-pg-yaupon
  title: USDA-NRCS Plant Guide — Yaupon (Ilex vomitoria Ait.)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_ilvo.pdf
- id: usda-fs-yaupon
  title: USDA-NRCS Plant Fact Sheet — Yaupon (Ilex vomitoria Ait.)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/factsheet/pdf/fs_ilvo.pdf
- id: ncsu-yaupon
  title: NC State Extension Gardener Plant Toolbox — Ilex vomitoria
  resource: https://plants.ces.ncsu.edu/plants/ilex-vomitoria/
- id: uf-yaupon-orn
  title: UF/IFAS Gardening Solutions — Yaupon Holly
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/shrubs/yaupon-holly/
- id: uf-yaupon-tea
  title: UF/IFAS Gardening Solutions — Yaupon Holly Tea
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/yaupon-holly-tea/
- id: uf-eny2054
  title: UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use
  resource: https://journals.flvc.org/edis/en/article/download/121727/127435
- id: clemson-holly
  title: Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina
  resource: https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Yaupon holly (Ilex vomitoria Aiton, Aquifoliaceae) is a broadband evergreen shrub or small tree to 8 m (up to 30 ft) native to the southeastern United States (Coastal Plain to Oklahoma and Texas) and southern Mexico, and is the only native North American plant documented to contain caffeine—botanically distinct from South American yerba mate (Ilex paraguariensis) and Amazonian guayusa (Ilex guayusa).
    applicability:
      conditions: Cultivated and native North American tea/ornamental stands; slight scalloped-crenate leaf margins (1 to 2.5 cm long) separate yaupon from smooth-margined invasive Chinese privet (Ligustrum sinense).
    evidence:
    - source_id: grin-yaupon
      relation: supports
      locator: Taxon Ilex vomitoria Aiton / Distribution
    - source_id: usda-pg-yaupon
      relation: supports
      locator: Description / General
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Description and Adaptation
  - id: dioecious-cultivars
    kind: descriptive
    statement: Ilex vomitoria is dioecious, bearing spring greenish-white flowers (March to May on year-old wood) in male clusters versus solitary or paired female flowers, so both male and synchronized female plants are needed for berry set; leaf tea producers use upright forms as well as dwarf selections (including cultivar Nana, noted for tea antioxidant potential matching green tea caffeine, psyllid avoidance, and nematode tolerance) or weeping cultivars.
    applicability:
      conditions: Cultivar choice for leaf harvest versus ornamental fruiting screens; large types reach 15 to 25 ft tall and wide after about 10 years.
    evidence:
    - source_id: usda-pg-yaupon
      relation: supports
      locator: Description
    - source_id: ncsu-yaupon
      relation: supports
      locator: Description / Cultivars
    - source_id: uf-yaupon-orn
      relation: supports
      locator: Varieties and Form
    - source_id: uf-yaupon-tea
      relation: supports
      locator: Making Tea
    - source_id: uf-eny2054
      relation: supports
      locator: Pests and cultivars
  - id: site-soil-tolerance
    kind: descriptive
    statement: Yaupon holly thrives from full sun to deep shade across diverse textures with a USDA-NRCS adapted soil range of pH 4.5 to 7.0 (favoring well-drained sandy soils), while NC State Extension also documents survival across acidic (<6.0), neutral (6.0–8.0), and alkaline (>8.0) landscape soils alongside high tolerance to drought, salt spray, occasional flooding, black root rot (Thielaviopsis basicola), and Phytophthora root rot.
    quantity:
      property: soil_ph_adapted
      min: 4.5
      max: 7.0
      unit: pH
    applicability:
      conditions: NRCS soil-adaptation benchmark in southeastern US habitats versus broader horticultural survival in alkaline soils reported by NC State.
    evidence:
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Description and Adaptation
    - source_id: ncsu-yaupon
      relation: qualifies
      locator: Landscape attributes / Resistance
    - source_id: clemson-holly
      relation: supports
      locator: Black Root Rot / Resistant Varieties
  - id: toxic-berries-misnomer
    kind: descriptive
    statement: While moderate infusions of roasted or green yaupon leaves do not induce vomiting—the specific epithet vomitoria is a historical misnomer rooted in Indigenous black drink ceremonies where copious intake triggered ritual purging—the translucent red (or orange/yellow on certain female forms) berries are poisonous to humans and mammals due to illicin, saponins, and triterpenoids causing nausea, vomiting, and diarrhea; never brew berries or substitute non-yaupon native hollies.
    applicability:
      conditions: Human beverage harvest vs. vertebrate toxicity risk; common name 'winterberry' in GRIN literature also overlaps confusingly with non-caffeinated Ilex verticillata.
    evidence:
    - source_id: usda-pg-yaupon
      relation: supports
      locator: Caution / Ethnobotanic
    - source_id: ncsu-yaupon
      relation: supports
      locator: Poison Part / Symptoms / History
    - source_id: uf-yaupon-tea
      relation: supports
      locator: Introduction / Making Tea
    - source_id: grin-yaupon
      relation: supports
      locator: Common Names / Economic Uses
  - id: flammability-hazard
    kind: recommendation
    statement: Because yaupon holly carries a high landscape flammability rating, do not plant shrubs inside home defensible-space zones, and recognize that surface fire suppresses understory stands while cutting trunks without sucker management stimulates dense root-suckered thickets.
    applicability:
      conditions: Residential wildfire safety vs. thicket control after pruning or clearing.
    evidence:
    - source_id: ncsu-yaupon
      relation: supports
      locator: Fire Risk / Description
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Description and Adaptation / Management
---

# Yaupon holly

<a id="identity"></a>
Yaupon holly (*Ilex vomitoria* Aiton, Aquifoliaceae) is a broadleaf evergreen shrub or small tree reaching 8 m (up to 30 ft in ideal sites) native across the southeastern United States (Coastal Plain to Oklahoma and Texas) and southern Mexico.[^grin-yaupon][^usda-pg-yaupon][^usda-fs-yaupon] It is the only native North American plant documented to contain caffeine—botanically distinct from South American yerba mate (*I. paraguariensis*) and Amazonian *I. guayusa*.[^usda-pg-yaupon] Its shallowly toothed oval leathery leaves (1 to 2.5 cm long) easily separate it from smooth-margined invasive Chinese privet (*Ligustrum sinense*).[^usda-fs-yaupon]

<a id="dioecious-cultivars"></a>
*Ilex vomitoria* is dioecious, bearing 5 to 5.5 mm greenish-white flowers on year-old wood from March through May—male blooms in clusters and female blooms solitary or paired—so synchronized male and female plants are required for fruit set.[^usda-pg-yaupon][^ncsu-yaupon] Alongside standard trees reaching 15 to 25 ft after roughly 10 years, dwarf selections (such as `'Nana'`, studied for green-tea caffeine levels, blueberry-grade antioxidant potential, yaupon psyllid avoidance, and root-knot/stunt/ring nematode tolerance) and weeping forms give compact options for home tea plots.[^uf-yaupon-orn][^uf-yaupon-tea][^uf-eny2054][^clemson-holly]

<a id="site-soil-tolerance"></a>
Yaupon grows from full sun (producing denser foliage and heavier fruiting) to deep shade across diverse textures, with USDA-NRCS documenting adaptation at soil pH 4.5 to 7.0 in sandy sites while NC State Extension records broader survival across acid (<6.0), neutral (6.0–8.0), and alkaline (>8.0) soils.[^usda-fs-yaupon][^ncsu-yaupon] Plants resist drought, salt spray, occasional flooding, black root rot (*Thielaviopsis basicola*), and *Phytophthora* root rot once established.[^ncsu-yaupon][^clemson-holly]

<a id="toxic-berries-misnomer"></a>
While moderate infusions of properly sorted leaves do not cause emesis—the epithet *vomitoria* stems from Indigenous *black drink* ceremonies where consuming large volumes induced ritual purging[^usda-pg-yaupon][^uf-yaupon-tea]—the translucent red (and orange/yellow-fruited variant) berries contain illicin, saponins, and triterpenoids and are poisonous, causing nausea, vomiting, and diarrhea.[^usda-pg-yaupon][^ncsu-yaupon][^uf-yaupon-orn] Strictly discard all berries and never harvest non-yaupon *Ilex* species (also beware GRIN's secondary common name "winterberry" colliding with *I. verticillata*).[^uf-yaupon-tea][^grin-yaupon]

<a id="flammability-hazard"></a>
Because NC State rates *I. vomitoria* high in flammability, keep shrubs outside home defensible space.[^ncsu-yaupon] Prescribed burns reduce understory thickets, whereas cutting mature stems triggers vigorous root suckering unless suckers are controlled.[^usda-fs-yaupon]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select propagated *Ilex vomitoria* (vegetative clones or dwarf `'Nana'` for low-input tea plots; male + female pair only if ornamental berries are desired without leaf contamination); see [Establish yaupon holly](../procedures/establish-yaupon-holly.md) |
| Site / Soil / pH | Full sun to deep shade; well-drained sandy soil pH 4.5–7.0 (USDA NRCS; landscape survival documented <6.0 to >8.0); outside home defensible fire zone |
| Planting / Spacing / Propagules | Plant cool-season nursery transplants or spring/fall root-trimmed wild saplings at 6–12 ft (hedges/dwarf) or 12–24 ft (tree specimens); fall-sown stratified seed can take 18 months; see [Establish yaupon holly](../procedures/establish-yaupon-holly.md) |
| Care / Pruning / Sanitation | Water deeply at planting, then taper to drought-hardy rainfed care; skip excess N; prune root suckers to prevent thickets; never spray ornamental-only pesticides on tea blocks |
| Diagnostics / Investigate | Dull, stiff brown dropping leaves indicate drought stress; curled spring shoot galls pinpoint yaupon psyllid (*Gyropsylla ilecis*) vs. winding leafminer tunnels, white-paper shake check for cool-season southern red mites, or tar spot; see [Harvest and roast yaupon holly](../procedures/harvest-yaupon-holly.md) |
| Harvest & Postharvest | Strip leaves (or snap twigs sparingly), taking <= one-third canopy per pass; spring flush maximizes caffeine/polyphenols; sort out 100% of berries/stems, wash lightly, and air-dry green or dry-roast; see [Harvest and roast yaupon holly](../procedures/harvest-yaupon-holly.md) |
| Safety / Toxins / Lookalikes | **Berries are poisonous** (nausea, vomiting, diarrhea); leaves are non-emetic in normal tea despite *vomitoria*; exclude non-yaupon *Ilex* spp. and smooth-edged Chinese privet (*Ligustrum sinense*); high landscape fire flammability |
| Sources & Gaps | [Source inspection](../sources/yaupon-holly-research.md) logs cultivar-by-chemotype gaps, container pruning longevity, and preprint status of 140 °C roast metabolomics |

Commercial mechanised harvesting and food-facility HACCP roasting specifications remain outside this initial scope. No supplied field report is attached.

[^grin-yaupon]: [USDA-ARS GRIN-Global — Ilex vomitoria Aiton](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=19791).
[^usda-pg-yaupon]: [USDA-NRCS Plant Guide — Yaupon (Ilex vomitoria Ait.)](https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_ilvo.pdf).
[^usda-fs-yaupon]: [USDA-NRCS Plant Fact Sheet — Yaupon (Ilex vomitoria Ait.)](https://plants.sc.egov.usda.gov/DocumentLibrary/factsheet/pdf/fs_ilvo.pdf).
[^ncsu-yaupon]: [NC State Extension Gardener Plant Toolbox — Ilex vomitoria](https://plants.ces.ncsu.edu/plants/ilex-vomitoria/).
[^uf-yaupon-orn]: [UF/IFAS Gardening Solutions — Yaupon Holly](https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/shrubs/yaupon-holly/).
[^uf-yaupon-tea]: [UF/IFAS Gardening Solutions — Yaupon Holly Tea](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/yaupon-holly-tea/).
[^uf-eny2054]: [UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use](https://journals.flvc.org/edis/en/article/download/121727/127435).
[^clemson-holly]: [Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina](https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/).
