---
type: Crop
title: Bilimbi
description: 'Averrhoa bilimbi (cucumber tree / tree-sorrel), an ultra-tropical cauliflorous Oxalidaceae cousin of starfruit bearing intensely sour green-yellow fruits with high oxalic acid and severe CKD neurotoxicity / acute oxalate nephropathy hazards.'
status: draft
tags:
- crop
- fruit-and-nut
- oxalidaceae
- averrhoa
- cauliflorous
- perennial
- tropical
- oxalate-hazard
- neurotoxin-hazard
sources:
- id: grin-bilimbi
  title: 'USDA-ARS GRIN-Global — Taxon: Averrhoa bilimbi L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=6157
- id: morton-bilimbi
  title: 'Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/bilimbi.html
- id: nparks-bilimbi
  title: 'Singapore NParks Flora & Fauna Web — Averrhoa bilimbi L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2735
- id: icraf-bilimbi
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: ctahr-fn49
  title: 'Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
- id: pmc-8728385
  title: 'Koh-Wei Wong and Meryl Grace Lansing — Case of acute kidney injury due to bilimbi fruit ingestion, BMJ Case Reports (2021) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8728385/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-bilimbi
    kind: descriptive
    statement: 'Bilimbi (Averrhoa bilimbi L., Oxalidaceae; also called cucumber tree or tree-sorrel) is a long-lived tropical cauliflorous tree reaching 5–10 m tall with trunk-borne purplish-red flower clusters and 4–10 cm cylindrical, intensely sour green-to-ivory berries.'
    applicability:
      conditions: 'Close congener of starfruit (Averrhoa carambola), domesticated across humid Maritime Southeast Asia and grown across tropical gardens.'
    evidence:
    - source_id: grin-bilimbi
      relation: supports
      locator: Nomenclature and Common Names
    - source_id: morton-bilimbi
      relation: supports
      locator: Description and Origin and Distribution
    - source_id: nparks-bilimbi
      relation: supports
      locator: Description and Ethnobotany
  - id: ultra-tropical-requirements
    kind: recommendation
    statement: 'Grow bilimbi strictly in frost-free, wind-sheltered full sun (0–1,200 m elevation) with evenly distributed moisture punctuated by a 2–3 month dry season and freely draining fertile soil (preferring slightly acidic moist loam, though adapting to sand and limestone).'
    applicability:
      conditions: 'More cold-sensitive than starfruit, particularly when young; shade severely stunts growth.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Climate and Soil
    - source_id: icraf-bilimbi
      relation: supports
      locator: Ecology and Biophysical Limits, p. 2
    quantity:
      property: dry_season_duration_months
      unit: month
      min: 2
      max: 3
  - id: fragile-dark-green-harvest
    kind: recommendation
    statement: 'Hand-pick bilimbis individually or in trunk clusters when darker green for crisp culinary firmness (fully ripe yellow-ivory fruit softens and drops rapidly), pack no deeper than 2–3 layers in vented clamshells, and cool in the field to hold ~1 week—or slice and dry for pantry preservation.'
    applicability:
      conditions: 'Thin tender skin bruises immediately; unrefrigerated fresh fruit lasts only a few days.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Bilimbi, p. 3
    - source_id: morton-bilimbi
      relation: supports
      locator: Season, Harvesting and Keeping Quality
    quantity:
      property: maximum_clamshell_pack_layers
      unit: count
      min: 2
      max: 3
  - id: high-oxalate-and-ckd-hazard
    kind: recommendation
    statement: 'DO NOT consume bilimbi in any form (fresh, juice, dried, cooked, or pickled) if diagnosed with chronic kidney disease (CKD) or dialysis dependence, and avoid concentrated juice or heavy raw/dried intake even with healthy kidneys: bilimbi carries higher oxalic acid concentrations (0.8–7.3 mg/g) than starfruit and causes acute calcium-oxalate nephropathy (AKI) plus caramboxin-mediated CKD neurotoxicity (intractable hiccups, confusion, status epilepticus).'
    applicability:
      conditions: 'Case series document hemodialysis-requiring AKI in healthy individuals drinking pure juice or eating ~1 kg (~40 fruits), heightened on an empty stomach lacking dietary Ca/Mg; peritoneal dialysis is ineffective against caramboxin neurotoxicity.'
    evidence:
    - source_id: pmc-8728385
      relation: supports
      locator: Abstract, Case report, Discussion, and Learning points
  - id: culinary-acid-condiment-role
    kind: recommendation
    statement: 'Use bilimbi strictly as a dilute souring condiment or cooked/pickled ingredient—pricking and soaking overnight (or salting), cooking into curries, relishes, chutneys, or fermented brine pickles—rather than eating raw in bulk or drinking undiluted medicinal juice.'
    applicability:
      conditions: 'Fruit acidity (44.2% juice pH ~4.47) makes plain raw eating unpalatable and concentrates soluble oxalate risk.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Food Uses
    - source_id: pmc-8728385
      relation: supports
      locator: Discussion
---

# Bilimbi

<a id="identity-bilimbi"></a>
**Bilimbi** (*Averrhoa bilimbi* L., Oxalidaceae; **cucumber tree**, **tree-sorrel**, *belimbing buluh*, *kamias*) is an upright tropical evergreen tree reaching 5–10 m with pinnate foliage clustered near branch tips and dramatic **cauliflory**: hairy purplish-red panicles and dense clusters of 4–10 cm cylindrical, faintly 5-angled green-to-ivory fruits bursting directly out of the trunk and thickest limbs.[^grin-bilimbi][^morton-bilimbi][^nparks-bilimbi] Unlike its sweeter cousin [starfruit](starfruit.md) (*Averrhoa carambola*), ordinary bilimbis are violently sour, thin-skinned culinary acidulants reserved for curries, chutneys, pickles, and relishes.[^morton-bilimbi]

## Critical safety: extreme oxalic acid, acute oxalate nephropathy, and CKD neurotoxicity

<a id="high-oxalate-and-ckd-hazard"></a>
**MANDATORY RENAL & TOXIN WARNING:** Belonging to the same Oxalidaceae genus as [starfruit](starfruit.md), *Averrhoa bilimbi* contains **even higher oxalic acid levels (`0.8–7.3 mg/g`)** than *A. carambola* and induces the **same fatal caramboxin neurotoxicity syndrome in renal impairment**:[^pmc-8728385]
- **Absolute CKD/dialysis contraindication:** Dialysis and chronic kidney disease patients eating bilimbi have developed **intractable hiccups, altered mental status, and status epilepticus** attributed to accumulating **caramboxin**, a renal-excreted excitatory neurotoxin (`NMDA/AMPA` agonist, `GABA` inhibitor). Peritoneal dialysis fails to clear caramboxin; urgent intensive hemodialysis or hemoperfusion is required.[^pmc-8728385]
- **Acute oxalate nephropathy in healthy kidneys:** Even individuals with normal baseline kidneys have suffered **acute kidney injury (AKI)**—often requiring hemodialysis (`7 of 10` patients in a Kerala bilimbi-juice case series; another man after eating ~1 kg / ~40 fruits in 24 h)—triggered by calcium-oxalate crystal obstruction of renal tubules and tubular epithelial apoptosis.[^pmc-8728385] Toxicity risk spikes sharply with **concentrated/pure juice**, **large volumes** (or dried bilimbi), and **empty-stomach intake** where gut calcium/magnesium cannot bind soluble oxalate.[^pmc-8728385]

<a id="culinary-acid-condiment-role"></a>
Never drink undiluted bilimbi juice as an herbal tonic or eat fruits in volume; keep healthy-kidney use restricted to small, diluted culinary amounts—cooked in curries, soaked overnight/salted, or cured in brine pickles.[^morton-bilimbi][^pmc-8728385]

## Ultra-tropical siting and fragile harvest

<a id="ultra-tropical-requirements"></a>
Bilimbi is **substantially more frost-sensitive than starfruit**, requiring tropical warmth, cold/wind shelter, and **full sun** (shade severely slows growth).[^morton-bilimbi][^icraf-bilimbi] It performs best with evenly distributed rainfall broken by a **2–3 month dry season** on fertile, moist, slightly acidic, well-drained loam, though it also bears on sand and limestone.[^icraf-bilimbi][^morton-bilimbi]

<a id="fragile-dark-green-harvest"></a>
Pick berries individually or in clusters **when darker green** if crispness and shipping resilience are needed—fully ripe pale-yellow fruit turns soft, jelly-like, and bruised within hours.[^ctahr-fn36][^morton-bilimbi] Pack <=2–3 layers deep in vented clamshells and cool right in the field to hold ~1 week, or slice and dehydrate for pantry storage.[^ctahr-fn36]

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Material and propagation | Mostly **seed-grown** (24 h pre-soak, germinates 14–21 d; stores 6 mo at 5 °C) or **air-layered**; Hawaii also lists grafting (`XX`), while Morton reports poor budding except mature-budwood shield-budding; [sweet-fruited forms remain rare](../procedures/establish-bilimbi.md#seed-and-clonal-disagreement) |
| Site, wind, and pH | **Full sun** mandatory; ultra-tropical frost protection (`more tender than carambola`); wind shelter; well-drained moist slightly acidic loam (tolerates sand/limestone) with [2–3 mo dry season for bloom](../procedures/establish-bilimbi.md#tropical-climate-and-soil) |
| Culture and trunk care | Follow general carambola spacing/feeding benchmarks while keeping **low trunks clear and moist-mulched** for cauliflorous flowers; [thin shading canopy shoots gently without stripping trunk bark](../procedures/establish-bilimbi.md#canopy-and-nutrition) |
| Diagnostics / investigate | Stunted slow growth in otherwise mild weather = [excess shade (`full sun required`)](../procedures/establish-bilimbi.md#diagnostics-shade-cold-rots); rapid tip wilt/dieback after cold nights = frost injury; crushed sour jelly drops = delayed ripe pick |
| Harvest and postharvest | Hand-pick **darker green**; never exceed **2–3 layers** in vented clamshells; [field-cool immediately (~1 wk life) or slice and dry](../procedures/harvest-bilimbi.md#clamshell-and-dehydration) |
| Preparation & Safety (**CRITICAL**) | **Strict CKD/dialysis exclusion (caramboxin neurotoxicity + oxalate)**; **never drink concentrated medicinal juice or consume bulk raw/fasted fruit (AKI oxalate nephropathy)**; [soak/salt, cook, chutney, or brine-pickle cleanly](../procedures/harvest-bilimbi.md#oxalate-renal-warning) |
| Sources and gaps | Purdue/Morton, GRIN, NParks, ICRAF, UH-CTAHR F_N-36/F_N-49, and BMJ Case Reports PMC8728385; formal orchard spacing/NPK trials and sweet-selection availability remain unquantified — see [sources](../sources/bilimbi-research.md) |

[Establishment & care procedure](../procedures/establish-bilimbi.md) · [Harvest & preparation procedure](../procedures/harvest-bilimbi.md) · [Sources & synthesis](../sources/bilimbi-research.md).

[^grin-bilimbi]: [USDA-ARS GRIN-Global — Taxon: Averrhoa bilimbi L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=6157).
[^morton-bilimbi]: [Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/bilimbi.html).
[^nparks-bilimbi]: [Singapore NParks Flora & Fauna Web — Averrhoa bilimbi L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2735).
[^icraf-bilimbi]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).
[^pmc-8728385]: [Koh-Wei Wong and Meryl Grace Lansing — Case of acute kidney injury due to bilimbi fruit ingestion, BMJ Case Reports (2021) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728385/).
