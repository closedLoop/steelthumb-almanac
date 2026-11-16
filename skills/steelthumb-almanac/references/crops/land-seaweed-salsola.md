---
type: Crop
title: Land seaweed Salsola
description: Source-linked knowledge hub for East Asian coastal halophyte cultivation of Salsola komarovii (okahijiki), separated from Mediterranean agretti and split by microgreen versus pre-lignification mature shoot harvest.
status: draft
sources:
- id: ipni_komarovii
  title: Salsola komarovii Iljin — International Plant Names Index
  resource: https://www.ipni.org/n/166885-1
- id: rhs_komarovii
  title: Salsola komarovii — Royal Horticultural Society Plant Details
  resource: https://www.rhs.org.uk/plants/236207/salsola-komarovii/details
- id: pfaf_komarovii
  title: Salsola komarovii — Plants For A Future
  resource: https://pfaf.org/user/Plant.aspx?LatinName=Salsola+komarovii
- id: johnny_2677
  title: Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html
- id: johnny_kgi
  title: How to Grow Saltwort From Seed — Johnny's Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html
- id: pmc8953912
  title: 'Genus Salsola: Chemistry, Biological Activities and Future Prospective—A Review'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8953912/
- id: pmc6199896
  title: 'Seed Heteromorphism: An Important Adaptation of Halophytes for Habitat Heterogeneity'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6199896/
- id: pmc10427017
  title: Salinity and nitrogen source affect productivity and nutritional value of edible halophytes
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc12654821
  title: Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/
- id: pmc9818600
  title: Supplemental C Addressed the pH Conundrum in Sustainable Marine Aquaponic Food Production Systems
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9818600/
- id: fmars_2021
  title: 'Sustainable Marine Aquaponics: Effects of Shrimp to Plant Ratios and C/N Ratios'
  resource: https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2021.771630/pdf
- id: pmc7914791
  title: Physiological Adaptation to Water Salinity in Six Wild Halophytes Suitable for Mediterranean Agriculture
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7914791/
- id: pmc12662059
  title: 'Microgreens: nutritional properties, health benefits, production techniques, and food safety risks'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Salsola komarovii Iljin
  family: Amaranthaceae
  crop_group: aquatic-and-specialty
  life_cycle: annual
  claims:
  - id: lss-taxonomy-distinct-from-agretti
    kind: descriptive
    statement: Land seaweed (okahijiki) is the East Asian coastal annual Salsola komarovii Iljin (syn. Kali komarovii) and must not be conflated with Mediterranean agretti (Soda inermis Fourr., syn. Salsola soda L.), even though trade listings and some salinity trials confuse the two common names.
    evidence:
    - source_id: ipni_komarovii
      relation: supports
    - source_id: rhs_komarovii
      relation: supports
    - source_id: pmc8953912
      relation: supports
    - source_id: pmc7914791
      relation: qualifies
  - id: lss-microgreen-vs-mature-stage
    kind: recommendation
    statement: Separate 10 to 15 day light-grown microgreen trays—which depend on clean seed and water hygiene because pathogens can internalize beyond wash reach—from 40 to 55 day mature beds pinched for tender green shoots.
    quantity:
      property: days_to_maturity_field
      unit: days
      min: 40
      max: 55
    evidence:
    - source_id: johnny_2677
      relation: supports
    - source_id: pmc12662059
      relation: supports
  - id: lss-freshwater-vs-saline-window
    kind: recommendation
    statement: Cultivate Salsola komarovii successfully without added salt in drained neutral-to-alkaline beds, or boost succulence and crispness with 50 to 150 mM NaCl in aerated hydroponics or well-drained pots while avoiding stagnant substrates at 200 to 600 mM NaCl.
    quantity:
      property: hydroponic_salinity_range
      unit: mM
      min: 50
      max: 150
    evidence:
    - source_id: johnny_kgi
      relation: supports
    - source_id: pfaf_komarovii
      relation: supports
    - source_id: pmc10427017
      relation: supports
    - source_id: pmc12654821
      relation: supports
    - source_id: pmc7914791
      relation: qualifies
  - id: lss-prickly-stem-lignification-cutoff
    kind: recommendation
    statement: Pinch or snip tender young shoots promptly once plants establish in the 20 to 46 cm growth range, before central stems lignify and maturing leaf or bract tips develop sharp prickly mucros.
    quantity:
      property: mature_plant_height
      unit: cm
      min: 20
      max: 46
    evidence:
    - source_id: johnny_kgi
      relation: supports
    - source_id: pmc7914791
      relation: supports
  - id: lss-oxalate-sodium-moderation
    kind: recommendation
    statement: Moderate raw intake and advise vulnerable consumers because Salsola komarovii shoots accumulate 14.7 to 19.4 mg/g DW soluble oxalic acid in hydroponics and spike from 7.35 to 108.20 mg/g DW sodium under 100 mM NaCl irrigation.
    evidence:
    - source_id: pmc12654821
      relation: supports
    - source_id: pmc10427017
      relation: supports
    - source_id: pmc8953912
      relation: supports
---

# Land seaweed Salsola

**Land seaweed** (*Salsola komarovii* Iljin, Amaranthaceae; Japanese *okahijiki*, trade name *saltwort*) is an annual East Asian coastal halophyte prized for crisp, slender, succulent bright-green shoots that hold a buoyant snap raw or lightly blanched.[^johnny_2677][^pmc8953912]

> [!IMPORTANT]
> <a id="lss-taxonomy-distinct-from-agretti"></a>
> **Botanical identity and separation from agretti:** *Salsola komarovii* Iljin (sometimes placed in *Kali* as *Kali komarovii* (Iljin) Akhani & Roalson) is an East Asian annual species accepted by IPNI and RHS.[^ipni_komarovii][^rhs_komarovii][^pmc8953912] It is **botanically distinct** from Mediterranean **[agretti](../crops/agretti.md)** (*Soda inermis* Fourr., syn. *Salsola soda* L.). Even peer-reviewed European halophyte literature occasionally misapplies the Italian common name *"agretti"* to *Salsola komarovii* trials.[^pmc7914791] Unlike truly spineless *Soda inermis*, aging *Salsola komarovii* stems harden and mature leaf and floral tips become **prickly**, making tight pre-lignification harvest timing essential.[^johnny_kgi]

## Overview and stage separation

<a id="lss-microgreen-vs-mature-stage"></a>
Home and specialty growers cultivate *Salsola komarovii* through two fundamentally different culinary production modes that carry distinct hygiene, density, and quality rules:
- **Microgreen tray crop (`10–15 days`):** Dense light-grown cotyledon-to-first-true-leaf shoots clipped for raw garnish; governed by microgreen seed, water, and substrate sanitation because internalized bacterial or viral contaminants resist postharvest washing.[^johnny_2677][^pmc12662059]
- **Established bed, pot, or saline aquaculture crop (`40–55 days` field maturity, up to `~72 days` pre-flowering greenhouse harvest):** Spaced plants grown in warm full sun to part shade, aerated hydroponics, or acclimated marine aquaponics, pinched repeatedly for crunchy upper stems and needle-like succulent leaves before stem woodiness sets in.[^johnny_2677][^johnny_kgi][^pmc10427017][^pmc9818600]

## Salinity tolerance versus grower boundaries

<a id="lss-freshwater-vs-saline-window"></a>
*Salsola komarovii* behaves as a **facultative halophyte**: it does not strictly require added table or sea salt in garden soil, yet moderate salinity shifts texture and secondary metabolites when drainage and root-zone oxygenation are intact:
- **Freshwater garden beds:** Grows reliably in ordinary unamended, well-drained, slightly alkaline or neutral soils once sown warm, with low background shoot sodium (`7.35 mg/g DW` in unsalted potting mix).[^johnny_kgi][^pfaf_komarovii][^pmc10427017]
- **Controlled saline irrigation & hydroponics (`50–150 mM` NaCl):** Potted `1:1:1` peat-perlite-vermiculite trials stimulated biomass and boosted potassium (`62.80 mg/g DW`), phosphorus (`17.82 mg/g DW`), and sodium (`108.20 mg/g DW`) at `100 mM` NaCl (`72`-day harvest), while deep-water culture at `50–150 mM` maintained `25–27 g FW` per shoot and raised beta-carotene at `150–200 mM`.[^pmc10427017][^pmc12654821]
- **Failure boundaries (`>= 200–600 mM` and alkaline stagnation):** High salt (`300–600 mM` NaCl) depresses germination; prolonged `161`-day flooded peat-pot irrigation across `100–600 mM` killed `1/3` of `200 mM` plants and cut fresh weight by `75%`, and `15 ppt` NFT aquaponics collapsed to `1.9 g` shoot weight when system pH stayed at `7.5` without organic carbon.[^pmc7914791][^pmc9818600]

## Shoot harvest, texture, and dietary cautions

<a id="lss-prickly-stem-lignification-cutoff"></a>
Plants typically reach `20–46 cm` (`8–18 in`) tall with needle-like *Salsoloid* succulent foliage.[^johnny_kgi][^pmc8953912][^pmc7914791] Prompt clipping of young shoots is mandatory because delay creates woody central stems and prickly tips.[^johnny_kgi]

<a id="lss-oxalate-sodium-moderation"></a>
Hydroponic trials document substantial shoot protein (`78.4–84.5 mg/g DW`), lutein (`443.2–468.4 ug/g DW`), and beta-carotene (`530.8–786.2 ug/g DW` at `150–200 mM`), alongside **absence of detectable ascorbic acid** and notable anti-nutrients: **soluble oxalic acid reaches `14.7–19.4 mg/g DW`** (peaking at `100 mM` NaCl), and **sodium climbs to `108.20 mg/g DW`** under moderate salt irrigation.[^pmc12654821][^pmc10427017] In addition, *Salsola* species synthesize diverse nitrogenous and saponin metabolites whose long-term human toxicology remains incompletely characterized despite traditional East Asian herbal use.[^pmc8953912]

## Quick reference

| Dimension | Practical summary | Link |
| --- | --- | --- |
| Material | Open-pollinated *Salsola komarovii* Iljin seed (`~7,700 seeds/oz`); cool-stored fresh seed advised; dimorphic long/short-winged achenes (`PMC6199896`) | [Establish](../procedures/establish-land-seaweed-salsola.md) |
| Site / Soil / Substrate | Full sun to part shade; light/medium well-drained neutral-to-alkaline soil, `1:1:1` peat-perlite-vermiculite, aerated DWC (`50–150 mM`), or `15 ppt` aquaponics (`pH 6.5` or `7.5 + C`) | [Establish](../procedures/establish-land-seaweed-salsola.md) |
| Planting / Spacing / Propagules | Sow shallow (`3–6 mm`, `7–14 d` germ with freshwater); direct seed `1–2/in` (`30–46 cm` rows) without thinning, or transplant `7.5–10 cm` seedlings `10–15 cm` apart in `46 cm` rows | [Establish](../procedures/establish-land-seaweed-salsola.md) |
| Care / Pruning / Training | Steady drainage without waterlogging; gradual `2–3 ppt/48 h` salt acclimation for marine culture (`fmars_2021`); succession sowings maintain continuous tender tips | [Establish](../procedures/establish-land-seaweed-salsola.md) |
| Diagnostics / Investigate | Hard stems & sharp tips -> harvested past pre-lignification cutoff; stunted pale aquaponic shoots -> `pH 7.5` unamended iron/P lockout vs `pH 6.5`; blank seed flat -> aged seed or `>= 300 mM` salt inhibition | [Establish](../procedures/establish-land-seaweed-salsola.md) |
| Harvest & Postharvest | Separate `10–15 d` microgreens (pre-sowing pathogen control, `5 °C` storage up to `~10 d`) from `40–55 d` tender shoot pinching before woodiness; steam longer older stems | [Harvest](../procedures/harvest-land-seaweed-salsola.md) |
| Safety / Toxins / Lookalikes | High soluble oxalate (`14.7–19.4 mg/g DW`), elevated shoot Na under saline feed, raw microgreen bacterial/viral internalization hazard, genus toxicology gaps; distinguish from spineless [agretti](../crops/agretti.md) and wild spiny Russian thistle | [Harvest](../procedures/harvest-land-seaweed-salsola.md) |
| Sources / Gaps | Field yield (`kg/m2`), winter-to-spring viable seed longevity curves, and ammonium-vs-nitrate oxalate mitigation unquantified specifically for *S. komarovii* | [Sources](../sources/land-seaweed-salsola-research.md) |

## Procedures and references

- [Establish land seaweed Salsola](../procedures/establish-land-seaweed-salsola.md)
- [Harvest and postharvest handling for land seaweed Salsola](../procedures/harvest-land-seaweed-salsola.md)
- [Land seaweed Salsola research sources](../sources/land-seaweed-salsola-research.md)
- Compare sister Amaranthaceae coastal vegetable: [agretti](../crops/agretti.md)

[^ipni_komarovii]: [Salsola komarovii Iljin — International Plant Names Index](https://www.ipni.org/n/166885-1).
[^rhs_komarovii]: [Salsola komarovii — Royal Horticultural Society Plant Details](https://www.rhs.org.uk/plants/236207/salsola-komarovii/details).
[^pfaf_komarovii]: [Salsola komarovii — Plants For A Future](https://pfaf.org/user/Plant.aspx?LatinName=Salsola+komarovii).
[^johnny_2677]: [Saltwort Seeds (Okahijiki) — Johnny's Selected Seeds](https://www.johnnyseeds.com/herbs/saltwort/saltwort-herb-seed-2677.html).
[^johnny_kgi]: [How to Grow Saltwort From Seed — Johnny's Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/saltwort/saltwort-key-growing-information.html).
[^pmc8953912]: [Genus Salsola: Chemistry, Biological Activities and Future Prospective—A Review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8953912/).
[^pmc6199896]: [Seed Heteromorphism: An Important Adaptation of Halophytes for Habitat Heterogeneity](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199896/).[^pmc6199896]
[^pmc10427017]: [Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc12654821]: [Shift in Metabolite Profiling and Mineral Composition of Edible Halophytes Cultivated Hydroponically Under Increasing Salinity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12654821/).
[^pmc9818600]: [Supplemental C Addressed the pH Conundrum in Sustainable Marine Aquaponic Food Production Systems](https://pmc.ncbi.nlm.nih.gov/articles/PMC9818600/).
[^fmars_2021]: [Sustainable Marine Aquaponics: Effects of Shrimp to Plant Ratios and C/N Ratios](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2021.771630/pdf).[^fmars_2021]
[^pmc7914791]: [Physiological Adaptation to Water Salinity in Six Wild Halophytes Suitable for Mediterranean Agriculture](https://pmc.ncbi.nlm.nih.gov/articles/PMC7914791/).
[^pmc12662059]: [Microgreens: nutritional properties, health benefits, production techniques, and food safety risks](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662059/).
