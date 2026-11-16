---
title: 'Kola Nut: Cola nitida and Cola acuminata'
type: Crop
status: draft
categories:
- herb-spice-flower
- crop
summary: Shade-adapted West African tropical Malvaceae forest trees grown from pre-cured fresh recalcitrant seeds or brittle-rooted stem cuttings for fresh-cured, caffeine-rich cotyledons.
updated: '2026-11-14'
sources:
- id: npgs-grin-cola-nitida
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Cola nitida (Vent.) Schott & Endl.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101986
  license: Public Domain
- id: npgs-grin-cola-acuminata
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Cola acuminata (P. Beauv.) Schott & Endl.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101905
  license: Public Domain
- id: icraf-cola-nitida
  title: 'Agroforestree Database: Cola nitida Species Profile (Orwa et al. 2009)'
  resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Cola_nitida.PDF
  license: Institutional publication
- id: crin-kola-programme
  title: 'Cocoa Research Institute of Nigeria (CRIN): Kola Research Programme'
  resource: https://crin.gov.ng/programmes/kola/
  license: Institutional publication
- id: asogwa-2012-crin
  title: 'A Review of Kola Production, Processing and Utilization in Nigeria (Asogwa et al. 2012)'
  resource: http://idosi.org/aejaes/jaes12(1)12/6.pdf
  license: Open Access Journal
- id: nyadanu-2023-si
  title: 'Self and cross-incompatibility in Cola nitida and prospects for breeding (Nyadanu et al. 2023)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10192454/
  license: CC-BY
- id: areola-2026-kola
  title: 'Ecological factors and agronomic management of Cola species in Nigeria (Areola et al. 2026)'
  resource: https://africanscholarpub.com/ajbar/article/download/1269/1256
  license: Open Access Journal
- id: tokannou-2024-benin
  title: 'Production, constraints and endogenous conservation practices of Cola nitida in Benin (Tokannou et al. 2024)'
  resource: https://reference-global.com/download/article/10.2478/fsmu-2024-0004.pdf
  license: CC-BY
- id: ajps-2015-weevil
  title: 'Incidence and management of kola weevil Balanogastris kolae in stored kola nuts (AJPS 2015)'
  resource: https://academicjournals.org/journal/AJPS/article-full-text/0E27F9849991
  license: CC-BY
- id: azeez-2022-pests
  title: 'Insect pests and diseases of kola tree and stored nuts: management review (Azeez 2022)'
  resource: https://juniperpublishers.com/arr/ARR.MS.ID.555706.php
  license: CC-BY
- id: adesida-2025-curing
  title: 'Physiological and weevil-spatial dynamics during kola nut curing and storage (Adesida et al. 2025)'
  resource: https://crin.gov.ng/wp-content/uploads/2026/08/JTCR_105.2025_Adesida-et-al.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop:
    scientific_name: Cola nitida
    common_names:
    - Kola nut
    - Gbanja kola
    - Goro kola
    - Abata kola
    family: Malvaceae
    lifecycle: perennial
    growth_habit: evergreen-canopy-tree
  claims:
  - id: kola-species-and-cross-sterility
    kind: descriptive
    statement: Cultivated kola rests primarily on two West and Central African Malvaceae trees—Cola nitida (two-cotyledon gbanja/goro kola, main crop October–December) and C. acuminata (three-to-six-cotyledon abata kola, longer juvenility, main crop peaking April–June or April–July by region)—and they must not be interplanted because hybrid C. nitida × C. acuminata seeds yield sterile progeny.
    applies_when: Selecting germplasm and laying out orchards in West African forest and forest-savannah transition zones.
    evidence:
    - source_id: npgs-grin-cola-nitida
      relation: supports
    - source_id: npgs-grin-cola-acuminata
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: crin-kola-programme
      relation: qualifies
  - id: kola-climate-and-soil
    kind: descriptive
    statement: Kola performs best in lowland humid tropics (0–300 m) with 23–28 °C air temperature (tolerating 26–35 °C in warmer baselines) and ~1,700 mm annual rainfall (1,200–1,800 mm), planted in deep, fertile, humus-rich, well-drained loam or clay-loam where dry spells remain under two months or light dry-season shade buffers moisture stress.
    applies_when: Site selection across evergreen forest and derived savannah transition zones.
    quantity:
      property: annual_rainfall
      unit: mm/yr
      min: 1200
      max: 1800
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: areola-2026-kola
      relation: qualifies
  - id: kola-self-incompatibility-and-yield
    kind: recommendation
    statement: Overcome sporophytic self- and cross-incompatibility—which affects 70–90% of seedling trees in Nigeria and depresses productivity so that 25% of trees yield ~75% of national output—by establishing mixed stands of verified cross-compatible clonal selections (such as CRIN wide-compatible pollinizer AA231 or self-compatible lines AA31, AA42, AB6, and AD44) rather than planting unselected open-pollinated single-origin blocks.
    applies_when: Planning orchard pollination geometry and propagation stock.
    evidence:
    - source_id: nyadanu-2023-si
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: areola-2026-kola
      relation: supports
  - id: kola-recalcitrant-seed-and-juvenility
    kind: descriptive
    statement: Fresh kola seeds are recalcitrant—losing viability rapidly if desiccated or chilled—and exhibit physiological dormancy lasting ~60 days (C. acuminata) to ~80 days (C. nitida) even when kept moist, while unselected seedling orchards take 6–7+ years to bear and ~15–20 years to reach peak yield compared with 3–4 years to initial fruiting in rooted cuttings and budded trees.
    applies_when: Choosing between fresh-cured seed germination and vegetative cutting/budding systems.
    quantity:
      property: nursery_germination_duration
      unit: d
      min: 60
      max: 80
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: crin-kola-programme
      relation: supports
  - id: kola-spacing-shade-and-coppicing
    kind: recommendation
    statement: Plant field trees at 10 × 10 m (~100 trees/ha) with temporary nurse shade and regular weeding for the first 3–4 years, remove Loranthaceae parasitic mistletoes and dead branches mechanically, and rejuvenate old unproductive trees by coppicing trunks cleanly at 30–60 cm height in July or December (sealing cuts with red paint) and thinning regrowth to 1–2 strong shoots.
    applies_when: Orchard layout and mature canopy renovation.
    quantity:
      property: tree_spacing
      unit: m
      value: 10
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: areola-2026-kola
      relation: qualifies
  - id: kola-diagnostic-differentiation
    kind: descriptive
    statement: Separate kola weevil infestation (Balanogastris kolae / Sophrorhinus spp.—3–4 mm beetles entering cracked or fallen follicles to turn cotyledons into rusty frass with circular exit holes, rising from 35.4% in timely-picked pods to 58.3–83.3% under delayed harvest) from stem borer Phosphorus virescens (2–3.5 cm yellow-black beetles ring-barking succulent tips August–November with gummy mucilage weeping from trunk bore holes and secondary Calonectria shoot dieback), Armillaria/Fomes root rot, and storage rots (Fusarium solani gray-black rot, Botrytis gray mold, Botryodiplodia charcoal rot).
    applies_when: Pre-harvest pod scouting, orchard canopy walks, and fresh-basket curing inspections.
    evidence:
    - source_id: ajps-2015-weevil
      relation: supports
    - source_id: azeez-2022-pests
      relation: supports
    - source_id: adesida-2025-curing
      relation: supports
  - id: kola-curing-caffeine-and-food-safety
    kind: recommendation
    statement: Harvest green follicles every 2–4 weeks before natural dehiscence onto weevil-infested ground, soak seeds 10–24 h to peel off the bitter mucilaginous testa, sweat and cure skinned cotyledons in clean banana/plantain or Thaumatococcus daniellii leaf-lined baskets over ~3 weeks to ~46% moisture, and never apply synthetic residual insecticides to fresh nuts chewed raw; expect 1.84–2.8% caffeine concentration with dark red nuts exceeding white/pink nuts in alkaloids and polyphenols.
    applies_when: Postharvest pod processing, curing, and fresh-market chew storage.
    quantity:
      property: cotyledon_caffeine_content
      unit: '% dry_weight'
      min: 1.84
      max: 2.8
    evidence:
    - source_id: icraf-cola-nitida
      relation: supports
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: nyadanu-2023-si
      relation: supports
    - source_id: tokannou-2024-benin
      relation: supports
    - source_id: adesida-2025-curing
      relation: supports
---

# Kola Nut (*Cola nitida* and *Cola acuminata*)

Kola nuts are the fresh-cured, caffeine-rich cotyledons of shade-tolerant West and Central African Malvaceae forest trees. Commercial growers face three tightly coupled biological constraints: **recalcitrant fresh seeds** that die upon drying or chilling, widespread **sporophytic self- and cross-incompatibility** across unimproved seedling groves, and intense field-to-basket pressure from **kola weevils** when follicles are allowed to split and fall before picking.

## Quick Reference

| Area | Baseline Guidance |
| :--- | :--- |
| **Material** | Keep ***C. nitida*** (2 cotyledons; main crop Oct–Dec) separate from ***C. acuminata*** (3–6 cotyledons; Apr–Jun/Jul peak)—never interplant both because hybrids are sterile. Prefer vegetatively rooted or budded CRIN clones (`AA231` wide pollinizer + `AA31`, `AA42`, `AB6`, `AD44`) fruiting in 3–4 yr vs. 6–7+ yr for seedlings. |
| **Site / Soil / pH** | 0–300 m lowland humid tropics, 23–28 °C (up to 35 °C tolerated), 1,200–1,800 mm rainfall (~1,700 mm optimum); deep, well-drained humus-rich loam or clay-loam without prolonged waterlogging or >2-month drought without shade. Exact numeric soil pH bands remain an evidence gap. |
| **Planting / Spacing** | Establish pre-germinated potted seedlings (6–8 mo nursery) or rigid-basket cuttings (`≥40 × 25 cm`—avoid flexible bags that snap brittle roots) at **10 × 10 m** (~100 trees/ha) with nurse shade and regular ring-weeding for Years 1–4. |
| **Fertility & Pruning** | Compost discarded kola pod husks to return K, N, P, B, and Cu; maintain shade canopy early, excise *Loranthaceae* (*Tapinanthus*/*Phragmanthera*) mistletoe suckers cleanly, and rejuvenate old unproductive trees by **30–60 cm trunk coppicing** (Jul or Dec, red-paint cut, thin to 1–2 shoots). |
| **Diagnostics / Investigate** | **3–4 mm beetles + brown frass + round holes inside pods/baskets:** *Balanogastris kolae* / *Sophrorhinus* weevils (especially at basket bottoms/walls; cut via timely picking before dehiscence). **2–3.5 cm yellow-black beetle + ring-barked shoot tips + gummy bark weep holes (Aug–Nov):** *Phosphorus virescens* stem borer + secondary *Calonectria* dieback (dawn tree shaking + mechanical pruning). **Cotyledon rot in baskets:** separate chalky/dark *Fusarium solani* crust, powdery grey *Botrytis*, and charcoal *Botryodiplodia* during stirring. |
| **Harvest & Storage** | Pick pods every 2–4 weeks once turning paler brownish-green *before* split and drop; depulp cleanly outside the grove, soak 10–24 h to slip testa, sweat 3–5 days in unlined covered baskets, then cure ~3 weeks in cool shaded baskets lined with banana/plantain or *Thaumatococcus daniellii* leaves with regular inspection and leaf renewal. Sun-dry only for export powder/extract. |
| **Safety / Caution** | Cotyledons contain **1.84%–2.8% caffeine** plus theobromine (~0.05%) and polyphenols (dark red > white/pink types); label stimulant intake clearly. **Prohibit synthetic residual insecticides** on stored fresh nuts chewed raw without heat processing—rely on sanitation, culling, clean soaking, leaf/ash/botanical hygiene, or food-safe 1% NaOCl wash. |
| **Sources & Gaps** | Anchored on USDA-ARS NPGS GRIN, ICRAF Agroforestree, CRIN (Asogwa et al. 2012; Adesida et al. 2025), Nyadanu et al. (2023), Areola et al. (2026), Tokannou et al. (2024), AJPS (2015), and Azeez (2022). Verified numeric soil pH thresholds and quantitative orchard N-P-K dose tables remain primary gaps. See [Kola Nut Research Sources](../sources/kola-nut-research.md). |

## Identity, Species Split & Sterility Hazard

<a id="kola-species-and-cross-sterility"></a>
Commercial kola nuts come primarily from two closely related evergreen forest trees in family Malvaceae (formerly Sterculiaceae):
- ***Cola nitida* (Vent.) Schott & Endl. (`gbanja` / `goro` kola):** Native from Côte d'Ivoire through Ghana and Togo; bears **two large cotyledons**, dominates long-distance West African savannah trade, and harvests mainly from **October to December** (late rains into early dry season) [^npgs-grin-cola-nitida] [^asogwa-2012-crin].
- ***Cola acuminata* (P. Beauv.) Schott & Endl. (`abata` kola):** Native from Benin, Nigeria, and Cameroon east into the Congo basin and Angola; bears **three to six smaller cotyledons** prized in ceremonial use, stays juvenile longer, and fruits mainly from **April to June** per Asogwa et al. (or **April–July** in CRIN Nigerian programme summaries) [^npgs-grin-cola-acuminata] [^asogwa-2012-crin] [^crin-kola-programme].

**Do not interplant both species in the same block:** Cross-pollination between *C. nitida* and *C. acuminata* produces hybrid nuts whose resulting trees are **sterile** and fail to set economic yields [^asogwa-2012-crin].

## Climate, Soil & Compatibility Constraints

<a id="kola-climate-and-soil"></a>
Kola is an understory tropical rainforest tree growing 9–12 m in managed groves (up to 27 m in closed forest) at **0–300 m** elevation [^icraf-cola-nitida]. Nigerian and regional syntheses report optimal mean air temperature around **23–28 °C** (while ICRAF lowland records span **26–35 °C**) alongside **1,200–1,800 mm** annual rainfall (~1,700 mm ideal), though deep moisture-retentive forest–savannah transition soils can compensate slightly when young trees receive shade during dry months exceeding two months [^icraf-cola-nitida] [^areola-2026-kola]. Trees require **deep, well-drained, fertile humus-rich soils** (sandy clay loam to clay loam) and tolerate brief wet-season sogginess poorly if perched water tables persist [^icraf-cola-nitida] [^areola-2026-kola].

<a id="kola-self-incompatibility-and-yield"></a>
Pollination incompatibility is the primary hidden driver of barren trees in smallholder groves. Both species produce functional male flowers and morphologically hermaphroditic flowers, yet **sporophytic self- and cross-incompatibility affects 70–90% of surveyed Nigerian trees**, leaving roughly 25% of trees responsible for 75% of national output (`~500 kg/ha` or `~250 nuts/tree/yr`) [^asogwa-2012-crin] [^nyadanu-2023-si]. To prevent barren stands, avoid planting open-pollinated nuts from a single mother tree: either interplant vegetatively propagated **cross-compatible clones** (such as CRIN wide-compatible pollinizer **`AA231`** paired with compatible cultivars or self-compatible selections **`AA31`, `AA42`, `AB6`, and `AD44`**) or plant mixtures of at least 5 diverse parent sources in seed gardens [^nyadanu-2023-si] [^areola-2026-kola]. Proven cross-compatible CRIN hybrid populations reach **~2,000 marketable nuts (12–15 g)/tree/year** [^crin-kola-programme] [^nyadanu-2023-si].

<a id="kola-recalcitrant-seed-and-juvenility"></a>
Seeds are strictly **recalcitrant**—desiccation or chilling kills the embryo—and even fresh seeds harvested from mature pods exhibit sluggish physiological dormancy (~**60 days** to complete germination in *C. acuminata* and **~80 days** in *C. nitida* unless pre-cured moist for ~45 days or partially cotyledon-excised) [^icraf-cola-nitida] [^asogwa-2012-crin]. Seedlings grow slowly (`~3 m` in 4 years), wait **6–7+ years** for meaningful flowering, and reach peak production at **15–20 years**, whereas **rooted semi-lignified cuttings flower in ~3 years** and **budded plants fruit in ~4 years** [^icraf-cola-nitida] [^crin-kola-programme]. See [Establish Kola Nut](../procedures/establish-kola-nut.md).

## Spacing, Canopy Care & Diagnostics

<a id="kola-spacing-shade-and-coppicing"></a>
Standard orchard spacing is **10 × 10 m** (~100 trees/ha) with nurse trees or plantain/food intercrops providing dappled shade and ground cover while cleaning rings around young trunks through Years 1–4 [^icraf-cola-nitida] [^asogwa-2012-crin]. Mature trees benefit from:
- Removing dead wood and mechanically excising hemiparasitic *Loranthaceae* mistletoes (*Tapinanthus* and *Phragmanthera* spp.) that choke outer branches [^asogwa-2012-crin] [^areola-2026-kola].
- Composting discarded pod husks back into tree basins to replenish low orchard boron, copper, N, P, and K [^asogwa-2012-crin].
- **Rejuvenation coppicing:** Severing aged, low-bearing trunks cleanly at **30–60 cm above ground** in July or December, sealing wounds with red paint, and selecting **1–2 vigorous new chupons** to rebuild a compact high-bearing crown [^asogwa-2012-crin] [^areola-2026-kola].

<a id="kola-diagnostic-differentiation"></a>
Accurate field and basket troubleshooting requires separating four distinct pest and disease syndromes:
1. **Kola weevils (*Balanogastris kolae*, *Sophrorhinus* spp.):** Tiny **3–4 mm dark beetles** deposit eggs ~1 cm deep through pod cracks, stem borer holes, or wounds (`29–31 day` lifecycle); larvae tunnel cotyledons into rusty-brown frass and cut round exit holes [^ajps-2015-weevil] [^azeez-2022-pests]. Timely harvest before natural pod dehiscence cuts field-to-store infestation sharply (**35.4%** vs. **58.3–83.3%** in delayed/fallen pods), and stored populations concentrate strongly at **basket bottoms (74.0%)** and **perimeters (70.1%)** [^ajps-2015-weevil] [^adesida-2025-curing].
2. **Kola stem borer (*Phosphorus virescens*):** **2–3.5 cm yellow-spotted black beetles** (peaking August–November) ring-bark young green twigs to oviposit; feeding larvae push gummy sap/mucilage from trunk bore holes, allowing *Calonectria* fungi to trigger wilting and shoot dieback [^azeez-2022-pests]. Manage by shaking low canopies onto sheets at dawn to crush adults, probing tunnels with wire, and pruning affected shoots [^azeez-2022-pests].
3. **Storage molds and black rot:** Wet curing invites *Fusarium solani* (gray internal speckling turning to hard black dry crust), *F. moniliforme*, powdery gray *Botrytis* under trapped condensation, and charcoal-black *Botryodiplodia theobromae* inside bruised nuts [^asogwa-2012-crin] [^azeez-2022-pests].
4. **Root rots (*Armillaria mellea*, *Fomes noxius*):** Progressive canopy decline tracing to damp decaying forest stumps and white mycelial fans under basal bark [^azeez-2022-pests].

## Harvest, Curing & Stimulant Safety

<a id="kola-curing-caffeine-and-food-safety"></a>
Mature pods turn from deep glossy green to paler brownish-green **4–5 months after pollination** and must be picked every 2–4 weeks **before natural dehiscence**, opened away from orchard trees to prevent weevil re-infestation, soaked **10–24 hours** to slip the mucilaginous white *testa*, sweated 3–5 days in unlined baskets, and cured ~3 weeks in leaf-lined baskets down toward **~46% moisture** for crisp chewable longevity [^asogwa-2012-crin] [^adesida-2025-curing] — detailed in [Harvest and Cure Kola Nut](../procedures/harvest-kola-nut.md).

**Stimulant and food-safety precautions:**
- Dry cotyledons contain **1.84%–2.8% caffeine** alongside trace theobromine (~0.05%), kolatine, and catechins/polyphenols; dark red large nuts (`>21 g`) carry noticeably higher caffeine, polyphenol, and vitamin C concentrations than higher-priced white or pale-pink fresh chew nuts [^icraf-cola-nitida] [^nyadanu-2023-si] [^tokannou-2024-benin]. Label stimulant content clearly for caffeine-sensitive users.
- Because fresh cured kola is **chewed raw without washing or cooking**, **never dust stored nuts with synthetic persistent organophosphate or pyrethroid insecticides** [^asogwa-2012-crin] [^tokannou-2024-benin]. Rely strictly on early picking, bruised-nut culling, clean soaking/sweating hygiene, optional food-safe 1% NaOCl or leaf extracts (*Ocimum gratissimum* / neem), or clean wood-ash + salt barrier sanitation [^asogwa-2012-crin] [^tokannou-2024-benin].

[^npgs-grin-cola-nitida]: USDA-ARS NPGS GRIN-Global — *Cola nitida* (Vent.) Schott & Endl. ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101986))
[^npgs-grin-cola-acuminata]: USDA-ARS NPGS GRIN-Global — *Cola acuminata* (P. Beauv.) Schott & Endl. ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=101905))
[^icraf-cola-nitida]: Orwa et al. 2009 — *Agroforestree Database: Cola nitida* ([apps.worldagroforestry.org](https://apps.worldagroforestry.org/treedb2/AFTPDFS/Cola_nitida.PDF))
[^crin-kola-programme]: CRIN — *Kola Research Programme Overview* ([crin.gov.ng](https://crin.gov.ng/programmes/kola/))
[^asogwa-2012-crin]: Asogwa et al. 2012 — *A Review of Kola Production, Processing and Utilization in Nigeria* ([idosi.org](http://idosi.org/aejaes/jaes12(1)12/6.pdf))
[^nyadanu-2023-si]: Nyadanu et al. 2023 — *Self and cross-incompatibility in Cola nitida* ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10192454/))
[^areola-2026-kola]: Areola et al. 2026 — *Ecological factors and agronomic management of Cola species in Nigeria* ([africanscholarpub.com](https://africanscholarpub.com/ajbar/article/download/1269/1256))
[^tokannou-2024-benin]: Tokannou et al. 2024 — *Production, constraints and endogenous conservation practices of Cola nitida in Benin* ([reference-global.com](https://reference-global.com/download/article/10.2478/fsmu-2024-0004.pdf))
[^ajps-2015-weevil]: AJPS 2015 — *Incidence and management of kola weevil Balanogastris kolae* ([academicjournals.org](https://academicjournals.org/journal/AJPS/article-full-text/0E27F9849991))
[^azeez-2022-pests]: Azeez 2022 — *Insect pests and diseases of kola tree and stored nuts* ([juniperpublishers.com](https://juniperpublishers.com/arr/ARR.MS.ID.555706.php))
[^adesida-2025-curing]: Adesida et al. 2025 — *Physiological and weevil-spatial dynamics during kola nut curing and storage* ([crin.gov.ng](https://crin.gov.ng/wp-content/uploads/2026/08/JTCR_105.2025_Adesida-et-al.pdf))
