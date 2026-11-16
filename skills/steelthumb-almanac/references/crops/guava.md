---
type: Crop
title: Tropical Guava (Psidium guajava)
description: 'Fast-fruiting Myrtaceae tree that flowers on new shoots emerging from mature terminal wood and requires low-canopy pruning plus early on-tree fruit bagging to exclude tephritid fruit flies.'
status: draft
sources:
- id: grin_guava
  title: 'USDA-ARS GRIN-Global: Psidium guajava L.'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=30205'
- id: uf_guava
  title: 'Guava - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/'
- id: morton_guava
  title: 'Fruits of Warm Climates: Guava (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/guava.html'
- id: fshs_pena_guava
  title: 'Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/91268/87467'
- id: fshs_rafie_guava
  title: 'Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/87334/84115'
- id: fshs_pruning
  title: 'A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/105935/101591'
- id: tnau_guava
  title: 'Horticulture :: Fruits :: Guava (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html'
- id: joarps_bagging
  title: 'Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)'
  resource: 'https://joarps.org/index.php/ojs/article/view/206'
- id: frontiers_med
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
- id: nparks_guava
  title: 'Psidium guajava L. - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/2/3/2374'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taxonomy-and-lookalikes
    kind: descriptive
    statement: 'Tropical guava (Psidium guajava L., Myrtaceae) is a small tropical-to-subtropical evergreen tree with four-angled young branchlets and mottled flaking bark that is botanically distinct from cold-hardier pineapple guava (feijoa, Acca sellowiana).'
    applicability:
      conditions: 'Cultivated fruit orchards and warm-climate home gardens'
    evidence:
    - source_id: grin_guava
      relation: supports
      locator: 'Taxon: Psidium guajava L.'
    - source_id: nparks_guava
      relation: supports
      locator: 'Morphological description (angled young stems, flaking bark)'
    - source_id: uf_guava
      relation: supports
      locator: 'Characteristics (20 ft potential, mottled bark, white 1-inch flowers)'
  - id: vegetative-propagation-timing
    kind: recommendation
    statement: 'Propagate named guava cultivars by air-layering, stem cuttings, or grafting rather than seed so fruit comes true to type and bears within 2 to 4 years.'
    applicability:
      conditions: 'True-to-type cultivar establishment'
    quantity:
      property: years_to_first_bearing
      min: 2
      max: 4
      unit: yr
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (vegetative propagation, bearing 3-4 yr)'
    - source_id: tnau_guava
      relation: supports
      locator: 'Planting material and Harvest (air layers bear in 2-3 yr)'
  - id: fruiting-new-wood-canopy-height
    kind: recommendation
    statement: 'Maintain guava canopies at 3 to 8 ft (0.9 to 2.4 m; up to 12 ft in commercial orchards) via heading and terminal shoot pruning because flowers and fruit form on new shoots arising from mature wood and low canopies make bagging and harvest practical.'
    applicability:
      conditions: 'Trained trees after establishment'
    quantity:
      property: maintained_tree_height
      min: 3
      max: 8
      unit: ft
    evidence:
    - source_id: morton_guava
      relation: supports
      locator: 'Culture (fruits borne by new shoots from mature wood)'
    - source_id: uf_guava
      relation: supports
      locator: 'Characteristics (light annual pruning to keep <=8 ft)'
    - source_id: tnau_guava
      relation: supports
      locator: 'Aftercultivation (prune past season terminal growth 10-15 cm)'
    - source_id: fshs_pruning
      relation: supports
      locator: 'Table 1 (recommended maintenance height 3-12 ft)'
  - id: fruit-fly-bagging-exclusion
    kind: recommendation
    statement: 'Enclose developing fruits individually in breathable Delnet, non-woven fabric, or ventilated paper bags around olive-to-golf-ball size (well before reaching 55 mm diameter) to exclude Caribbean, Mediterranean, Oriental, and peach fruit flies far more reliably than insecticide sprays.'
    applicability:
      conditions: 'Regions with tephritid fruit flies (Anastrepha suspensa, Ceratitis capitata, Bactrocera zonata, B. dorsalis)'
    evidence:
    - source_id: fshs_pena_guava
      relation: supports
      locator: 'Abstract & Expt 2 (Delnet bagging best control for A. suspensa; >55 mm heavily infested)'
    - source_id: morton_guava
      relation: supports
      locator: 'Pests (olive-size paper bagging and fallen fruit destruction)'
    - source_id: fshs_rafie_guava
      relation: supports
      locator: 'Materials and Methods (bagged at golf ball size)'
    - source_id: joarps_bagging
      relation: supports
      locator: 'Abstract (non-woven bag 2.13 percent fly infestation)'
    - source_id: frontiers_med
      relation: supports
      locator: 'Section 4.4 Guava (Bactrocera zonata and Ceratitis capitata pressure)'
  - id: temperature-and-climacteric-split
    kind: descriptive
    statement: 'Guava thrives at 73 to 82 F (23 to 28 C), slows below 60 F, and loses young trees below 28 F (-2.2 C); ripe harvest cues differ by market type—soft pink/red cultivars are typically climacteric whereas white dessert lines are harvested crisp green-to-light-green and breeding lines such as King and Omri exhibit non-climacteric behavior.'
    applicability:
      conditions: 'Subtropical cold limits and postharvest cultivar physiology'
    quantity:
      property: optimal_temperature_mean_mid
      min: 73
      max: 82
      unit: degF
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (73-82 F ideal, <28 F kills young, pink vs white harvest)'
    - source_id: fshs_rafie_guava
      relation: qualifies
      locator: 'Introduction & Results (zone 7a high tunnel, older trees recover from 29 F)'
    - source_id: frontiers_med
      relation: supports
      locator: 'Section 4.4 Guava (climacteric Ben Dov vs non-climacteric King and Omri)'
  - id: invasive-caution-sanitation
    kind: recommendation
    statement: 'Collect fallen fruit promptly, clear wildlife-spread volunteer seedlings, and contain plantings outside natural areas where guava is flagged as an ecological caution or invasive woody weed, especially across Central and South Florida.'
    applicability:
      conditions: 'Frost-free subtropical and tropical regions near natural habitats'
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Status Change (UF/IFAS caution plant for Central and South Florida)'
    - source_id: grin_guava
      relation: supports
      locator: 'References (environmental weed and invasive records)'
---

# Tropical Guava (*Psidium guajava*)

<a id="taxonomy-and-lookalikes"></a>Tropical guava (*Psidium guajava* L., Myrtaceae) is a fast-growing tropical-to-subtropical evergreen shrub or small tree recognized by its opposite deeply veined leaves, four-angled young shoots, and smooth mottled flaking bark[^grin_guava][^nparks_guava][^uf_guava]. Do not confuse it with unrelated pineapple guava, [feijoa](../crops/feijoa.md) (*Acca sellowiana*), which withstands much colder frosts and bears thick edible flower petals.

<a id="vegetative-propagation-timing"></a>Named dessert and processing cultivars do not come true from seed, so establish trees from air-layers, rooted stem cuttings, or grafted nursery plants to begin fruiting within 2 to 4 years[^uf_guava][^tnau_guava]. <a id="fruiting-new-wood-canopy-height"></a>Because guava sets flower buds on new shoots emerging from mature wood, seasonal heading back of past-season terminals keeps canopies productive and compact at 3 to 8 ft (up to 12 ft commercially)[^morton_guava][^uf_guava][^tnau_guava][^fshs_pruning].

<a id="fruit-fly-bagging-exclusion"></a>Where Caribbean (*Anastrepha suspensa*), Mediterranean (*Ceratitis capitata*), or Oriental/peach (*Bactrocera dorsalis*, *B. zonata*) fruit flies occur, individual fruit bagging at olive-to-golf-ball size with breathable Delnet, non-woven sleeves, or vented paper bags is far more dependable than sprays[^fshs_pena_guava][^morton_guava][^fshs_rafie_guava][^joarps_bagging][^frontiers_med]. <a id="temperature-and-climacteric-split"></a>Optimal productivity occurs at 73 to 82 °F (young trees die below 28 °F), with harvest cues split between soft-ripening climacteric pink/red selections and crisp white types (plus newer non-climacteric low-aroma releases)[^uf_guava][^fshs_rafie_guava][^frontiers_med]. <a id="invasive-caution-sanitation"></a>In frost-free regions such as Central and South Florida, collect fallen fruit and pull volunteer seedlings because guava is listed as a caution plant prone to wildlife-assisted escape[^uf_guava][^grin_guava].

## Navigation and Procedures

- **Establishment:** [Establish guava](../procedures/establish-guava.md) — vegetative stock selection, drainage mounds against flooding, spacing, and frost/containment setup.
- **Pruning & Fruit Fly Bagging:** [Prune and bag guava](../procedures/prune-and-bag-guava.md) — scaffold shaping, heading back past-season terminals for new fruiting wood, thinning, and olive/golf-ball fruit bagging.
- **Harvest & Diagnostics:** [Harvest and diagnose guava](../procedures/harvest-guava.md) — pink/red vs white maturity cues, climacteric vs non-climacteric handling, and separating *Tegolophus* bronzing, anthracnose, boron cracking, and tephritid stings.
- **Evidence Catalog:** [Guava research notes and gaps](../sources/guava-research.md).

## Quick Reference

| Aspect | Verified Baseline & Limits | Procedure / Source |
| :--- | :--- | :--- |
| **Material** | *Psidium guajava* L. (Myrtaceae). Pink/red (`'Homestead'`/`'Ruby x Supreme'`, `'Patillo'`, `'Ka Hua Kula'`) vs crunchy white (`'Crystal'`, `'Lotus'`, `'Asian White'`, `'Allahabad Safeda'`). Distinct from [feijoa](../crops/feijoa.md). | [Establish guava](../procedures/establish-guava.md), [^grin_guava], [^uf_guava], [^fshs_rafie_guava] |
| **Site / Soil** | Full sun; fertile well-drained loam (short flood tolerance; build **2–3 ft mound** on wet ground). Optimal 73–82 °F; slow <60 °F; young trees die <28 °F, mature recover ~29 °F (`<25 °F` damages). | [Establish guava](../procedures/establish-guava.md), [^uf_guava], [^fshs_rafie_guava], [^morton_guava] |
| **Planting / Propagules** | Use air-layers, cuttings, or grafted 3-gal stock (`2–4 ft` tall); fruiting in **2–4 yr**. Space `5–6 m` orchard (`10–15 ft` dense) with `2 ft` grass-free trunk ring and `2–6 in` mulch kept `8–12 in` from trunk. | [Establish guava](../procedures/establish-guava.md), [^uf_guava], [^tnau_guava] |
| **Pruning & Bagging** | Keep height **3–8 ft** (head leader at ~3 ft, tip laterals at 20 in; trim past-season terminals to **10–15 cm** to force flowering new wood). Thin clusters and **bag at olive/golf-ball size** (`<55 mm` diameter) in Delnet, non-woven, or vented paper bags. | [Prune and bag guava](../procedures/prune-and-bag-guava.md), [^uf_guava], [^tnau_guava], [^fshs_pruning], [^fshs_pena_guava], [^joarps_bagging] |
| **Diagnostics / Investigate** | Mummified/maggot-softened fruit with sting punctures = fruit flies; pimpled/bronzed leaf & skin cracking = *Tegolophus*/*Brevipalpus* mites or **boron** deficiency; concentric dark sunken spots = anthracnose (*Colletotrichum*). | [Harvest guava](../procedures/harvest-guava.md), [^fshs_pena_guava], [^tnau_guava], [^uf_guava] |
| **Harvest & Postharvest** | ~5 months from bloom to harvest. White types: pick crisp **green to light-green**; pink/red types: pick **light-green to yellow** with mild aroma (classic `'Ben Dov'` climacteric vs `'King'`/`'Omri'` non-climacteric). Refrigerate ripe ~1 week. | [Harvest guava](../procedures/harvest-guava.md), [^uf_guava], [^fshs_rafie_guava], [^frontiers_med] |
| **Safety / Ecology** | Edible fresh fruit; high in vitamin C. Listed as **UF/IFAS caution plant** (bird/mammal-dispersed invasive weed risk) in Central/South Florida and warm tropics—collect fallen fruit and remove volunteers. | [Establish guava](../procedures/establish-guava.md), [^uf_guava], [^grin_guava] |
| **Sources & Gaps** | Grounded in UF/IFAS, FSHS (Peña 1999, Rafie 2008, Wasielewski 2015), Morton, TNAU, JOARPS (2024), Frontiers (2026), GRIN, NParks. Missing: long-term field rootstock nematode (*Meloidogyne enterolobii*) trials. | [Guava research](../sources/guava-research.md) |

[^grin_guava]: [USDA-ARS GRIN-Global: Psidium guajava L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=30205)
[^uf_guava]: [Guava - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/)
[^morton_guava]: [Fruits of Warm Climates: Guava (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/guava.html)
[^fshs_pena_guava]: [Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)](https://journals.flvc.org/fshs/en/article/download/91268/87467)
[^fshs_rafie_guava]: [Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)](https://journals.flvc.org/fshs/en/article/download/87334/84115)
[^fshs_pruning]: [A Step-by-Step Guide to Pruning and Shaping Young Tropical Fruit Trees (Proc. Fla. State Hort. Soc. 128:61-63)](https://journals.flvc.org/fshs/en/article/download/105935/101591)
[^tnau_guava]: [Horticulture :: Fruits :: Guava (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html)
[^joarps_bagging]: [Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)](https://joarps.org/index.php/ojs/article/view/206)
[^frontiers_med]: [Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full)
[^nparks_guava]: [Psidium guajava L. - NParks Flora & Fauna Web](https://www.nparks.gov.sg/florafaunaweb/flora/2/3/2374)
