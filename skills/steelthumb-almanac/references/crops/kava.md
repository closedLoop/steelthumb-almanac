---
type: Crop
title: 'Kava (Piper methysticum)'
description: 'Sterile triploid/dioecious Pacific Island Piperaceae cultigen propagated solely via clonal woody stem-node cuttings for noble chemotype roots and peeled basal stumps, excluding hepatotoxic peelings and green aerial parts.'
status: draft
sources:
  - id: grin_kava
    title: 'USDA-ARS GRIN-Global: Piper methysticum G. Forst.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28587'
  - id: ctahr_fn72
    title: 'UH CTAHR F_N-72: Cultivation of Awa (Piper methysticum) in Hawaii'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf'
  - id: ctahr_pd28
    title: 'UH CTAHR PD-28: Kava Dieback and Root Rot'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf'
  - id: ctahr_pd66
    title: 'UH CTAHR PD-66: Phoma Shot Hole of Awa (Kava)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf'
  - id: spc_kava
    title: 'SPC: Pacific Kava — A Producer Guide'
    resource: 'https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf'
  - id: nelson_agroforestry
    title: 'Agroforestry.net: Piper methysticum (Kava) Specialty Crop Profile'
    resource: 'https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf'
  - id: harc_awa
    title: 'Hawaii Agriculture Research Center (HARC): Awa Propagation and Harvest Poster'
    resource: 'https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf'
  - id: kisc_false_kava
    title: 'Kauai Invasive Species Committee (KISC): False Kava (Piper auritum) Identification'
    resource: 'https://www.kauaiisc.org/pests/false-kava/'
  - id: fao_who_2016
    title: 'FAO/WHO: Kava — A Review of the Safety of Traditional and Recreational Beverage Consumption'
    resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content'
  - id: tari_2026
    title: 'Dry Kava Quality Control: Chemotypes, Flavokavain B, Acetonic Absorbance, and Oven Moisture Validation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  relations: []
  claims:
    - id: kava-sterile-clonal-origin
      kind: descriptive
      statement: 'Piper methysticum is a dioecious, functionally sterile Pacific Island cultigen domesticated roughly 3,000 years ago that rarely produces viable seed and must be propagated exclusively by clonal woody stem-node cuttings.'
      evidence:
        - source_id: grin_kava
          relation: supports
          locator: 'Taxon record (Piperaceae)'
        - source_id: spc_kava
          relation: supports
          locator: 'Domestication history and vegetative propagation chapters'
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Propagation via >=12 mm stem cuttings'
    - id: kava-tropical-humus-drainage-site
      kind: recommendation
      statement: 'Cultivate kava in frost-free, humid tropical/subtropical climates (1,900-4,570 mm rainfall, 20-25 degC mean temperature) on deep, friable, organic-matter-rich soils at pH 5.5-6.5 with zero standing water and windbreak protection, starting under 60-80% nursery shade and hardening to ~30% field shade.'
      quantity:
        property: soil-ph
        min: 5.5
        max: 6.5
        unit: pH
        basis: 'recommended fertile friable rootbed acidity'
      applicability:
        conditions:
          - 'zero waterlogging to prevent Pythium splendens root rot'
          - 'windbreaks sited 3.0-4.5 m (10-15 ft) from rows'
      evidence:
        - source_id: nelson_agroforestry
          relation: supports
          locator: 'Site, pH 5.5-6.5, rainfall (1900-4570 mm), and temperature (20-25 C, 15-35 C extremes)'
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Drainage mounds, nematode-isolating raised media, 60-80% nursery / 30% field shade, windbreaks'
    - id: kava-noble-vs-tudei-chemotype
      kind: recommendation
      statement: 'Plant only Noble cultivars (kavain/dihydrokavain-dominant chemotypes such as 245, 246, or 426,351; flavokavain B <0.2% w/w; Codex CXS 336R-2020 400 nm acetonic absorbance <=0.9 and Vanuatu 440 nm <=0.42) rather than Tudei (two-day) or Wichmannii types (>=0.2% FKB).'
      quantity:
        property: noble-flavokavain-b-limit
        min: 0
        max: 0.2
        unit: '%'
        basis: 'maximum w/w FKB threshold separating Noble (<0.2%) from Tudei (>=0.2%)'
      evidence:
        - source_id: tari_2026
          relation: supports
          locator: 'Chemotypes, FKB <0.2% threshold, and Codex CXS 336R-2020 absorbance limits'
        - source_id: fao_who_2016
          relation: supports
          locator: 'Noble vs non-noble risk factors and FKB liver toxicity concern'
    - id: kava-root-stump-kavalactone-gradient
      kind: descriptive
      statement: 'Kavalactones concentrate most strongly below ground: dry-weight concentration spans 15-20% in lateral roots (waka), 8-12% in the peeled basal stump (lewena), and 5-8% in the bottom 20 cm basal stem, dropping to 2-5% in upper stems and <1-2% in leaves.'
      quantity:
        property: lateral-root-kavalactones
        min: 15
        max: 20
        unit: '%'
        basis: 'dry-weight total kavalactone range in true lateral roots (waka)'
      evidence:
        - source_id: spc_kava
          relation: supports
          locator: 'Kavalactone concentration gradient across roots, stump, basal stem, and foliage'
    - id: kava-multiyear-harvest-gentle-dry
      kind: recommendation
      statement: 'Harvest mature clumps after 3-5+ years (2 years in select early Hawaiian cultivars or 22-24 months salvage under severe Phoma rot), pressure-wash cleanly, peel stumps/basal chips, and either freeze fresh pulp or gently dry below 38 degC (<100 degF) on raised clean racks to <=12% moisture.'
      quantity:
        property: mature-harvest-age
        min: 3
        max: 5
        unit: years
        basis: 'standard Pacific/Hawaiian field maturity for full root mass and kavalactone titer'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Harvest >=3 yr, root slice bite check, and <38 C (<100 F) drying'
        - source_id: nelson_agroforestry
          relation: supports
          locator: '9-27 kg fresh yield (2-5 yr), early 2-yr cultivars, and <=12% storage moisture'
        - source_id: harc_awa
          relation: supports
          locator: '3-5 yr harvest, pressure washing, and fresh-frozen pulp workflow'
        - source_id: ctahr_pd66
          relation: qualifies
          locator: 'Early 22-24 month salvage under severe Phoma shot hole'
        - source_id: spc_kava
          relation: supports
          locator: '3-4+ yr Vanuatu/Pacific maturity and raised sanitary drying off bare ground'
        - source_id: tari_2026
          relation: supports
          locator: '<=12% moisture target and avoidance of prolonged high-heat degradation'
    - id: kava-strict-toxic-aerial-peeling-exclusion
      kind: recommendation
      statement: 'Strictly exclude photosynthetic green stems, leaves, and unpeeled rootstock/stump bark peelings from beverages and extracts because aerial tissues contain the cytotoxic alkaloid pipermethystine and peelings carry uncharacterized hepatotoxic suspects.'
      evidence:
        - source_id: fao_who_2016
          relation: supports
          locator: 'Safety review (pipermethystine in leaves/stems and unpeeled skin risk)'
        - source_id: nelson_agroforestry
          relation: supports
          locator: 'Zero-aerial export and food-use boundary'
        - source_id: spc_kava
          relation: supports
          locator: 'Peeling stump/basal portions before drying'
    - id: kava-safety-solvent-cyp450-dermopathy
      kind: recommendation
      statement: 'Separate traditional cold-water aqueous infusions (22-28 degC) from concentrated acetone/ethanol extracts (30-70% kavalactones); kava inhibits CYP450 enzymes (CYP2D6, 3A4, 2C9, 2C19, 1A2), risks synergistic liver injury with alcohol, pre-existing hepatic disease, or hepatotoxic drugs, elevates GGT in heavy consumers, and causes reversible scaly kava dermopathy above ~435 g/week.'
      evidence:
        - source_id: fao_who_2016
          relation: supports
          locator: 'Aqueous vs organic extract pharmacology, CYP450 interactions, GGT, and >435 g/wk dermopathy'
        - source_id: tari_2026
          relation: supports
          locator: 'Cold-water extraction at 22-28 C'
    - id: kava-false-kava-lookalike-diagnostics
      kind: recommendation
      statement: 'Verify true Piper methysticum by palmate leaf veins radiating from the leaf base and absence of anise odor; reject invasive false kava (Piper auritum), which has pinnate central mid-veins, unequal lobed leaf bases, spreading suckers, lacks kavalactones, and smells strongly of safrole root-beer/anise when crushed.'
      evidence:
        - source_id: kisc_false_kava
          relation: supports
          locator: 'Piper auritum vs Piper methysticum morphological and safrole-odor field key'
        - source_id: spc_kava
          relation: supports
          locator: 'Appendix B (False kava P. auritum / P. aduncum exclusion)'
---

# Kava (*Piper methysticum*)

<a id="kava-sterile-clonal-origin"></a>Kava (`*Piper methysticum*`, known as `*ʻawa*` in Hawaiʻi, `*yaqona*` in Fiji, and `*sakau*` in Pohnpei) is a slow-growing tropical perennial shrub in the pepper family (*Piperaceae*), domesticated ~3,000 years ago across Melanesia and Polynesia.[^grin_kava][^spc_kava][^harc_awa] Functionally sterile and dioecious, true kava virtually never sets viable seed and depends entirely on clonal propagation from mature woody stem-node cuttings.[^ctahr_fn72][^spc_kava]

<a id="kava-noble-vs-tudei-chemotype"></a>Cultivar selection is the cornerstone of safe cultivation and food quality: grow strictly verified **Noble cultivars** characterized by kavain/dihydrokavain-dominant chemotypes (`245`, `246`, `426,351`), **flavokavain B (`FKB`) `< 0.2%` w/w**, and acetonic absorbance **`<= 0.9` at `400 nm`** (Codex Regional Standard CXS 336R-2020; **`<= 0.42` at `440 nm`** in Vanuatu export screens), avoiding non-noble **Tudei** (`>= 0.2% FKB`) or **Wichmannii** accessions linked to prolonged sluggishness, nausea, and liver toxicity concerns.[^tari_2026][^fao_who_2016]

## Quick Reference

| Attribute | Summary |
| --- | --- |
| Material | Sterile triploid/dioecious tropical woody pepper shrub; grow strictly **Noble** cultivars (`< 0.2%` FKB, e.g., `'Moi'`, `'Mahakea'`, `'Nēnē'`)[^grin_kava][^ctahr_pd66][^tari_2026] |
| Site, Soil & pH | Humid frost-free (`1,900–4,570 mm`, `20–25 °C`), windbreaks `3.0–4.5 m` off rows; deep friable humus-rich well-drained beds, **`pH 5.5–6.5`**; `60–80%` nursery -> `~30%` field shade[^nelson_agroforestry][^ctahr_fn72] |
| Propagation & Planting | Clonal `>= 12 mm` woody mid-stem cuttings (discard soft top 2 nodes), pre-pruned `2 wk` prior, rooted `2.5–3 mo` in sphagnum or trenches; space `1.2–1.8 x 1.8 m` (hand) or `2.4–3.0 m` (backhoe)[^ctahr_fn72][^spc_kava][^harc_awa] |
| Care & Fertility | Moderate balanced fertility (excess N draws aphids + burns roots); clean tools between mother plants; raised nematode-free `3:2` compost:cinder beds optional[^ctahr_fn72][^ctahr_pd28] |
| Diagnostics & Investigate | **Kava dieback (CMV + aphids):** mottled stunted shoots -> rogue & sanitize; ***Pythium splendens*:** waterlogged wilt/root rot; ***Phoma* shot hole:** `1.5–3 mm` perforated spots & necrotic stem cracks; **root-knot nematodes:** galled cracking roots[^ctahr_pd28][^ctahr_pd66] |
| Harvest & Curing | Harvest `3–5+ yr` (`9–27 kg` fresh root+stump/plant); pressure-wash, **peel stump/basal bark**, process fresh/frozen or dry `< 38 °C` (`< 100 °F`) off ground to `<= 12%` moisture (`15–20%` KL roots, `8–12%` stump)[^ctahr_fn72][^spc_kava][^nelson_agroforestry][^tari_2026] |
| Safety & Lookalikes | **EXCLUDE green stems, leaves, & peels** (**pipermethystine** cytotoxicity); cold-water extract `22–28 °C` only (vs 30–70% solvent extracts); **CYP450** / alcohol / liver-disease / co-med caution + dermopathy `> 435 g/wk`; reject ***Piper auritum* false kava** (pinnate veins, safrole root-beer scent)[^fao_who_2016][^kisc_false_kava] |
| Sources & Gaps | [Kava Sources](../sources/kava-research.md); gaps: long-term quantitative fertilizer NPK curves and precise cultivar-by-chemotype drought thresholds |

## Site Specialization, Propagation & Diagnostics

<a id="kava-tropical-humus-drainage-site"></a>Kava demands continuous humid warmth (`20–25 °C` mean annual temperature, tolerated `15–35 °C`), heavy rain (`1,900–4,570 mm`), shelter from desiccating wind (`10–15 ft` / `3.0–4.5 m` windbreak setback), and exceptionally porous, humus-rich, slightly acidic loam (`pH 5.5–6.5`).[^nelson_agroforestry][^ctahr_fn72] Stagnant water or compacted subsoil rapidly incites lethal ***Pythium splendens* root rot**, for which zero chemical fungicides are registered; container growers often use raised `60–90 cm` mesh cages filled with `3:2` compost:volcanic cinder over concrete or weedmat to isolate clumps from both standing water and ***Meloidogyne* root-knot nematodes**.[^ctahr_fn72][^ctahr_pd28]

See [Establish Kava](../procedures/establish-kava.md) for node selection, tool sanitation against CMV kava dieback, shade hardening (`60–80%` nursery to `~30%` field), and *Phoma* shot-hole cultivar resistance (`'Nēnē'` vs susceptible `'Mapulehu'`).[^ctahr_pd66]

<a id="kava-false-kava-lookalike-diagnostics"></a>Never propagate misidentified ***Piper auritum* ("false kava")**: unlike true *P. methysticum*—whose veins radiate **palmately** from the leaf base and whose foliage lacks any licorice scent—*P. auritum* shows a single central **pinnate mid-vein**, strongly unequal lobed leaf bases, rapid underground root suckering (~2x growth rate), zero kavalactones, and a strong **root-beer / safrole** aroma when bruised.[^kisc_false_kava][^spc_kava]

## Harvest Parts, Postharvest Drying & Food-Safety Boundaries

<a id="kava-root-stump-kavalactone-gradient"></a>Active kavalactones (kavain, dihydrokavain, methysticin, dihydromethysticin, yangonin, desmethoxyyangonin) concentrate underground: lateral roots (`waka`) reach **`15–20%`** dry weight and peeled basal stump/corm (`lewena`) holds **`8–12%`**, whereas basal 20 cm stem peelings/stems hold `5–8%`, upper green stems `2–5%`, and leaves `< 1–2%`.[^spc_kava]

<a id="kava-multiyear-harvest-gentle-dry"></a>Digging typically waits **`3–5+ years`** (`9–27 kg` fresh rootstock + roots per plant; early Hawaiian `'Papa Kea'` and `'Honokane Iki'` reach market weights near `2 years`, and severely *Phoma*-infected stands can be salvage-dug at `22–24 months`).[^ctahr_fn72][^nelson_agroforestry][^harc_awa][^ctahr_pd66] Fresh clumps can be pressure-washed, macerated, and frozen immediately as whole wet pulp, or sliced cleanly off bare soil and dehydrated gently **`< 38 °C` (`< 100 °F`)** down to **`<= 12%` moisture**—avoiding high-heat cooking flavors and under-dried moisture pockets that trigger mold or false-low acetonic absorbance QC errors.[^ctahr_fn72][^spc_kava][^tari_2026]

<a id="kava-strict-toxic-aerial-peeling-exclusion"></a>**Zero-Aerial & Peel Exclusion Rule:** Discard all photosynthetic green stems, leaves, and outer stump/basal bark peelings—these fractions carry the cytotoxic piperidine alkaloid **pipermethystine** and uncharacterized phytochemicals implicated in early-2000s hepatotoxicity cases.[^fao_who_2016][^nelson_agroforestry][^spc_kava]

<a id="kava-safety-solvent-cyp450-dermopathy"></a>**Extraction Solvent, CYP450 & Chronic Intake Cautions:** Traditional preparation macerates peeled roots solely in cool ambient water (`22–28 °C`), which yields a far milder emulsion than organic acetone/ethanol extracts (`2–10x` concentrated up to `30–70%` kavalactones).[^fao_who_2016][^tari_2026] Kava bioactives inhibit multiple **cytochrome P450** enzymes (`CYP2D6`—poorly metabolized in `~7%` of Caucasians—plus `3A4`, `2C9`, `2C19`, `1A2`, `1A1`); avoid co-ingestion with alcohol, hepatotoxic herbs, or prescription drugs, abstain in pre-existing liver disease or elevated **GGT**, and note heavy chronic intake (`> 435 g/week` dry powder) causes reversible scaly **kava dermopathy**.[^fao_who_2016] See [Harvest and Cure Kava](../procedures/harvest-kava.md) and [Kava Sources](../sources/kava-research.md).

[^grin_kava]: USDA-ARS GRIN-Global — *Piper methysticum*: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28587
[^ctahr_fn72]: UH CTAHR `F_N-72` — *Cultivation of Awa in Hawaii*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf
[^ctahr_pd28]: UH CTAHR `PD-28` — *Kava Dieback and Root Rot*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf
[^ctahr_pd66]: UH CTAHR `PD-66` — *Phoma Shot Hole of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf
[^spc_kava]: SPC (2001) — *Pacific Kava: A Producer's Guide*: https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf
[^nelson_agroforestry]: Agroforestry.net — *Piper methysticum (Kava) Specialty Crop Profile*: https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf
[^harc_awa]: HARC — *Awa Propagation and Harvest Poster*: https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf
[^kisc_false_kava]: Kauai Invasive Species Committee — *False Kava (Piper auritum)*: https://www.kauaiisc.org/pests/false-kava/
[^fao_who_2016]: FAO/WHO (2016) — *Kava Safety Review*: https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content
[^tari_2026]: Tari et al. (2026) — *Dry Kava QC & Oven Moisture Validation*: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/
