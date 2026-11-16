---
type: Crop
title: Jaboticaba
description: 'Plinia cauliflora and cultivated Plinia spp., slow evergreen cauliflorous Myrtaceae fruit trees requiring acidic moist soil (pH 5–6), steady dry-season irrigation, and immediate cold handling against 1–3 day postharvest fermentation.'
status: draft
tags:
- crop
- fruit-and-nut
- myrtaceae
- plinia
- cauliflorous
- evergreen
- perennial
- tropical
- subtropical
sources:
- id: grin-cauliflora
  title: 'USDA-ARS GRIN-Global — Taxon: Plinia cauliflora (Mart.) Kausel'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=465344
- id: morton-jaboticaba
  title: 'Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/jaboticabas.html
- id: uf-hs1519
  title: 'Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)'
  resource: https://ask.ifas.ufl.edu/publication/HS1519/pdf
- id: uf-gs-jaboticaba
  title: 'UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/
- id: nparks-cauliflora
  title: 'Singapore NParks Flora & Fauna Web — Plinia cauliflora (DC.) Kausel'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3216
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: pmc-7582703
  title: 'Volatile Compounds and Physicochemical Quality of Four Jabuticabas (Plinia sp.), Molecules (2020) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7582703/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-cauliflora
    kind: descriptive
    statement: 'Jaboticaba comprises slow-growing cauliflorous evergreen Myrtaceae trees centered on Plinia cauliflora (syn. Myrciaria cauliflora) alongside cultivated sibling species such as P. jaboticaba (''Sabará''), P. phitrantha (''ESALQ''), P. aureana (''White''), and hybrids (''Red Hybrid'').'
    applicability:
      conditions: 'Brazilian origin species complex grouped in US extension literature under jaboticaba.'
    evidence:
    - source_id: grin-cauliflora
      relation: supports
      locator: Nomenclature and Common Names
    - source_id: uf-hs1519
      relation: supports
      locator: Introduction and Related Species, pp. 1–2
    - source_id: pmc-7582703
      relation: supports
      locator: Introduction
  - id: acidic-soil-ph
    kind: recommendation
    statement: 'Provide deep, organically rich, consistently moist, well-drained acidic soil at pH 5.0–6.0 (or acidified container media); alkaline calcareous limestone causes nutrient lockup and severe stunting unless amended with elemental sulfur, acidic compost, and chelated iron.'
    applicability:
      conditions: 'Subtropical/tropical orchard and long-term container production; container growing is advised on calcareous soils.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Planting and Fertilization, pp. 2–3
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Planting and Care
    - source_id: morton-jaboticaba
      relation: supports
      locator: Soil and Culture
    quantity:
      property: target_soil_ph
      unit: pH
      min: 5.0
      max: 6.0
  - id: irrigation-and-flushes
    kind: recommendation
    statement: 'Maintain steady root-zone moisture with drip irrigation rather than drought stress; following cool dry conditions, deliberate dry-season irrigation triggers multiple bloom and fruit flushes (3–4+ crops per year in precocious cultivars such as ''Sabará'').'
    applicability:
      conditions: 'Trees have shallow feeder roots intolerant of drought and poor salt tolerance; excess heavy rain during flowering fosters fungal rust.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Irrigation and Climate, pp. 3–4
    - source_id: morton-jaboticaba
      relation: supports
      locator: Varieties, Culture, Season, and Pests and Diseases
  - id: juvenile-period-and-clones
    kind: descriptive
    statement: 'Seed-grown Plinia cauliflora often waits 8–10 (up to 15) years before fruiting, whereas grafted or air-layered clones fruit sooner and hybrids such as ''Red Hybrid'' (P. cauliflora × aureana) commonly begin bearing in 3–5 years.'
    applicability:
      conditions: 'Field vs. precocious cultivar establishment; many seeds are polyembryonic yet zygotic variation still occurs in some species.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Planting, p. 2
    - source_id: morton-jaboticaba
      relation: supports
      locator: Propagation and Culture
  - id: rapid-fermentation-spoilage
    kind: descriptive
    statement: 'Harvested jaboticabas spoil and ferment rapidly at ambient temperature—within 1–3 days—and hold only 3–4 days dry-refrigerated unless cooled in the field inside vented clamshells or washed in cold water.'
    applicability:
      conditions: 'Postharvest fresh-market handling across commercial and home harvests.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Harvest and Use, p. 4
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Planting and Care (~2 days room temp)
    - source_id: morton-jaboticaba
      relation: supports
      locator: Keeping Quality
    - source_id: ctahr-fn36
      relation: supports
      locator: Jaboticaba, p. 5
    quantity:
      property: ambient_shelf_life_days
      unit: d
      min: 1
      max: 3
  - id: skin-tannin-and-seed-caution
    kind: recommendation
    statement: 'Discard the 1–5 seeds when eating fresh pulp, avoid regular high-volume consumption of the astringent tannin-rich skins, and peel at least half to most fruits before making jellies, juices, or fermented wine.'
    applicability:
      conditions: 'Culinary preparation and traditional decoction caution.'
    evidence:
    - source_id: morton-jaboticaba
      relation: supports
      locator: Food Uses and Toxicity
---

# Jaboticaba

<a id="identity-cauliflora"></a>
**Jaboticaba** (*Plinia cauliflora* (Mart.) Kausel, Myrtaceae; formerly classified under *Myrciaria cauliflora*) is a slow-growing, multibranched South American evergreen tree celebrated for **cauliflory**: fragrant white 4-petalled flowers and glossy maroon-purple to black grape-like fruits (1.5–4 cm diameter) erupting directly on the lower trunk and mature main limbs.[^grin-cauliflora][^morton-jaboticaba][^nparks-cauliflora] Cultivated selections span closely allied *Plinia* taxa including small thin-skinned `'Sabará'` (*P. jaboticaba*), large thick-skinned `'Paulista'` (*P. cauliflora*), large `'ESALQ'` (*P. phitrantha*), `'White'` (*P. aureana*), `'Otto Andersen'` (*P. cauliflora*), and `'Red Hybrid'` (*P. cauliflora × aureana*).[^uf-hs1519][^pmc-7582703] Compare tropical evergreen bush-fruits in the same family such as [Surinam cherry](surinam-cherry.md) and [feijoa](feijoa.md).

## Acidic pH, moisture triggers, and slow juvenility

<a id="acidic-soil-ph"></a>
Jaboticaba evolved along humid Atlantic Rainforest streams and performs best in deep, rich, well-drained **acidic soil (pH 5.0–6.0)**; on alkaline oolitic limestone soils, seedlings stay severely stunted (1.5–1.8 m after 10–11 years vs. 4.5 m in central Florida acid sand) and exhibit micronutrient chlorosis unless planted in acidified containers or treated with sulfur, acidic pine/peat/oak compost, and chelated iron.[^morton-jaboticaba][^uf-hs1519][^uf-gs-jaboticaba][^nparks-cauliflora]

<a id="irrigation-and-flushes"></a>
Shallow, fine feeder roots make jaboticaba drought-sensitive and salt-intolerant.[^uf-hs1519][^uf-gs-jaboticaba] Consistent drip irrigation sustains vigorous growth, while well-timed dry-season watering after a cool non-freezing spell triggers heavy multiple flowering flushes (up to 3–4+ crops annually on `'Sabará'`).[^morton-jaboticaba][^uf-hs1519] Avoid prolonged freezes below -2 °C (28.4 °F) on sensitive cultivars.[^uf-hs1519]

<a id="juvenile-period-and-clones"></a>
Standard seed-grown trees take **8–10 (up to 15) years** to bear first fruit, whereas air-layered or top-cleft grafted clones fruit several years earlier, and precocious `'Red Hybrid'` selections often produce crops within 3–5 years.[^uf-hs1519][^morton-jaboticaba] Group-planted trees cross-pollinate and generally yield far better than solitary trees.[^morton-jaboticaba]

## Fast postharvest fermentation and preparation cautions

<a id="rapid-fermentation-spoilage"></a>
Fruits mature rapidly—about **25–45 days** (or 1–3 months in some selections) after bloom—and possess a notoriously fleeting fresh shelf life: berries **ferment and spoil within 1–3 days at room temperature** and hold only ~3–4 days refrigerated unless packed shallowly in vented clamshells, cold-water washed, and pre-chilled in the field.[^uf-gs-jaboticaba][^uf-hs1519][^morton-jaboticaba][^ctahr-fn36]

<a id="skin-tannin-and-seed-caution"></a>
**Preparation & tannin caution:** Squeeze to pop the white translucent sweet-tart pulp out while **discarding the 1–5 seeds**; because peels carry concentrated tannins and polyphenols (anthocyanins, catechins, ellagic acid), Morton advises avoiding frequent high-volume skin ingestion and peeling at least half to most fruits when making juice, jam, or wine.[^morton-jaboticaba][^uf-hs1519]

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Material and selection | Pick **grafted/air-layered clones** (`'Sabará'` multi-crop sweet, rust-prone; `'Paulista'` rust-resistant single crop) or **precocious `'Red Hybrid'`** (3–5 yr) over unvalidated seed (8–15 yr); [consider grouping >=2 trees for pollination](../procedures/establish-jaboticaba.md#material-and-pollination) |
| Site, soil, and pH | Full sun to partial high shade (30–60% shade tolerated young); **acidic pH 5.0–6.0**, moist, salt-free; use **acidified containers** on high-pH limestone; [site away from staining patios/walkways](../procedures/establish-jaboticaba.md#site-and-acid-soil) |
| Planting and spacing | Transplant from containers at same grade without cutting deep mulch off trunk; space **3–4.5 m (10–15 ft)** in gardens or **9 m (30 ft)** in large orchards; [containers hold shallow roots long-term](../procedures/establish-jaboticaba.md#spacing-and-containers) |
| Water, feeding, and pruning | **Steady drip moisture** (never drought-dry blooms); low-salt organic slow-release (e.g., 4-3-4 + Ca/Mg/S) avoiding rainy-season N leaching; [clear interior light to trunk without stripping fruiting wood](../procedures/establish-jaboticaba.md#irrigation-nutrition-pruning) |
| Diagnostics / investigate | Interveinal chlorosis = [high pH lockup (check chelated Zn/Mn sensitivity in containers!)](../procedures/establish-jaboticaba.md#diagnostics-rust-chlorosis); yellow-to-dark-brown powdery flower/fruit spots = [rainy-season **fungal rust**](../procedures/establish-jaboticaba.md#diagnostics-rust-chlorosis); leaf-tip browning = drought or salt injury |
| Harvest and postharvest | Pick when deep purple-black (30–45 d post-bloom) within a few days of ripening; [pack 2–3 layers in vented clamshells in shade, cold-wash/pre-chill immediately against 1–3 day fermentation](../procedures/harvest-jaboticaba.md#clamshell-precooling) |
| Safety and preparation | **Spoils/ferments in 1–3 days** unchilled; **discard seeds**; **peel half to most skins** for juice/jam to limit chronic high tannin exposure |
| Sources and gaps | Florida/Hawaii/Brazil sources; optimal container repotting schedules, non-Florida yield benchmarks, and comparative `Meloidogyne` screening beyond `'Sabará'` stay open — see [sources](../sources/jaboticaba-research.md) |

[Establishment & care procedure](../procedures/establish-jaboticaba.md) · [Harvest & postharvest procedure](../procedures/harvest-jaboticaba.md) · [Sources & synthesis](../sources/jaboticaba-research.md).

[^grin-cauliflora]: [USDA-ARS GRIN-Global — Taxon: Plinia cauliflora (Mart.) Kausel](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=465344).
[^morton-jaboticaba]: [Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/jaboticabas.html).
[^uf-hs1519]: [Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)](https://ask.ifas.ufl.edu/publication/HS1519/pdf).
[^uf-gs-jaboticaba]: [UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)](https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/).
[^nparks-cauliflora]: [Singapore NParks Flora & Fauna Web — Plinia cauliflora (DC.) Kausel](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3216).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^pmc-7582703]: [Volatile Compounds and Physicochemical Quality of Four Jabuticabas (Plinia sp.), Molecules (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7582703/).
