---
title: 'Pecan (Carya illinoinensis)'
type: Crop
status: draft
summary: 'Large North American hickory nut tree requiring deep well-drained soil for its taproot, Type I protandrous and Type II protogynous cultivar pairing, active zinc rosette and scab management, and rapid drying to ~4% moisture with cold/freezer storage.'
tags:
  - fruit-and-nut
  - temperate-tree-nut
  - dichogamous
  - micronutrient-sensitive
  - lipid-rich-nut
sources:
  - id: ncsu_pecan
    title: 'Carya illinoinensis (Pecan)'
    resource: 'https://plants.ces.ncsu.edu/plants/carya-illinoinensis/'
    publisher: NC State Extension Gardener Plant Toolbox
  - id: mu_af1002
    title: 'Growing Pecans in Missouri (AF1002-2022)'
    resource: 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf'
    publisher: University of Missouri Center for Agroforestry
    year: 2022
  - id: uga_b1332
    title: 'Nutritional, Environmental, and Cultural Disorders of Pecan (Bulletin 1332)'
    resource: 'https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/'
    publisher: University of Georgia Cooperative Extension
  - id: uga_home
    title: 'Growing home pecans as much an art as a science'
    resource: 'https://fieldreport.caes.uga.edu/news/growing-home-pecans-as-much-an-art-as-a-science/'
    publisher: University of Georgia Cooperative Extension
  - id: uga_scab
    title: 'Pecan Scab - Cultivars'
    resource: 'https://pecanbreeding.uga.edu/cultivars/pecan-scab.html'
    publisher: University of Georgia Pecan Breeding
  - id: uga_varieties
    title: 'New Grower Pecan Varieties'
    resource: 'https://pecans.uga.edu/content/dam/caes-subsite/pecans/docs/presentations/2021-beginners-class/21-New-Grower-Pecan-Varieties.pdf'
    publisher: University of Georgia Cooperative Extension
    year: 2021
  - id: nmsu_scab
    title: 'Pecan Scab'
    resource: 'https://pecantoolbox.nmsu.edu/node/33.html'
    publisher: New Mexico State University Extension Pecan Toolbox
  - id: nmsu_h602
    title: 'Pecan Orchard Fertilization (Guide H-602)'
    resource: 'https://pubs.nmsu.edu/_h/H602/index.html'
    publisher: New Mexico State University Extension
    year: 2005
  - id: ua_az1789
    title: 'Zinc Management in Arid Region Pecan Orchards (AZ1789)'
    resource: 'https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1789-2019.pdf'
    publisher: University of Arizona Cooperative Extension
    year: 2019
  - id: nmsu_h620
    title: 'Storing Pecans (Guide H-620)'
    resource: 'https://pubs.nmsu.edu/_h/H620/index.html'
    publisher: New Mexico State University Extension
    year: 2005
  - id: ucfs_8406
    title: 'Nuts: Safe Methods for Consumers to Handle, Store, and Enjoy (ANR Publication 8406)'
    resource: 'https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2010
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: 'Carya illinoinensis (Juglandaceae)'
  crop_group: fruit-and-nut
  claims:
    - id: type-i-and-ii-dichogamy-pairing
      kind: recommendation
      statement: 'Pair Type I (protandrous, early pollen shed) and Type II (protogynous, early stigma receptivity) pecan cultivars within 250 ft (76 m) — ideally 3 or more compatible cultivars across both types — to achieve complementary wind pollination and avoid selfing inbreeding depression.'
      quantity:
        property: max_pollinizer_distance
        value: 250
        unit: ft
      evidence:
        - source_id: mu_af1002
          relation: supports
          note: 'Recommends combining Type I and Type II cultivars within 250 ft, including 22 Midwest-adapted cultivars by type'
        - source_id: ncsu_pecan
          relation: supports
          note: 'Recommends planting 3 or more cultivars spanning Type I and Type II for reliable fruit set'
        - source_id: uga_varieties
          relation: supports
    - id: deep-soil-and-ph-bounds
      kind: recommendation
      statement: 'Plant pecans in full sun on deep, fertile, well-drained alluvial or upland soils with at least 3 ft (0.9 m) of friable, permeable profile to accommodate the deep taproot; keep humid-region soil pH at 6.0 to 6.5 (tolerated up to 7.5 in native bottomlands, while alkaline calcareous soils above 7.5 fix zinc and iron).'
      quantity:
        property: minimum_rootable_soil_depth
        value: 3
        unit: ft
      evidence:
        - source_id: mu_af1002
          relation: supports
        - source_id: uga_home
          relation: supports
        - source_id: ua_az1789
          relation: qualifies
          note: 'Documents western calcareous soils at pH 7.8 to 8.4 requiring repeated foliar Zn or fertigated Zn-EDTA'
    - id: zinc-rosette-versus-mouse-ear
      kind: descriptive
      statement: 'Diagnose pecan zinc rosette by shortened shoot internodes, pale interveinal chlorosis, wavy-margined narrow leaves, and terminal dieback corrected with early-season foliar zinc sprays on expanding leaves; distinguish zinc rosette from nickel-deficiency mouse-ear, which shows blunt rounded leaflet tips at spring parachute stage and is worsened by excessive soil zinc on sandy acidic soils.'
      quantity:
        property: foliar_zn_visual_deficiency_threshold
        value: 40
        unit: ppm
      evidence:
        - source_id: uga_b1332
          relation: supports
          note: 'Georgia target >= 50 ppm leaf Zn (visual symptoms < 40 ppm) and warns excess Zn induces Ni mouse-ear on acidic sandy soils'
        - source_id: ua_az1789
          relation: qualifies
          note: 'Arizona Zn-EDTA fertigation research identifies 15 ppm single-tree photosynthesis floor and 30 ppm orchard-block minimum adequate threshold (adequate 30-100 ppm)'
        - source_id: nmsu_h602
          relation: supports
    - id: scab-resistance-priority
      kind: recommendation
      statement: 'In humid regions where pecan scab (Fusicladium effusum) causes velvety black lesions on young leaves, twigs, and shucks leading to nut drop or stick-tights, plant genetically scab-resistant cultivars for home or low-input sites because spraying mature 70 to 100 ft canopies 7 to 10 times per season is impractical.'
      evidence:
        - source_id: uga_scab
          relation: supports
        - source_id: uga_home
          relation: supports
          note: 'Lists scab-resistant home selections including Elliott, Kanza, Gloria Grande, and Sumner'
        - source_id: nmsu_scab
          relation: supports
          note: 'Quantifies >25% shuck scab quality loss, >50% drop/stick-tight threshold, and pathogen race breakdown on older cultivars'
    - id: shuck-split-drying-and-freezer-rancidity
      kind: recommendation
      statement: 'Harvest promptly once mature green shucks split brownish-black and dry nuts begin falling, rapidly cure early nuts down from 25 to 30% to ~4% kernel moisture, and freeze kernels or in-shell pecans at 0 F (-18 C) for 2 to 5 years because ~73 to 75% unsaturated kernel lipids go rancid rapidly at room temperature.'
      quantity:
        property: target_kernel_moisture
        value: 4
        unit: percent
      evidence:
        - source_id: nmsu_h620
          relation: supports
        - source_id: mu_af1002
          relation: supports
        - source_id: ucfs_8406
          relation: supports
---

# Pecan (*Carya illinoinensis*)

The **pecan** (*Carya illinoinensis*, family Juglandaceae) is North America's largest native orchard nut tree, reaching `70–100 ft` tall and `40–75 ft` wide with a strong anchoring taproot[^ncsu_pecan]. Commercial and home success rests on four biological constraints: complementary **Type I (protandrous) vs. Type II (protogynous)** flowering for cross-pollination[^mu_af1002][^ncsu_pecan], deep well-drained soil with **leaf-monitored zinc nutrition**[^uga_b1332][^ua_az1789], **scab-resistant cultivar selection** in humid summer climates[^uga_scab][^uga_home], and prompt **~4% moisture drying plus freezing** to protect `73–75%` unsaturated kernel oils from rancidity[^nmsu_h620][^mu_af1002].

## Quick Reference Card

| Aspect | Practical Specification | Primary Basis |
| --- | --- | --- |
| **Material** | Hardy Zones `5a–9b`; match growing-degree-day latitude (**Northern** short-season cultivars like `'Kanza'`/`'Pawnee'` vs. **Southern** long-season cultivars like `'Elliott'`/`'Sumner'`/`'Desirable'`); grafted nursery trees or seedlings later topworked | [^ncsu_pecan][^mu_af1002][^uga_home][^uga_varieties] |
| **Site / Soil / pH** | Full sun, deep fertile well-drained alluvial loam or `>= 3 ft` friable upland profile over permeable subsoil (no shallow claypans/waterlogging); humid target **pH `6.0–6.5`** (tolerates up to `7.5`; western calcareous `pH 7.8–8.4` ties up Zn/Fe) | [^mu_af1002][^uga_home][^ua_az1789] |
| **Planting & Spacing** | Initial orchard **`>= 30–35 ft`** (eventually thinned 50% to `>= 60–70 ft` permanent spacing) or wide yard spacing; pair **Type I + Type II** cultivars within **`250 ft` (`3+` cultivars recommended)**; bare-root taproot pruning only to damaged tips | [^mu_af1002][^ncsu_pecan] |
| **Care / Nutrition / Training** | Central-leader training with wide crotch angles (`10 gal` establishment soak / `1–2 in/wk` dry-spell irrigation; `1.5 in/wk` critical in early Sept fill); mid-summer leaf sampling **July 7–early Aug**; `3–5+` early-season foliar **`ZnSO4` + UAN32** sprays starting at bud break | [^mu_af1002][^uga_home][^ua_az1789][^nmsu_h602] |
| **Diagnostics / Investigate** | **Zinc rosette:** pale interveinal chlorosis, wavy narrow margins, bunched shortened shoot internodes, terminal dieback (**check `< 40 ppm` GA / `< 30 ppm` AZ leaf Zn**). **Mouse-ear (Ni deficiency):** blunt/rounded parachute-stage leaflet tips on sandy acidic soil (often triggered by over-applying Zn!). **Pecan scab** (*Fusicladium effusum*): velvety black lesions on young leaves, twigs, & shucks causing abortion or stick-tights | [^uga_b1332][^ua_az1789][^nmsu_scab] |
| **Harvest & Postharvest** | Late Sept–Nov shuck split; shake/gather promptly off ground, cure from `25–30%` down to **`~4%` kernel moisture** (avoid slow damp windrows); store dry-cooled at `32–36 °F` (`12–18 mo`) or **freeze at `0 °F` (`24–60 mo`)** in airtight containers; guard against ammonia leaks | [^mu_af1002][^nmsu_h620][^ucfs_8406] |
| **Safety / Quality Risks** | Avoid mold/aflatoxin & black tannin kernel staining by drying promptly; keep harvested nuts off damp soil and away from strong odors or ammonia coolant leaks; do not wash in-shell pecans before storage | [^nmsu_h620][^ucfs_8406] |
| **Sources & Gaps** | 11 verified primary institutional sources; southern/midwestern & arid Southwest nutrition/scab protocols reconciled with explicit regional scope | [Research dossier](../sources/pecan-research.md) |

## Linked Workflow Guides

- [Establish and Manage Pecan Orchards](../procedures/establish-pecan.md) — Type I/Type II pollination layout, deep taproot planting, central-leader pruning, foliar zinc spray programs, and scab/mouse-ear scouting.
- [Harvest, Cure, and Store Pecans](../procedures/harvest-pecan.md) — shuck-split harvest timing, rapid forced-air drying to `~4%` moisture, freezer rancidity control, and tempering.
- [Pecan Research Sources](../sources/pecan-research.md) — primary university extension sources and knowledge gaps.

## Key Claims & Cultivation Context

### Type I vs. Type II Dichogamy & Pollination Design

<a id="type-i-and-ii-dichogamy-pairing"></a>Although every pecan tree bears both male catkins and female nutlet clusters, individual cultivars exhibit **heterodichogamy**, shedding pollen and opening stigmas out of phase to avoid self-fertilization and inbreeding depression (`poor nut fill / premature drop`)[^mu_af1002][^ncsu_pecan]:

- **Type I (Protandrous):** Catkins shed pollen **early** in the spring bloom window while the tree's own female pistillate flowers become receptive later (examples: `'Pawnee'`, `'Desirable'`, `'Caddo'`, `'Major'`, `'Peruque'`)[^mu_af1002][^uga_varieties].
- **Type II (Protogynous):** Female pistillate flowers become receptive **first**, before the same tree sheds its pollen (examples: `'Kanza'`, `'Elliott'`, `'Stuart'`, `'Sumner'`, `'Gloria Grande'`, `'Lakota'`)[^mu_af1002][^uga_varieties][^uga_home].
- **Orchard rule:** Combine compatible **Type I and Type II cultivars** sharing overlapping maturity climates within **`250 ft` (`76 m`)** upwind across prevailing spring breezes; home and small plantings do best with **at least `3` compatible cultivars** spanning both dichogamy types for overlap insurance against late frosts or alternate bearing[^mu_af1002][^ncsu_pecan].

### Deep Soil & Regional pH Context

<a id="deep-soil-and-ph-bounds"></a>Pecan roots explore large soil volumes via a deep taproot and lateral feeder network (`~6 ft` deep zones, concentrated feeder roots `~18 in` deep across `2×` canopy spread)[^ncsu_pecan][^nmsu_h602]. Require **at least `3 ft` (`0.9 m`) of friable, well-drained soil** above rock, hardpan, or prolonged saturation[^mu_af1002]. Humid southeastern and midwestern orchards target **pH `6.0–6.5`** (`6.0–7.5` range across river bottoms)[^uga_home][^mu_af1002]; arid southwestern orchards on calcareous soils (**pH `7.8–8.4`**) face `100-fold` lower zinc solubility per pH unit rise and must bypass soil zinc fixation with repeated foliar sprays or fertigated chelates (`Zn-EDTA`)[^ua_az1789][^nmsu_h602].

### Zinc Rosette vs. Nickel Mouse-Ear & Leaf Diagnostics

<a id="zinc-rosette-versus-mouse-ear"></a>Pecans have an unusually high zinc requirement for cell expansion and auxin metabolism:

- **Zinc Rosette:** Visual deficiency shows pale yellowish interveinal chlorosis, wavy leaflet margins, narrowed distorted leaflets, bunched shortened terminal internodes ("rosette"), and eventual twig dieback[^uga_b1332][^ua_az1789]. Foliar applied zinc is **phloem-immobile** inside the tree: droplets only feed immature expanding leaves touched directly by spray (`~1%` surface uptake; `~8%` at leaf axils), so sprays at bud break and `7–21 day` expansion intervals are essential where deficiency persists[^ua_az1789][^nmsu_h602].
- **Regional leaf zinc thresholds:** Collect **mid-summer leaflet samples (July 7 to early August)** using the middle pair of leaflets from sunlit mid-shoot compound leaves (`>= 60` leaflets/block; acid-wash with `0.1%` HCl if sprayed)[^ua_az1789][^uga_home]. Georgia/Southeast guidance flags **`< 40 ppm`** as visual-deficiency risk and targets **`>= 50 ppm`** leaf Zn[^uga_b1332], whereas Arizona Zn-EDTA fertigation studies found **`< 30 ppm`** deficient at orchard scale (`30–100 ppm` adequate; `15 ppm` single-tree photosynthetic floor)[^ua_az1789].
- **Critical Differential — Mouse-Ear (Nickel Deficiency):** On sandy, acidic coastal-plain soils, **over-applying zinc**, heavy N/Ca/K fertilization, or severe drought can induce **nickel (Ni) deficiency**, producing blunt, rounded ("mouse-ear") leaflet tips as spring buds unfold at the parachute stage[^uga_b1332]. Never keep dumping soil zinc onto trees displaying blunt rounded leaflet tips—verify leaf tissue analysis and apply trace nickel or pause excess zinc[^uga_b1332].

### Pecan Scab (*Fusicladium effusum*)

<a id="scab-resistance-priority"></a>In warm, humid summer regions, **pecan scab** (*Fusicladium effusum*) is the primary yield-limiting disease[^nmsu_scab][^uga_scab]. Overwintering spores release onto tender spring growth during morning dew drying and infect young leaves, green twigs, and developing nut shucks whenever `4–12 hours` of free moisture coincide with `50–95 °F` (`59–77 °F` optimum)[^nmsu_scab]. When dark velvety scab lesions cover **`> 25%`** of a developing shuck prior to shell hardening, nut fill and size drop; **`> 50%`** coverage drives nut abortion and fused "stick-tights"[^nmsu_scab][^uga_scab]. Because commercial orchards rely on **`7–10` high-pressure preventative sprays every `10–21 days`**, backyard and low-input growers should plant **scab-resistant cultivars** (`'Elliott'`, `'Kanza'`, `'Gloria Grande'`, `'Sumner'`) and keep monitoring resistance, as pathogenic races can gradually overcome older cultivars[^uga_home][^uga_scab][^nmsu_scab].

### Shuck-Split Harvest, Drying & Lipid Rancidity

<a id="shuck-split-drying-and-freezer-rancidity"></a>Pecan kernels contain **`73–75%` oil (`~93%` unsaturated, dominated by oleic and linoleic acids)**[^nmsu_h620][^mu_af1002]. Harvest as soon as four-valved shucks split brown-black and curl off dried shells in September–November[^mu_af1002]. Early-shaken nuts hold `25–30%` water and must be cured promptly via dry ventilation or forced air down to **`~4%` kernel moisture** (slow `3–4 week` damp outdoor piles promote mold and tannic shell-lining staining)[^nmsu_h620]. At `70 °F`, shelled kernels go stale or rancid in roughly **`3 months`** (`4 mo` in-shell); keep in **`0 °F` (`-18 °C`)** airtight freezer containers for **`2 to 5 years`** of fresh flavor, far away from strong odors or ammonia refrigeration leaks (which permanently blacken kernels)[^nmsu_h620][^mu_af1002][^ucfs_8406].

[^ncsu_pecan]: NC State Extension Plant Toolbox *Carya illinoinensis*: <https://plants.ces.ncsu.edu/plants/carya-illinoinensis/>
[^mu_af1002]: University of Missouri Center for Agroforestry, AF1002-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf>
[^uga_b1332]: UGA Cooperative Extension Bulletin 1332: <https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/>
[^uga_home]: UGA Extension Home Pecans: <https://fieldreport.caes.uga.edu/news/growing-home-pecans-as-much-an-art-as-a-science/>
[^uga_scab]: UGA Pecan Breeding Scab Guide: <https://pecanbreeding.uga.edu/cultivars/pecan-scab.html>
[^uga_varieties]: UGA Beginners Class Pecan Varieties (2021): <https://pecans.uga.edu/content/dam/caes-subsite/pecans/docs/presentations/2021-beginners-class/21-New-Grower-Pecan-Varieties.pdf>
[^nmsu_scab]: NMSU Extension Pecan Toolbox Scab: <https://pecantoolbox.nmsu.edu/node/33.html>
[^nmsu_h602]: NMSU Extension Guide H-602: <https://pubs.nmsu.edu/_h/H602/index.html>
[^ua_az1789]: UA Cooperative Extension AZ1789 (2019): <https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1789-2019.pdf>
[^nmsu_h620]: NMSU Extension Guide H-620: <https://pubs.nmsu.edu/_h/H620/index.html>
[^ucfs_8406]: UC ANR Publication 8406: <https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf>
