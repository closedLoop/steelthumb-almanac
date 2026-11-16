---
type: Crop
title: Acerola
description: 'Malpighia emarginata (Barbados cherry), an ultra-high-vitamin-C tropical shrub-tree propagated by rooted cuttings or grafts, acutely sensitive to root-knot nematodes and bearing fine irritating hairs on young shoots.'
status: draft
tags:
- crop
- fruit-and-nut
- malpighiaceae
- malpighia
- perennial
- tropical
- subtropical
sources:
- id: grin-emarginata
  title: 'USDA-ARS GRIN-Global — Taxon: Malpighia emarginata DC.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=404858
- id: morton-acerola
  title: 'Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/barbados_cherry.html
- id: uf-fp390
  title: 'Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Malpighia glabra: Barbados Cherry, UF/IFAS Extension FPS-390 (rev. October 2023)'
  resource: https://ask.ifas.ufl.edu/publication/FP390/pdf
- id: icraf-glabra
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: pmc-9902769
  title: 'Meloidogyne enterolobii risk to agriculture, its present status and future prospective for management, PMC (2023)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9902769/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-emarginata
    kind: descriptive
    statement: 'Acerola (Barbados or West Indian cherry) is accepted taxonomically as Malpighia emarginata DC. (Malpighiaceae), though older horticultural and extension works frequently treat cultivated clones under M. glabra or M. punicifolia.'
    applicability:
      conditions: 'True botanical name vs. legacy extension/database synonyms across Florida, Puerto Rico, and Southeast Asia.'
    evidence:
    - source_id: grin-emarginata
      relation: supports
      locator: Nomenclature and References
    - source_id: icraf-glabra
      relation: supports
      locator: Botanic Description, p. 1
    - source_id: ctahr-fn36
      relation: supports
      locator: Acerola (Malpighia emarginata), p. 1
  - id: sweet-vs-tart-clones
    kind: recommendation
    statement: 'Select named vegetatively propagated clones matched to purpose—such as semi-sweet, thick-skinned ''Florida Sweet'' for fresh eating or Puerto Rican ''B-15'' (outyielding ''B-17'') for high-ascorbic-acid juice/processing—rather than uneven, low-germination seedlings.'
    applicability:
      conditions: 'Seed germination runs 5–50% and segregates heavily for tartness; rooted cuttings or grafts bear within 1–4 years.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Varieties and Propagation
    - source_id: icraf-glabra
      relation: supports
      locator: Botanic Description and Biology, p. 1
  - id: nematode-root-sensitivity
    kind: recommendation
    statement: 'Plant only in clean, nematode-free soil or containers and graft onto resistant rootstocks where available, because acerola suffers severe stunting and decline from root-knot (Meloidogyne incognita, M. enterolobii) and burrowing (Radopholus similis) nematodes, especially in acid sands.'
    applicability:
      conditions: 'Primary soil-borne limiting factor across sandy tropical and subtropical plantings.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Propagation and Pests and Diseases
    - source_id: uf-fp390
      relation: supports
      locator: Use and Management and Pests and Diseases, p. 3
    - source_id: pmc-9902769
      relation: supports
      locator: Table 2 host list
  - id: stinging-leaf-hairs
    kind: recommendation
    statement: 'Wear protective gloves and long sleeves when pruning or harvesting acerola to prevent skin irritation from the minute white silky hairs coating young leaves and petioles.'
    applicability:
      conditions: 'Manual handling of shoots, foliage, and densely branching fruit spurs.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Description and Harmful Effects
  - id: orange-red-vs-full-red-harvest
    kind: recommendation
    statement: 'Pick thin-skinned fruits at orange-red (turning yellow-to-red) for juicing, jelly, or maximum vitamin C retention, or almost fully bright red for fresh table eating, packing <=2 layers in clamshells with field cooling.'
    applicability:
      conditions: 'Fruits mature in ~22 days from flowering; fresh fruit bruises within hours and spoils in 3–4 days unchilled.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harvesting, Keeping Quality, and Food Value
    - source_id: ctahr-fn36
      relation: supports
      locator: Acerola, p. 1
    quantity:
      property: bloom_to_ripeness_days
      unit: d
      min: 21
      max: 28
  - id: whole-fruit-seed-caution
    kind: recommendation
    statement: 'Separate and spit out the 3 ridged triangular inedible stones when eating fresh fruit and supervise young children eating wild or abundant cherries: clinicians in Curaçao documented intestinal inflammation and obstruction in children swallowing large quantities whole.'
    applicability:
      conditions: 'Applies to fresh out-of-hand eating; strained purees remove seeds mechanically.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Description, Food Uses, and Harmful Effects
---

# Acerola

<a id="identity-emarginata"></a>
**Acerola** (*Malpighia emarginata* DC., Malpighiaceae; commonly called **Barbados cherry** or **West Indian cherry**, and historically published under *M. glabra* or *M. punicifolia*) is a densely branched evergreen tropical shrub or small tree to 3–6 m native from Mexico and the Caribbean through northern South America.[^grin-emarginata][^morton-acerola][^icraf-glabra] Unlike the true temperate *Prunus* cherry or Myrtaceae [Surinam cherry](surinam-cherry.md), acerola bears 5 fringed pink flowers followed in just 22–28 days by bright-red, glossy, faintly 3-lobed fruits renowned for extraordinary ascorbic acid content (roughly **1,420–4,676 mg/100 g**, declining as fruits turn fully ripe and varying steeply by clone and climate).[^morton-acerola][^icraf-glabra]

## Clonal selection, nematode vulnerability, and soil pH

<a id="sweet-vs-tart-clones"></a>
Because seed germination is erratic (5–50%) and seedlings segregate widely toward tiny sour fruits, reliable orchards use vegetative clones—such as upright, thick-skinned, apple-like semi-sweet **`'Florida Sweet'`** for fresh table use, or tart, ultra-productive high-vitamin-C Puerto Rican **`'B-15'`** (surpassing `'B-17'` in multi-year yield trials).[^morton-acerola][^icraf-glabra] Rooted leafy stem cuttings or grafts bear first fruit in 1 year and reach full cropping in years 3–4.[^morton-acerola][^icraf-glabra]

<a id="nematode-root-sensitivity"></a>
**Root-knot nematode alert:** Acerola's #1 field limitation is extreme susceptibility to root-knot nematodes (*Meloidogyne incognita var. acrita*, and virulent guava root-knot nematode *M. enterolobii*) as well as burrowing nematode (*Radopholus similis*), especially in sandy acidic soils.[^morton-acerola][^uf-fp390][^pmc-9902769] Establish plants only in clean, nematode-free soil or containers, use resistant rootstocks where commercially available, mulch deeply, and maintain steady soil moisture.[^morton-acerola][^uf-fp390] Mature trees tolerate brief dips to -2.2 °C (28 °F) whereas young plants die below -1.1 °C (30 °F).[^morton-acerola]

## Stinging leaf hairs, fragile pick, and seed safety

<a id="stinging-leaf-hairs"></a>
**Wear gloves and long sleeves:** Young shoots and petioles bear fine, white silky hairs that irritate bare skin during pruning and inside-canopy picking.[^morton-acerola]

<a id="orange-red-vs-full-red-harvest"></a>
- **Harvest stage:** Pick fruit **orange-red (turning yellow to red)** for jam, puree, and top ascorbic acid yield (green-to-half-ripe fruit retains the highest vitamin C and travels slightly firmer), or pick **almost fully bright red** for fresh eating.[^morton-acerola][^ctahr-fn36]
- **Fragility:** Pack <=2 layers deep in vented clamshells and chill within 3 hours—**never immerse picked fruit in water tanks**, which rapidly leaches pigment and vitamin C.[^ctahr-fn36][^morton-acerola]

<a id="whole-fruit-seed-caution"></a>
**Seed-ingestion caution:** Each cherry holds 3 winged, corrugated, leathery, inedible stones; spit out seeds or strain cooked pulp, as doctors in Curaçao have repeatedly treated children for intestinal inflammation and bowel obstruction after swallowing large quantities of whole fruits.[^morton-acerola]

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Material and selection | Choose rooted cuttings or grafted clones (**`'Florida Sweet'`** semi-sweet fresh vs. **`'B-15'`** tart high-vitamin-C); verify [nematode-free stock or resistant rootstocks](../procedures/establish-acerola.md#rootstock-and-cuttings) |
| Site, soil, and pH | Full sun to light shade; **USDA Zones 9B–11**; deep well-drained soil (**pH >= 5.5, ideally raised to 6.5** by working lime >=20 cm on acid ground); [no coastal salt tolerance](../procedures/establish-acerola.md#soil-ph-liming) |
| Planting and pollination | Space **3–4 m** square (or 1.5–1.8 m screens / `(4+2) × 3 m` double rows); [maintain bee activity for good fruit set](../procedures/establish-acerola.md#spacing-and-bees) |
| Pruning, water, and feeding | Water regularly during establishment (older shrubs drought-hardy yet bloom after rains); fertilize balanced NPK+Mg after main crop with [Cu/Zn/Mn foliar sprays on limestone](../procedures/establish-acerola.md#feeding-and-pruning) |
| Diagnostics / investigate | Canopy decline/yellowing with root galls = [root-knot (`Meloidogyne`) or burrowing nematodes](../procedures/establish-acerola.md#diagnostics-nematodes-flies); deformed fruit/maggots = [Caribbean fruit fly or stinkbugs](../procedures/establish-acerola.md#diagnostics-nematodes-flies); leaf spots = *Cercospora bunchosiae* |
| Harvest and postharvest | Wear **gloves & long sleeves**; pick cool early morning **every 1–3 d** (orange-red processing / bright red fresh); [pack <=2 layers in clamshells & cool within 3 h (never water-dump)](../procedures/harvest-acerola.md#thin-skin-packing) |
| Safety and handling | **Irritating leaf hairs** (PPE required); **discard/strain 3 triangular stones** (pediatric obstruction risk); rapid **3–4 day** non-frozen spoilage |
| Sources and gaps | Florida, Hawaii, Puerto Rico, GRIN, and PMC nematology sources; named nematode-resistant commercial rootstock availability and indoor pot yield curves remain open — see [sources](../sources/acerola-research.md) |

[Establishment & care procedure](../procedures/establish-acerola.md) · [Harvest & postharvest procedure](../procedures/harvest-acerola.md) · [Sources & synthesis](../sources/acerola-research.md).

[^grin-emarginata]: [USDA-ARS GRIN-Global — Taxon: Malpighia emarginata DC.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=404858).
[^morton-acerola]: [Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/barbados_cherry.html).
[^uf-fp390]: [Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Malpighia glabra: Barbados Cherry, UF/IFAS Extension FPS-390 (rev. October 2023)](https://ask.ifas.ufl.edu/publication/FP390/pdf).
[^icraf-glabra]: [C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^pmc-9902769]: [Meloidogyne enterolobii risk to agriculture, its present status and future prospective for management, PMC (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902769/).
