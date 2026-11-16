---
type: Procedure
title: Establish and maintain acerola
description: Clonal cutting/grafting propagation, pH 5.5–6.5 liming, nematode exclusion, bee pollination, nutrition, and pest diagnostics for Malpighia emarginata.
status: draft
tags:
- procedure
- establishment
- acerola
- malpighiaceae
sources:
- id: morton-acerola
  title: 'Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/barbados_cherry.html
- id: uf-fp390
  title: 'Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Malpighia glabra: Barbados Cherry, UF/IFAS Extension FPS-390 (rev. October 2023)'
  resource: https://ask.ifas.ufl.edu/publication/FP390/pdf
- id: icraf-glabra
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF
- id: nparks-glabra
  title: 'Singapore NParks Flora & Fauna Web — Malpighia glabra L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/3/5385
- id: ctahr-fn49
  title: 'Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
- id: pmc-9902769
  title: 'Meloidogyne enterolobii risk to agriculture, its present status and future prospective for management, PMC (2023)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9902769/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/acerola.md
  claims:
  - id: rootstock-and-cuttings
    kind: recommendation
    statement: 'Propagate true-to-type acerola clones by mist-rooting leafy cuttings (6–12.5 mm thick, 20–25 cm long, 2–3 leaves, hormone-treated; root in 60 days) or by side-veneer/cleft grafting onto nematode-resistant rootstocks where soil nematodes threaten.'
    applicability:
      conditions: 'Rooted plants require 6–12 months shaded container hardening before field planting; seedlings suffer 5–50% erratic germination.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Propagation
    - source_id: ctahr-fn49
      relation: supports
      locator: Cuttings (acerola), p. 3
    - source_id: nparks-glabra
      relation: supports
      locator: Plant Care and Propagation
    quantity:
      property: cutting_rooting_days
      unit: d
      value: 60
  - id: soil-ph-liming
    kind: recommendation
    statement: 'Site trees in full sun (or light partial shade) on well-drained, non-saline, nematode-free soil with pH >= 5.5, raising acid soils toward pH 6.5 by incorporating lime >= 20 cm deep to improve root development and fruit yield.'
    applicability:
      conditions: 'USDA Zones 9B–11; mature trees tolerate brief -2.2 °C (28 °F) whereas young plants die below -1.1 °C (30 °F); does not tolerate waterlogging.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Climate and Soil
    - source_id: uf-fp390
      relation: supports
      locator: Use and Management, p. 3
    - source_id: icraf-glabra
      relation: supports
      locator: Biophysical Limits, p. 2
    quantity:
      property: target_soil_ph_optimal
      unit: pH
      min: 5.5
      max: 6.5
  - id: spacing-and-bees
    kind: recommendation
    statement: 'Space fruiting trees 3–4 m apart (or 1.5–1.8 m for dense landscape screens and (4 + 2) × 3 m in commercial double rows), and encourage honeybee pollinators to improve fruit set and prevent seedless low-yielding crops.'
    applicability:
      conditions: 'Wind pollination is negligible; isolated cultivars can suffer self-/cross-incompatibility.'
    evidence:
    - source_id: icraf-glabra
      relation: supports
      locator: Biology (p. 1) and Tree Management (p. 4)
    - source_id: morton-acerola
      relation: supports
      locator: Pollination and Fruit Set
    - source_id: uf-fp390
      relation: supports
      locator: Use and Management (5–6 ft screen; 36–60 in general), p. 3
    quantity:
      property: orchard_tree_spacing
      unit: m
      min: 3.0
      max: 4.0
  - id: feeding-and-pruning
    kind: recommendation
    statement: 'Incorporate organic matter at planting, apply balanced seasonal NPK (+ Mg in Florida formulas) supplemented on calcareous soils by foliar copper, zinc, and manganese sprays, irrigate young plants steadily (and mature trees during drought), and wear gloves/long sleeves when thinning after the late crop.'
    applicability:
      conditions: 'Judicious post-harvest thinning stimulates productive lateral shoots; excess soil copper in Hawaii was associated with lower vitamin C.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Origin and Distribution, Culture, and Harmful Effects
    - source_id: icraf-glabra
      relation: supports
      locator: Biophysical Limits and Tree Management, pp. 2, 4
  - id: diagnostics-nematodes-flies
    kind: descriptive
    statement: 'Separate stunted yellowing root-knot/burrowing nematode decline (root galls on sandy soils from Meloidogyne incognita, M. enterolobii, or Radopholus similis) from larval fruit infestation by Caribbean fruit fly (Anastrepha suspensa, favoring sweeter clones), Cercospora bunchosiae leaf spot, and sucking plant bug/scale deformity.'
    applicability:
      conditions: 'Differential diagnosis for acerola decline vs. fruit spoilage across warm humid orchards.'
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Pests and Diseases
    - source_id: uf-fp390
      relation: supports
      locator: Pests and Diseases, p. 3
    - source_id: pmc-9902769
      relation: supports
      locator: Introduction and Table 2
---

# Establish and maintain acerola

Applies to [acerola](../crops/acerola.md) (*Malpighia emarginata*, syn. *M. glabra* / *M. punicifolia*).

## 1. Clonal propagation and nematode-clean planting stock

<a id="rootstock-and-cuttings"></a>
- **Mist-rooted cuttings (standard method):** Take 20–25 cm × 6–12.5 mm hardwood/semi-hardwood stem sections carrying 2–3 mature leaves, treat bases with rooting hormone, and stick in clean sterile perlite/peat or clean sand under intermittent mist; roots form in ~60 days.[^morton-acerola][^ctahr-fn49] Shade-harden in containers for 6–12 months before field planting.[^morton-acerola]
- **Grafting & air-layering:** Use side-veneer, cleft, or modified crown grafting (or summer air-layering) when budwood is scarce, when top-working sour seedlings, or when grafting desirable sweet/high-vitamin clones onto nematode-resistant rootstocks.[^morton-acerola][^nparks-glabra]
- **Seed caution:** Seedlings take longer to fruit, segregate toward small tart berries, and germinate unevenly (5–50%).[^morton-acerola]

## 2. Site preparation, pH 5.5–6.5 liming, and spacing

<a id="soil-ph-liming"></a>
Choose full sun (or light partial shade) in USDA Zones 9B–11 on fast-draining, non-saline, **nematode-free soil** (never plant directly into nematode-infested sand without remediation or raised clean-media beds; waterlogging kills roots).[^uf-fp390][^morton-acerola][^icraf-glabra] Maintain **soil pH >= 5.5**; on acidic sandy ground, incorporate agricultural lime >= 20 cm (8 in) deep toward **pH 6.5**, which sharply improves root vigor and yield.[^morton-acerola][^icraf-glabra] Protect young plants below -1.1 °C (30 °F).[^morton-acerola]

<a id="spacing-and-bees"></a>
- **Spacing:** Set orchard trees 3–4 m apart (or `(4 + 2) × 3 m` double rows; 1.5–1.8 m for clipped landscape screens).[^icraf-glabra][^uf-fp390]
- **Pollination:** Encourage honeybee foraging around trees—wind plays little role in pollen movement, and isolated plantings without pollinators set sparse or seedless fruit.[^morton-acerola][^icraf-glabra]

## 3. Water, nutrition, and gloved canopy pruning

<a id="feeding-and-pruning"></a>
Work organic compost (4.5–9 kg per tree) into planting loam, water young shrubs consistently until anchored, and irrigate mature shrubs during prolonged dry spells (alternating dry/wet cycles trigger heavy recurring bloom waves).[^morton-acerola][^icraf-glabra] Feed twice yearly in humid tropical systems (e.g., 8-8-13 increasing from 0.22–0.45 kg young to 1.35–2.25 kg mature) or seasonal Florida balanced NPK+Mg mixes, adding **foliar Cu/Zn/Mn sprays on high-pH calcareous soils**.[^morton-acerola] Judiciously thin crowded branches after the final autumn crop—**wearing gloves and long sleeves** against fine stinging leaf/petiole hairs—and top-dress afterward.[^morton-acerola]

## 4. Field diagnostics

<a id="diagnostics-nematodes-flies"></a>
- **Chlorosis, slow stunting, and root galls on sandy beds:** Suspect root-knot nematodes (*Meloidogyne incognita var. acrita*, *M. enterolobii*) or burrowing nematode (*Radopholus similis*). Dig fine feeder roots to confirm galling or lesions; manage with deep organic mulch, steady irrigation, and replacement on clean beds or grafted resistant rootstocks rather than pouring extra fertilizer onto damaged roots.[^morton-acerola][^pmc-9902769][^uf-fp390]
- **Maggot-ridden or deformed fruit:** Separate *Anastrepha suspensa* (Caribbean fruit fly—tends to target sweet clones like `'Florida Sweet'` more than ultra-tart clones) and seed weevils from surface stinkbug punctures, scale insects, and anthracnose (*Colletotrichum*).[^morton-acerola][^uf-fp390]
- **Spotted defoliation:** Check for *Cercospora bunchosiae* fungal leaf spot in humid summers.[^morton-acerola]

[^morton-acerola]: [Julia F. Morton — Barbados Cherry (Malpighia punicifolia / emarginata), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/barbados_cherry.html).
[^uf-fp390]: [Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Malpighia glabra: Barbados Cherry, UF/IFAS Extension FPS-390 (rev. October 2023)](https://ask.ifas.ufl.edu/publication/FP390/pdf).
[^icraf-glabra]: [C. Orwa et al. — Agroforestree Database 4.0: Malpighia glabra L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Malpighia_glabra.PDF).
[^nparks-glabra]: [Singapore NParks Flora & Fauna Web — Malpighia glabra L.](https://www.nparks.gov.sg/florafaunaweb/flora/5/3/5385).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).
[^pmc-9902769]: [Meloidogyne enterolobii risk to agriculture, its present status and future prospective for management, PMC (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902769/).
