---
type: Crop
title: "Longan (Dimocarpus longan): Botanical Profile, Induction, Diagnostics, and Safety"
status: draft
license: MIT
aliases:
  - Dimocarpus longan
  - Euphoria longana
  - Dragon's Eye
sources:
  - id: nparks_longan
    kind: dataset
    title: "NParks Flora & Fauna Web: Dimocarpus longan Lour."
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2848
  - id: grin_longan
    kind: dataset
    title: "USDA ARS GRIN-Global: Dimocarpus longan Lour."
    resource: https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1207216
  - id: uf_fc49_longan
    kind: extension-guide
    title: "UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape (Crane, Balerdi, Sargent, and Maguire 2005)"
    resource: https://journals.flvc.org/edis/en/article/download/139385/144423
  - id: morton_longan
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Longan (Dimocarpus longan)"
    resource: https://www.hort.purdue.edu/newcrop/morton/longan.html
  - id: fao_longan_prop
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.6: Propagation"
    resource: https://www.fao.org/4/X6908E/x6908e0a.htm
  - id: fao_longan_mgmt
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.8: Field Management"
    resource: https://www.fao.org/4/X6908E/x6908e0c.htm
  - id: fao_longan_harvest
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.10: Harvesting and Post-harvest Handling"
    resource: https://www.fao.org/4/X6908E/x6908e0d.htm
  - id: ctahr_longan_fn35
    kind: extension-guide
    title: "UH-CTAHR F&N-35: Longan Postharvest Quality-Maintenance Guidelines (Paull, Chen, and Ketsa 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-35.pdf
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_huang_kclo3
    kind: study
    title: "Physiological and molecular basis of potassium chlorate-induced flowering in longan (Huang et al. 2021)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8215610/
  - id: pmc_isenberg_2016
    kind: study
    title: "Quantification of Toxins in Soapberry (Sapindaceae) Arils: Hypoglycin A and Methylenecyclopropylglycine (Isenberg et al. 2016)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
steelthumb:
  ontology_version: '0.2'
  claims:
    - id: longan-botanical-taxonomy
      kind: descriptive
      statement: "Longan (Dimocarpus longan Lour., Sapindaceae) is a tall evergreen subtropical-tropical tree native to southern China and mainland Southeast Asia bearing terminal panicles of smooth-to-scurfy tan drupes with a translucent aril around a glossy dark seed."
      evidence:
        - source_id: nparks_longan
          relation: supports
        - source_id: grin_longan
          relation: supports
        - source_id: uf_fc49_longan
          relation: supports
    - id: longan-clonal-propagation-rule
      kind: recommendation
      statement: "Propagate named longan cultivars clonally by air-layering (marcotting) or grafting rather than seed because seedlings are variable and delay bearing to 6 to 8 years compared with 2 to 3 years for air-layers."
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: morton_longan
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
    - id: longan-cold-hardiness-disagreement
      kind: descriptive
      statement: "Sources disagree on cold hardiness relative to lychee: Morton describes longan as able to withstand more cold and frost than lychee, whereas UF/IFAS FC49 classifies longan as slightly less cold-tolerant than lychee, with mature limbs killed below -4 C versus -3 to -4 C damage thresholds."
      evidence:
        - source_id: morton_longan
          relation: supports
        - source_id: uf_fc49_longan
          relation: contradicts
    - id: longan-floral-induction-cool-dry-vs-kclo3
      kind: recommendation
      statement: "Where subtropical winters do not reliably provide cool dry stress below 15 C, or for off-season bearing, growers induce longan flowering with potassium chlorate applied only after terminal flush leaves exceed 60 days old and mature dark green."
      quantity:
        property: winter_induction_max_temp
        unit: C
        value: 15
        basis: "UF/IFAS FC49 cool nonfreezing Oct-Feb induction ceiling; tropical commercial blocks substitute KClO3 on mature (>60 d) flushes"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_mgmt
          relation: supports
        - source_id: pmc_huang_kclo3
          relation: supports
    - id: longan-nonclimacteric-brittle-shell-harvest
      kind: recommendation
      statement: "Harvest longan only after panicles reach full eating sweetness and smooth tan shells on the tree because the fruit is non-climacteric and its thin brittle pericarp tears if pulled instead of clipped."
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_harvest
          relation: supports
        - source_id: ctahr_longan_fn35
          relation: supports
    - id: longan-cold-storage-disagreement
      kind: descriptive
      statement: "Recommended postharvest cold-storage temperatures vary by extension manual: UH-CTAHR F&N-35 warns that storage below 5 C causes off-flavor and 0 C causes chilling browning, recommending 4 to 7 C, whereas UH-CTAHR F&N-36 lists 2 C at 90 to 95 percent RH and FAO describes 3 to 4 C only alongside SO2 fumigation."
      quantity:
        property: recommended_storage_temp
        unit: C
        min: 4
        max: 7
        basis: "UH-CTAHR F&N-35 non-SO2 fresh storage window avoiding <5 C off-flavor and 0 C chilling injury"
      evidence:
        - source_id: ctahr_longan_fn35
          relation: supports
        - source_id: ctahr_fn36
          relation: contradicts
        - source_id: fao_longan_harvest
          relation: qualifies
    - id: longan-toxin-hga-mcpg-status
      kind: descriptive
      statement: "Chemical testing of commercial longan arils detected low hypoglycin A (1.08 to 2.45 ug/g dry weight in 3 of 5 dried samples) and no detectable methylenecyclopropylglycine or canned-fruit toxins, far below unripe outbreak litchi levels, while raw longan seeds remain inedible."
      evidence:
        - source_id: pmc_isenberg_2016
          relation: supports
    - id: longan-witches-broom-virus-sanitation
      kind: recommendation
      statement: "Exclude and rogue trees infected with longan witches' broom virus—which compacts deformed terminal shoots and aborts blossoms—by sourcing virus-free marcot/graft wood, controlling stink bug and psyllid vectors, and removing wild host reservoirs."
      evidence:
        - source_id: fao_longan_mgmt
          relation: supports
---

<a id="longan-botanical-taxonomy"></a>**Longan (*Dimocarpus longan* Lour., syn. *Euphoria longana*)** is a slow-growing, upright-to-spreading evergreen tree in the Sapindaceae native to southern China and mainland Southeast Asia (`10–20 m` tall in tropical uplands; `9–12 m × 14 m` in Morton's orchard notes).[^nparks_longan][^grin_longan][^uf_fc49_longan][^morton_longan] Terminal panicles produce wind- and insect-pollinated yellowish flowers (staminate, pistillate, and hermaphroditic phases) yielding clustered, brittle-shelled tan drupes `25–35 mm` wide enclosing a translucent, juicy, musky-sweet aril around a glossy mahogany-black seed ("dragon's eye").[^uf_fc49_longan][^morton_longan]

## Quick Reference

| Aspect | Baseline Guidance | Source / Scope |
| --- | --- | --- |
| **Material** | Clonal air-layers (marcots) or side-veneer/wedge/approach grafts of `'Kohala'`, `'Biew Kiew'`, `'Daw'`, `'Chompoo'`, `'Shixia'`, or `'Diamond River'` (`'Chuliang'` shows graft incompatibility on unrelated stocks); avoid variable `6–8 yr` seedlings. | [Propagation & Establishment](../procedures/establish-longan.md) |
| **Site / Soil / pH** | Full sun, frost-protected site tolerant of sand, acid clay, and calcareous Florida oolitic limestone (better limestone adaptation than lychee, though still vulnerable to high-pH Fe chlorosis); avoid poorly drained flood zones (`>5–10 d` inundation kills roots) and wind-exposed pockets. | UF/IFAS `FC49`, Morton |
| **Planting / Spacing** | Home landscape `6.7–7.6 m` (`22–25 ft`) from buildings/trees; classic orchards `6×6 m` to `12×12 m` (`50–300 trees/ha`), or dwarf high-density `'Shixia'` `1,500–1,800 trees/ha`; weather `60×60×60 cm` pits `>=2 wk` pre-plant; plant intact pot depth and stake wind-prone air-layers. | [Establishment Guide](../procedures/establish-longan.md) |
| **Care / Induction & Thinning** | Apply dry-matter fertilizer only spring through August (`Aug` N cutoff in subtropics); maintain cool dry winter `<15 °C` (`Oct–Feb`), OR induce tropically/off-season with $KClO_3$ only after leaves are `>60 d` dark-green mature; thin `1/2–2/3` distal panicle/cluster at pea stage (`6–12 mm`) and prune post-harvest height to `3.1–4.6 m`. | [Establishment & Induction](../procedures/establish-longan.md) |
| **Diagnostics / Investigate** | Check leaf flush age (`<60 d` = chlorosis/flower failure under $KClO_3$), witches' broom virus (broomed shoots + aborted flowers), excess N/warm wet winter (vegetative winter flush), alternate bearing (`20–40%` off-year slump), *Tessaratoma* stink bugs, and limb splitting in heavy `'Kohala'`/`'Diamond River'` crops. | Diagnostics below |
| **Harvest & Postharvest** | Non-climacteric: clip whole panicles (`<=30 cm` branch max) once shells turn smooth tan and fruit `>=32 mm` pass on-tree taste test; never pull fruit off brittle shells; cool fast to `4–7 °C` / `90–95% RH` (`2–3 wk`), or dry `55–70 °C` to `18–19%` moisture (`60–65° Brix`). | [Harvest & Postharvest](../procedures/harvest-longan.md) |
| **Safety / Toxins / Regulations** | Arils showed `<LRL` MCPG and trace `1.08–2.45 ug/g` dry-wt HGA in 3/5 dried commercial samples (`<LRL` canned); avoid unripe seeds (`>90 d` inedible bitter kernel); fresh produce **$SO_2$ fumigation prohibited in US domestic trade**; $KClO_3$ is a strong oxidizer triggering phytotoxic defoliation if overdosed. | Safety section below |
| **Sources & Gaps** | 12 core botanical, FAO, UF/IFAS, UH-CTAHR, and peer-reviewed physiological/toxicology papers. | [Research Log](../sources/longan-research.md) |

## Botanical Traits & Cold Hardiness Nuance

<a id="longan-clonal-propagation-rule"></a>Seedlings of *Dimocarpus longan* are genetically heterozygous, slow to reach maturity (`6 yr` in Florida; `7–8 yr` in classic Southeast Asian texts), and produce uneven small-fruited trees, whereas clonal air-layers (marcots) fruit within `2–3 years`.[^uf_fc49_longan][^morton_longan][^ctahr_fn49] In wet-soil or cyclone-prone orchards, grafted trees on uniform same-cultivar seedling rootstocks build a deeper taproot anchor than shallow fibrous air-layers, though cultivars such as `'Chuliang'` suffer up to `36%` graft incompatibility on unrelated rootstocks.[^fao_longan_prop]

<a id="longan-cold-hardiness-disagreement"></a>Regional literature conflicts explicitly on whether longan is hardier than lychee:
- **Morton (1987)** characterizes longan as *more cold-hardy than lychee*, reporting that established trees can tolerate brief `-2.22 to -3.89 °C` (`25–28 °F`) cold spells while young trees suffer `-0.56 to -1.11 °C` (`30–31 °F`) injury.[^morton_longan]
- **UF/IFAS `FC49`** explicitly rates mature Florida longan as *slightly less cold-tolerant than lychee*: young trees are damaged at `-0.5 to -1 °C` (`30–31 °F`) and killed at `-2 to -3 °C` (`27–28 °F`), while mature trees survive `-3 to -4 °C` (`25–27 °F`) only with branch dieback and risk death below `-4 °C` (`24 °F`).[^uf_fc49_longan]

Growers should treat mature canopies as borderline hardy only above `-3 °C` and protect young trees against any freeze below `0 °C`.[^uf_fc49_longan]

## Floral Induction & Panicle Biology

<a id="longan-floral-induction-cool-dry-vs-kclo3"></a>In subtropics such as southern Florida, Hawaii, and southern China, longan requires sustained cool, dry weather below `15 °C` (`Oct–Feb` in South Florida) over dormant, carbohydrate-rich terminal shoots to trigger spring flowering; warm winter rains or late nitrogen push vegetative growth instead of panicles.[^uf_fc49_longan] High-nitrogen muck soils promote heavy foliage and little flower set compared with sandy or rocky well-drained ground.[^morton_longan]

Because tropical lowlands often lack reliable `<15 °C` winters—and because cultivars like `'Kohala'` suffer severe alternate bearing (`20–40%` yield in off years)—commercial Asian growers use **potassium chlorate ($KClO_3$)** soil drenches, trenches, or foliar sprays to induce panicles year-round.[^fao_longan_mgmt][^pmc_huang_kclo3] Crucially, Huang et al. (2021) demonstrated that $KClO_3$ enters roots/leaves via nitrate transporters and reduces to toxic chlorite/hypochlorite species that trigger cytokinin/`DlFT1` floral signals **only when terminal shoot leaves are `>60 days` old and mature dark green**; treating immature `<60 d` flushes drops efficiency sharply, and excessive rates scorch chloroplasts and cause severe leaf abscission.[^pmc_huang_kclo3]

## Orchard Diagnostics & Investigations

- **Zero or sparse bloom after cool winter or $KClO_3$ drench**: Inspect autumn N history, soil moisture, and shoot age; autumn N (`Sept+`) or warm winter rainfall induces late vegetative flushes (`<60 d` leaves) incapable of floral differentiation under either winter chill or $KClO_3$.[^uf_fc49_longan][^pmc_huang_kclo3]
- **Witches' broom shoots & aborted blossoms**: Dense, tufted dwarf leaves ("witches' broom"), rolled young leaflets, and sterile brown flower clusters indicate **longan witches' broom virus**, vectored by litchi stink bugs (*Tessaratoma javanica*), psyllids, gall mites, dodder, and infected seed/budwood.[^fao_longan_mgmt]
  <a id="longan-witches-broom-virus-sanitation"></a>Use certified virus-free marcot/graft mother trees, prune and burn symptomatic twigs early, rogue heavily infected trees, control sucking vectors, and note `'Daw'`, `'Lidongben'`, and `'Shuinan No. 1'` show higher field tolerance.[^fao_longan_mgmt]
- **Heavy crop of tiny, sour, undersized fruit & limb breakage**: Over-bearing panicles exceeding `>150` fruit per cluster (especially `'Diamond River'` and `'Kohala'`) fracture horizontal branches and yield tiny fruit unless distal panicle tips (`1/2–2/3` of cluster) are thinned at the `6–12 mm` pea stage.[^uf_fc49_longan][^fao_longan_mgmt]
- **Interveinal yellowing on calcareous soil / rapid defoliation after flood**: On South Florida oolitic limestone (`pH >7`), pale new flushes with green veins indicate iron deficiency requiring summer soil drenches of chelated `Fe-EDDHA` (`Jun–Sep`) plus foliar `Mn/Zn/B/Mo/Mg`; sudden wilt after `5–10 d` standing water reflects anaerobic root death.[^uf_fc49_longan]
- **Shredded shells & rapid brown rot in boxes**: Pulling fruit from panicles instead of clipping tears the brittle `1–1.5 mm` tan shell, letting fungal rot overtake ambient packs within `3–4 days`.[^ctahr_longan_fn35][^fao_longan_harvest]

## Harvest, Storage Disputes & Postharvest Mechanics

<a id="longan-nonclimacteric-brittle-shell-harvest"></a>Longan is strictly **non-climacteric**: sugar (`18–21° Brix` in quality Asian harvests) and flesh turgor stop rising once cut, so pick panicles in 2 passes `7–10 days` apart only after external netting turns smooth dull-tan and on-tree sample tasting confirms sweetness (`>=32 mm` on `'Kohala'`).[^uf_fc49_longan][^fao_longan_harvest] Harvest in dry weather and leave only `1–2` leaves (never `>30 cm` wood) to protect next season's fruiting shoots and box packing.[^uf_fc49_longan][^fao_longan_harvest]

<a id="longan-cold-storage-disagreement"></a>Extension authorities conflict on safe chilling thresholds for fresh un-fumigated longan:
- **UH-CTAHR `F&N-35`** reports chilling browning at `0 °C` and off-flavor development below `5 °C`, recommending `4–7 °C` at `90–95% RH` (`2–3 weeks` fresh storage) when `SO2` is not used.[^ctahr_longan_fn35]
- **UH-CTAHR `F&N-36` Summary Table** lists `2 °C` (`90–95% RH`) for fresh longan, while **FAO** reports `3–4 °C` for `28–46 days` *specifically following 20-minute sulfur dioxide fumigation*.[^ctahr_fn36][^fao_longan_harvest]

In the United States, `SO2` fumigation is prohibited on fresh longan, and `SO2`-treated shells stain unevenly if hydrocooled; use clean dry forced-air cooling into `4–7 °C` (`90–95% RH`) storage for un-fumigated fruit unless cultivar trials confirm safe tolerance down to `2 °C`.[^ctahr_longan_fn35][^ctahr_fn36]

## Food Safety, Chemistry & Byproducts

<a id="longan-toxin-hga-mcpg-status"></a>Unlike unripe outbreak lychee, tested dried commercial longan arils contained `<1.00 ug/g` (below limit of reportable level) MCPG and `<1.00 ug/g` both toxins in canned fruit, though `3 of 5` dried samples contained low **hypoglycin A (`1.08–2.45 ug/g` dry weight)** alongside its structural isomer `2-amino-4-methylhex-5-ynoic acid`—roughly 10- to 100-fold lower than Muzaffarpur outbreak litchi arils (`12.4–152 ug/g` HGA; `44.9–220 ug/g` MCPG).[^pmc_isenberg_2016] Edible aril contributes `~60 kcal`, `83%` moisture, `~84 mg` vitamin C per `100 g` raw weight; seeds and pericarp remain inedible.[^uf_fc49_longan]

## Linked Procedures & Resources

- [Establish, Prune, and Flower-Induce Longan](../procedures/establish-longan.md) — Air-layering, grafting, limestone nutrition, `6–12 mm` panicle thinning, and $KClO_3$ flush-maturity rules.
- [Harvest, Cool, and Dry Longan](../procedures/harvest-longan.md) — Maturity tests, stem clipping, un-fumigated `4–7 °C` cold chain, and dried longan moisture targets.
- [Longan Research Source Log](../sources/longan-research.md) — Verified primary taxonomy, FAO, extension, and peer-reviewed sources.

[^nparks_longan]: [NParks Flora & Fauna Web: Dimocarpus longan Lour.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2848)
[^grin_longan]: [USDA ARS GRIN-Global: Dimocarpus longan Lour.](https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1207216)
[^uf_fc49_longan]: [UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape](https://journals.flvc.org/edis/en/article/download/139385/144423)
[^morton_longan]: [Morton (1987) Fruits of Warm Climates: Longan](https://www.hort.purdue.edu/newcrop/morton/longan.html)
[^fao_longan_prop]: [FAO Longan Production in Asia — Ch. 8.6 Propagation](https://www.fao.org/4/X6908E/x6908e0a.htm)
[^fao_longan_mgmt]: [FAO Longan Production in Asia — Ch. 8.8 Field Management](https://www.fao.org/4/X6908E/x6908e0c.htm)
[^fao_longan_harvest]: [FAO Longan Production in Asia — Ch. 8.10 Harvesting and Post-harvest Handling](https://www.fao.org/4/X6908E/x6908e0d.htm)
[^ctahr_longan_fn35]: [UH-CTAHR F&N-35: Longan Postharvest Quality-Maintenance Guidelines](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-35.pdf)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^pmc_huang_kclo3]: [Huang et al. (2021) KClO3-Induced Flowering in Longan](https://pmc.ncbi.nlm.nih.gov/articles/PMC8215610/)
[^pmc_isenberg_2016]: [Isenberg et al. (2016) Hypoglycin A & MCPG in Sapindaceae Arils](https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/)
