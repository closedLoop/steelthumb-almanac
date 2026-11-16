---
type: Crop
title: Agretti
description: Mediterranean annual halophyte (Soda inermis Fourr., syn. Salsola soda L.; barba di frate) prized for crisp young pine-needle stems, fresh short-lived spiral-embryo seed, direct-seeded tenderness, and clear separation from Asian land seaweed (Salsola komarovii).
status: draft
sources:
- id: grin-agretti
  title: 'USDA-ARS GRIN-Global — Salsola soda L. (synonym of Soda inermis Fourr.)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32815
- id: ipni-soda-inermis
  title: International Plant Names Index — Soda inermis Fourr.
  resource: https://www.ipni.org/n/167375-1
- id: rhs-agretti
  title: RHS Plant Finder — Salsola soda (barilla plant / agretti)
  resource: https://www.rhs.org.uk/plants/161061/salsola-soda/details
- id: magrini-2021
  title: 'Magrini et al. (2021) — Seed germination protocols in the genus Salsola (Flora Mediterranea 31)'
  resource: https://herbmedit.org/storage/1530/FL31_299-304.pdf
- id: farmacie-agretti
  title: Farmacie Isolde — Agretti (Salsola soda) Seed Viability & Sowing Guide
  resource: https://www.farmacieisolde.com/new-seeds/agretti
- id: frontiers-2022
  title: 'Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full
- id: pmc9658283
  title: 'Atzori et al. (2022) — Intercropping Lactuca sativa and Salsola soda in a Saline Hydroponic Medium'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9658283/
- id: pmc13415321
  title: 'Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/
- id: pmc9921767
  title: 'Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/
- id: pmc9412391
  title: 'Landi et al. (2022) — Isolation, Characterization and Biological Action of Type-1 Ribosome-Inactivating Proteins from Salsola soda L.'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9412391/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-vs-komarovii
    kind: descriptive
    statement: True Mediterranean agretti (barba di frate, barilla plant, roscano) is Soda inermis Fourr. (synonym Salsola soda L.) in family Amaranthaceae, a coastal annual 20 to 120 cm tall with semi-cylindrical fleshy green-to-reddish leaves (2 to 7 cm long, 2 mm wide) and spineless fruiting perianths—botanically distinct from prickly tumbleweeds (Salsola tragus) and from East Asian land seaweed / okahijiki (Salsola komarovii Iljin).
    applicability:
      conditions: Botanical seed labeling and culinary separation across European agretti and Japanese saltwort.
    evidence:
    - source_id: grin-agretti
      relation: supports
      locator: Taxon Salsola soda L. -> Soda inermis Fourr.
    - source_id: ipni-soda-inermis
      relation: supports
      locator: Soda inermis Fourr. (non Kali soda Moench)
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.1 (20–120 cm, 2–7 cm leaves, taxonomy)
    - source_id: pmc13415321
      relation: supports
      locator: Background & Section 2.2 (Soda inermis Adriatic ecology & VU conservation status)
  - id: short-seed-longevity
    kind: recommendation
    statement: Sow freshly harvested current-season seed immediately upon receipt and do not stockpile packets across seasons, because agretti seed viability collapses sharply beyond roughly 3 months in ambient storage and typically lasts well under 1 year, even though fresh spiral-embryo seeds germinate rapidly (1 to 3 days at 98 to 100% under 10 to 30 °C) before aging sets in.
    quantity:
      property: ambient_seed_viability_window
      min: 3
      max: 12
      unit: months
    applicability:
      conditions: Ambient packet storage and multi-season seed ordering; wild populations in Croatia carry Vulnerable conservation status so sow cultivated seed rather than stripping sparse wild stands.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Field experiment (poor viability beyond 3 months; 2019–2020 failures)
    - source_id: farmacie-agretti
      relation: supports
      locator: Seed viability (<1 yr) & generous sowing guidance
    - source_id: magrini-2021
      relation: supports
      locator: Introduction & Observations (spiral embryo, 1–3 d, 98–100% at 10–30 °C)
    - source_id: pmc13415321
      relation: supports
      locator: Introduction (Croatian Red List VU status)
  - id: substrate-and-companion-limits
    kind: descriptive
    statement: S. inermis grows happily in ordinary sunny well-worked beds irrigated with freshwater or rainwater yet produces higher fresh shoot weight under moderate salinity (12 dS/m in 15% seawater hydroponics) and tolerates high boron and selenium; do not extrapolate soil salt-desalting companion use to closed hydroponics, where co-cultivating lettuce with S. soda failed to protect lettuce from salt stress.
    applicability:
      conditions: Home garden soil beds vs saline coastal plots vs closed hydroponic intercropping.
    evidence:
    - source_id: farmacie-agretti
      relation: supports
      locator: Cultivation & soil-salinity companion summary
    - source_id: pmc9658283
      relation: supports
      locator: Abstract & Table 2 (44.1–47.5 g FW vs 31.3 g; failed L. sativa rescue)
    - source_id: frontiers-2022
      relation: supports
      locator: Abstract (10 dS/m soil, 3–8 dS/m water, B/Se tolerance)
  - id: harvest-and-safety
    kind: recommendation
    statement: Harvest slender succulent leaves and upper shoots young before thick woody lower stems form (preferring direct seeding to minimize stem woodiness), cook or steam lightly for typical Italian and Adriatic preparations (raw use is traditionally limited to tender young seedlings/shoots and cooking above 76 °C unfolds type-1 ribosome-inactivating sodins concentrated in seeds), and avoid growing culinary batches on selenium- or toxic-mineral-contaminated soils without residue checks.
    applicability:
      conditions: Fresh kitchen harvests and culinary soil hygiene.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Harvest (1 cm cut) & Discussion (direct-seeding tenderness; Na 5–9.8% DW; Se 88 ug/100g FW)
    - source_id: pmc9412391
      relation: supports
      locator: Abstract & Sections 2.2, 2.4 (seed sodin 5 Tm 76.03 °C vs low leaf sodin eL)
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.2 (steamed/sautéed/lemon & Gargano seedling prep)
    - source_id: rhs-agretti
      relation: supports
      locator: Harvest cutting above growth points & cool poor-soil start
---

# Agretti

<a id="identity-vs-komarovii"></a>
True Mediterranean agretti (*barba di frate*, barilla plant, *roscano*) is *Soda inermis* Fourr. (synonym *Salsola soda* L.) in family Amaranthaceae,[^grin-agretti][^ipni-soda-inermis] a coastal annual 20 to 120 cm tall with semi-cylindrical fleshy green-to-reddish leaves (2 to 7 cm long, 2 mm wide) and spineless fruiting perianths—botanically distinct from prickly tumbleweeds (*Salsola tragus*) and from East Asian land seaweed / *okahijiki* (*Salsola komarovii* Iljin).[^pmc9921767][^pmc13415321]

<a id="short-seed-longevity"></a>
Sow freshly harvested current-season seed immediately upon receipt and do not stockpile packets across seasons, because agretti seed viability collapses sharply beyond roughly 3 months in ambient storage[^frontiers-2022] and typically lasts well under 1 year,[^farmacie-agretti] even though fresh spiral-embryo seeds germinate rapidly (1 to 3 days at 98 to 100% under 10 to 30 °C) before aging sets in.[^magrini-2021] Because wild Dalmatian stands are classified Vulnerable, cultivate only commercial or saved garden seed rather than foraging scarce wild colonies.[^pmc13415321]

<a id="substrate-and-companion-limits"></a>
*S. inermis* grows happily in ordinary sunny well-worked beds irrigated with freshwater or rainwater yet produces higher fresh shoot weight under moderate salinity (12 dS/m in 15% seawater hydroponics) and tolerates high boron and selenium;[^farmacie-agretti][^frontiers-2022] do not extrapolate soil salt-desalting companion use to closed hydroponics, where co-cultivating lettuce with *S. soda* failed to protect lettuce from salt stress.[^pmc9658283]

<a id="harvest-and-safety"></a>
Harvest slender succulent leaves and upper shoots young before thick woody lower stems form (preferring direct seeding to minimize stem woodiness),[^frontiers-2022] cook or steam lightly for typical Italian and Adriatic preparations[^pmc9921767] (raw use is traditionally limited to tender young seedlings/shoots and cooking above 76 °C unfolds type-1 ribosome-inactivating sodins concentrated in seeds),[^pmc9412391] and avoid growing culinary batches on selenium- or toxic-mineral-contaminated soils without residue checks.[^frontiers-2022][^rhs-agretti]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Verified current-season *Soda inermis* (*Salsola soda*) seed bought fresh right before sowing—discard year-old leftover packets; distinct from East Asian *Salsola komarovii*[^grin-agretti][^frontiers-2022] |
| Site / Soil / pH | Full bright sun in unfertilized/lean, well-worked draining garden soil (freshwater or brackish beds up to ~10 dS/m work well) in [Establish agretti](../procedures/establish-agretti.md) |
| Planting / Spacing / Propagules | Direct-sow cool early spring (Mar–Apr in UK/Italy, late autumn in warm Adriatic zones) at ~1 cm seed spacing rather than transplanting older plugs (`20 × 50 cm` only if module-started); overnight soak optional in [Establish agretti](../procedures/establish-agretti.md) |
| Care / Moisture / Regrowth | Water regularly (~`100% ETo` yields best fresh tenderness without stress phenolics); skip rich fertilizer so tender chive-like growth does not turn coarse in [Establish agretti](../procedures/establish-agretti.md) |
| Diagnostics / Investigate | Diagnose 0%–patchy emergence first as aged dead seed (> 3–12 months old), slow patchy emergence in dried cool soil (~1 mo in Apulia) vs rapid fresh lab germination, and woody fibrous stems as delayed harvest or transplanted-plug aging in [Harvest agretti](../procedures/harvest-agretti.md) |
| Harvest & Postharvest | Snip crisp green upper stems `1 cm` above soil or above growth points (`40–69 DAS` in warm climates; May–June in spring Mediterranean plantings) before woody branching; steam/boil lightly (`> 76 °C` thermal RIP margin) and dress with lemon/olive oil in [Harvest agretti](../procedures/harvest-agretti.md) |
| Safety / Toxins / Lookalikes | Do not consume mature seeds (concentrated `sodin 1–5` RIPs; `Tm 76.03 °C`); restrict sodium (`5–9.8% DW` in saline plots) and test high-Se/B drainage soils before eating (`~88 ug Se/100 g FW` in seleniferous brine trials); separate from prickly *S. tragus* & vulnerable wild Adriatic populations[^pmc9412391][^frontiers-2022][^pmc13415321] |
| Sources / Gaps | [Source inspection](../sources/agretti-research.md) reconciles lab spiral-embryo `1–3 d` emergence vs ~1–3 week garden packets, seed storage-temperature thresholds, and unmeasured chilled shelf life |

Historical barilla soda-ash incineration (`Na2CO3` for glass and soap making) sits outside this fresh culinary vegetable scope.[^pmc9921767] No supplied field report is attached.

[^grin-agretti]: [USDA-ARS GRIN-Global — Salsola soda L. (synonym of Soda inermis Fourr.)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=32815).
[^ipni-soda-inermis]: [International Plant Names Index — Soda inermis Fourr.](https://www.ipni.org/n/167375-1).
[^rhs-agretti]: [RHS Plant Finder — Salsola soda (barilla plant / agretti)](https://www.rhs.org.uk/plants/161061/salsola-soda/details).
[^magrini-2021]: [Magrini et al. (2021) — Seed germination protocols in the genus Salsola (Flora Mediterranea 31)](https://herbmedit.org/storage/1530/FL31_299-304.pdf).
[^farmacie-agretti]: [Farmacie Isolde — Agretti (Salsola soda) Seed Viability & Sowing Guide](https://www.farmacieisolde.com/new-seeds/agretti).
[^frontiers-2022]: [Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full).
[^pmc9658283]: [Atzori et al. (2022) — Intercropping Lactuca sativa and Salsola soda in a Saline Hydroponic Medium](https://pmc.ncbi.nlm.nih.gov/articles/PMC9658283/).
[^pmc13415321]: [Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast](https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/).
[^pmc9921767]: [Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region](https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/).
[^pmc9412391]: [Landi et al. (2022) — Isolation, Characterization and Biological Action of Type-1 Ribosome-Inactivating Proteins from Salsola soda L.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9412391/).
