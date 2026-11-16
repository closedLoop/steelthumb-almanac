---
type: Procedure
title: Harvest and postharvest handling for land seaweed Salsola
description: Separate protocols for sanitized 10–15 day okahijiki microgreens versus pre-lignification 40–55 day field shoots, oxalate and sodium precautions, and cold storage.
status: draft
sources:
- id: johnny_2677
  title: Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html
- id: johnny_kgi
  title: How to Grow Saltwort From Seed — Johnny's Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html
- id: pmc10427017
  title: Salinity and nitrogen source affect productivity and nutritional value of edible halophytes
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc12654821
  title: Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/
- id: pmc12662059
  title: 'Microgreens: nutritional properties, health benefits, production techniques, and food safety risks'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/
- id: pmc8953912
  title: 'Genus Salsola: Chemistry, Biological Activities and Future Prospective—A Review'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8953912/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/land-seaweed-salsola.md
  claims:
  - id: lss-microgreen-stage-separation-and-safety
    kind: recommendation
    statement: Harvest microgreen-tray okahijiki cleanly above the substrate at 10 to 15 days under clean seed, substrate, and irrigation sanitation because enteric bacteria and viruses can internalize beyond postharvest wash reach.
    quantity:
      property: microgreen_harvest_window
      unit: days
      min: 10
      max: 15
    evidence:
    - source_id: johnny_2677
      relation: supports
    - source_id: pmc12662059
      relation: supports
  - id: lss-harvest-before-woody-prickly-stage
    kind: recommendation
    statement: Snip tender upper field or hydroponic shoots cleanly as plants establish toward 40 to 55 days—never leaving basal woodiness or prickly mature leaf tips in the edible bunch.
    quantity:
      property: field_harvest_window
      unit: days
      min: 40
      max: 55
    evidence:
    - source_id: johnny_kgi
      relation: supports
    - source_id: johnny_2677
      relation: supports
    - source_id: pmc10427017
      relation: qualifies
  - id: lss-salt-and-oxalate-exposure-control
    kind: recommendation
    statement: Moderate raw portion size for sodium-restricted or oxalate-sensitive consumers and blanch longer stems when desired, noting hydroponic shoots hold 14.7 to 19.4 mg/g DW soluble oxalic acid and salted shoots reach 108.2 mg/g DW sodium.
    quantity:
      property: shoot_oxalic_acid_dwc
      unit: mg/g_DW
      min: 14.7
      max: 19.4
    evidence:
    - source_id: pmc12654821
      relation: supports
    - source_id: pmc10427017
      relation: supports
    - source_id: pmc8953912
      relation: supports
  - id: lss-postharvest-cold-storage
    kind: recommendation
    statement: Chill freshly cut microgreen shoots promptly near 5 °C in clean breathable or modified-atmosphere packs to protect visual quality over roughly 10 days, noting species-specific shelf curves for Salsola komarovii remain unmeasured.
    quantity:
      property: microgreen_cold_storage_temp
      unit: C
      value: 5
    evidence:
    - source_id: pmc12662059
      relation: supports
---

# Harvest and postharvest handling for land seaweed Salsola

This guide covers harvest timing, food-safety boundaries, and culinary preparation for [land seaweed Salsola](../crops/land-seaweed-salsola.md) (*Salsola komarovii* Iljin), separating enclosed microgreen tray production from mature garden or hydroponic cropping.

## 1. Workflow A — Microgreen tray harvest and raw food safety (`10–15 days`)

<a id="lss-microgreen-stage-separation-and-safety"></a>
Okahijiki produces crisp specialty microgreens in **`10–15 days` from sowing**—distinct from whole `3–5 day` dark-grown sprouts and distinct from `40–55 day` field shoots.[^johnny_2677][^pmc12662059]
- **Cut clean above the medium:** Snip light-grown stems with cotyledons and incipient true leaves cleanly above the pad or mix using sanitized shears rather than pulling roots or seed coats into the raw salad bowl.[^pmc12662059]
- **Enforce pre-harvest sanitation:** Foodborne bacteria (*Salmonella*, *Escherichia coli*, *Listeria monocytogenes*) and viral pathogens introduced via contaminated seeds, substrates, or hydroponic nutrient water can migrate into internal edible microgreen tissues where postharvest rinsing or surface sanitation alone is insufficient.[^pmc12662059] Discard trays exposed to questionable water or animal-manure runoff rather than relying on culinary washing.

## 2. Workflow B — Mature bed and hydroponic tender-shoot harvest (`40–55 days`)

<a id="lss-harvest-before-woody-prickly-stage"></a>
For garden, greenhouse pot (`72`-day pre-flowering ceiling in Australian halophyte trials), or `4`-week marine aquaponic modules, harvest tender young shoots continuously once plants are well rooted rather than cutting an overgrown late stand all at once:[^johnny_kgi][^pmc10427017]
- **Cut strictly pre-lignification:** Snap or shear plump, succulent bright-green growing tips and upper foliage **promptly before lower stems turn fibrous and before aging leaf tips harden into prickles**.[^johnny_kgi]
- **Discard woody bases and prickly tips:** Unlike Mediterranean spineless [agretti](../crops/agretti.md), older *Salsola komarovii* plants turn stiff and sharp; leave tougher basal wood on the plant or compost older post-reproductive material and rely on staggered succession sowings for fresh shoots.[^johnny_kgi]

## 3. Mineral, oxalate, and toxicological cautions

<a id="lss-salt-and-oxalate-exposure-control"></a>
Culinarists prize raw tender shoot tips in salads and sushi or quickly steamed longer stems, while keeping compositional tradeoffs clear:[^johnny_2677]
- **Sodium spike under saline feeding:** Unsalted plants stay mildly herbaceous (`7.35 mg/g DW` sodium), whereas `100 mM` NaCl irrigation elevates shoot sodium to **`108.20 mg/g DW`** (`~15×` higher) alongside rich potassium (`62.80 mg/g DW`).[^pmc10427017] Keep raw portions modest for salt-restricted eaters or grow unamended beds.
- **Soluble oxalate & vitamin gap:** Deep-water culture shoots measure **`14.7–19.4 mg/g DW` soluble oxalic acid** (peaking at `100 mM` NaCl)—high enough that kidney-stone-prone individuals should moderate raw portions—and **ascorbic acid (vitamin C) was not detected**, though lutein (`443.2–468.4 ug/g DW`), beta-carotene (`530.8–786.2 ug/g DW` at `150–200 mM`), and total protein (`78.4–84.5 mg/g DW`) are strong.[^pmc12654821]
- **Genus caution:** While *Salsola komarovii* is eaten widely as *okahijiki* in Japan, broader phytochemistry across *Salsola* documents saponins, nitrogenous compounds, and endocrine-active metabolites in non-culinary congeners with sparse formal toxicology on *S. komarovii* itself; eat verified culinary material in normal food amounts rather than concentrated herbal extracts.[^pmc8953912]

## 4. Cold storage and kitchen handling

<a id="lss-postharvest-cold-storage"></a>
Chill dry harvested shoots immediately without crushing succulent leaves. In general cut-microgreen evaluations, holding fresh-cut trays in clean modified-atmosphere packs near **`5 °C` provides roughly `10 days` of shelf life**, though exact respiratory and wilt curves specifically calibrated for *Salsola komarovii* microgreens and field shoots remain an evidence gap.[^pmc12662059] Blanching or light steaming softens slightly longer intermediate shoots before dressing while preserving crisp bite.[^johnny_2677]

[^johnny_2677]: [Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds](https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html).
[^johnny_kgi]: [How to Grow Saltwort From Seed — Johnny's Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html).
[^pmc10427017]: [Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc12654821]: [Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/).
[^pmc12662059]: [Microgreens: nutritional properties, health benefits, production techniques, and food safety risks](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/).
[^pmc8953912]: [Genus Salsola: Chemistry, Biological Activities and Future Prospective—A Review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8953912/).
