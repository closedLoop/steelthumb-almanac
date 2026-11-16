---
type: Crop
title: Yuzu
description: Cold-hardy aromatic Japanese sour citrus (Citrus × junos) of Ichang papeda and mandarin ancestry, grown grafted for thorny vigor control and harvested green or winter yellow for fragrant zest, juice, and peel oil.
status: draft
sources:
- id: ucr-yuzu
  title: Yuzu ichandrin (papeda hybrid), CRC 1216 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc1216
- id: grin-yuzu
  title: Taxon Citrus × junos Siebold ex Yu. Tanaka — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10725
- id: shimizu-2016
  title: Hybrid Origins of Citrus Varieties Inferred from DNA Marker Analysis of Nuclear and Organelle Genomes — Shimizu et al. (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/
- id: kim-2019-yuzu
  title: Agrometeorological Analysis on the Freeze Damage Occurrence of Yuzu Trees in Goheung, Jeonnam Province in 2018 — Kim, Koh, & Kim (2019)
  resource: https://www.online-rpd.org/upload/pdf/RPD-2019-25-2-71.pdf
- id: omura-2016
  title: Citrus breeding, genetics and genomics in Japan — Omura & Shimada (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/
- id: lanphi-2008-yuzu
  title: Characteristic Aroma Composition Profile of Mature Stage Citrus junos (Yuzu) Peel Oil from Different Origins — Lan Phi & Sawamura (2008)
  resource: https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uf-hlb
  title: Citrus Greening FAQ — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ichandarin-parentage
    kind: descriptive
    statement: 'Yuzu (Citrus × junos) is a cold-hardy ichandarin hybrid combining Citrus ichangensis and a sour mandarin (C. reticulata var. austera), genetically distinct from true citron (C. medica) and possessing its own C09 cytotype.'
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Parentage/origins and Notes and observations
    - source_id: grin-yuzu
      relation: supports
      locator: Taxon Citrus × junos Siebold ex Yu. Tanaka
    - source_id: shimizu-2016
      relation: supports
      locator: Factorial analysis, cytotype C09, and Fig 8
  - id: mature-tree-freeze-limit
    kind: descriptive
    statement: 'In Korean orchard freeze studies, deep-dormant mature yuzu trees sustain physiological freeze injury around -10 °C while young trees show injury near -8 °C; spring de-acclimation raises vulnerability to sudden drops between -10 °C and 0 °C.'
    applicability:
      conditions: Korean winter-minimum observations in Goheung; partial deaths occurred at -10.28 °C and severe orchard dieback followed -11.5 °C to -12.6 °C events.
    quantity:
      property: freeze_damage_threshold_temperature
      unit: degC
      min: -10
      max: -8
      basis: juvenile vs mature dormant tree threshold range in Goheung review
    evidence:
    - source_id: kim-2019-yuzu
      relation: supports
      locator: Abstract and Introduction (pp. 71–72)
  - id: tree-stature-thorns
    kind: descriptive
    statement: 'Grafted UCR yuzu trees on Carrizo and C-35 citrange reach approximately 14 ft (4.3 m) at 26 years with upright, rigid, medium-dense branches bearing axillary thorns up to 5 mm long.'
    applicability:
      conditions: Evaluated on Carrizo and C-35 citrange rootstocks at Riverside, California.
    quantity:
      property: axillary_thorn_length_max
      unit: mm
      value: 5
      basis: leaf-axil spine measurement on UCR CRC 1216
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Notes and observations (11/2009, TJS)
  - id: fruit-metrics-and-seeds
    kind: descriptive
    statement: 'UCR September–October yuzu samples averaged 52 g fruit weight, 3.9 mm pebbly rind, 27.7 plump seeds per fruit, 18% juice content, and 4.5% citric acid.'
    applicability:
      conditions: 2003–2007 UCR Riverside and Lindcove early-season evaluations; fruit weight continues increasing into late November in Japan.
    quantity:
      property: citric_acid_concentration
      unit: percent
      value: 4.5
      basis: mean juice titratable acidity (as citric acid) across UCR evaluation samples
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Notes and observations (2003–2007 CVC evaluation)
  - id: november-peel-oil-yield
    kind: descriptive
    statement: 'Mature yellow Japanese yuzu harvested in November yields 0.18% to 0.27% cold-pressed flavedo essential oil dominated by d-limonene with a relatively low monoterpene-to-sesquiterpene ratio (12.3–19.4).'
    applicability:
      conditions: Early to late November harvests across five Japanese production districts (Kochi, Tokushima, Ehime, Oita, Wakayama).
    quantity:
      property: cold_pressed_peel_oil_yield
      unit: percent
      min: 0.18
      max: 0.27
      basis: hand-pressed flavedo essential oil across November Japanese samples
    evidence:
    - source_id: lanphi-2008-yuzu
      relation: supports
      locator: Results and Discussion, Table 1 (pp. 360–361)
  - id: seedling-juvenility-grafting
    kind: recommendation
    statement: 'Propagate orchard and garden yuzu by grafting onto trifoliate or trifoliate-hybrid rootstock rather than from seed, because citrus seedlings pass through a heavily thorned, non-flowering juvenile phase exceeding a decade.'
    evidence:
    - source_id: omura-2016
      relation: supports
      locator: Citrus breeding in Japan and Flowering sections
    - source_id: uga-b804
      relation: supports
      locator: Varieties and Rootstocks
  - id: hlb-quarantine-and-diagnostics
    kind: recommendation
    statement: 'Purchase only certified nursery trees and inspect foliage for asymmetrical blotchy mottle distinct from symmetrical micronutrient chlorosis, because Huanglongbing (HLB) spreads via Asian citrus psyllids and grafting and has no cure.'
    evidence:
    - source_id: uf-hlb
      relation: supports
      locator: What are the symptoms of HLB infection? and Treatment sections
    - source_id: uga-b804
      relation: supports
      locator: Selecting and Planting Trees
  - id: essential-oil-phototoxicity-caution
    kind: descriptive
    statement: 'Cold-pressed citrus peel oils in general can carry nonvolatile phototoxic furocoumarins alongside irritating monoterpenes, though quantitative furocoumarin concentration limits specifically for yuzu peel oil were not measured in the inspected reviews.'
    evidence:
    - source_id: citrus-eo-safety
      relation: supports
      locator: Abstract and Section 3.2 Nonvolatile Compounds
---

# Yuzu (*Citrus × junos*)

<a id="ichandarin-parentage"></a>
Yuzu (*Citrus × junos* Sieb. ex Tanaka) is a cold-hardy *ichandarin* hybrid of *Citrus ichangensis* (*C. cavaleriei*) and a sour mandarin (*C. reticulata* var. *austera*) originating in the upper Yangtze basin of China and cultivated for over a millennium in Japan and Korea.[^ucr-yuzu][^grin-yuzu][^shimizu-2016] Genetically, yuzu carries a distinct *C. ichangensis*-derived maternal cytotype (`C09`) and gave rise to several Japanese sour citrus relatives (*hanayu*, *kabosu*, *jabara*), contrasting sharply with true citron (*C. medica*), which is an ancestral, frost-tender species.[^shimizu-2016][^ucr-yuzu]

<a id="mature-tree-freeze-limit"></a>
That *C. ichangensis* parentage makes yuzu among the hardiest edible fruiting *Citrus*: Korean field investigations place freeze-injury limits for fully acclimated mature trees around `-10 °C` (`14 °F`) and young trees near `-8 °C` (`17.6 °F`), while Frank Meyer observed wild-cultivated trees surviving winters near `10 °F` (`-12.2 °C`) in southern Gansu.[^kim-2019-yuzu][^ucr-yuzu] However, warm March–April spells followed by abrupt drops near `0 °C` strip dormancy and trigger severe spring dieback, and drought stress or cold northwest winds lower survival below the theoretical minimum.[^kim-2019-yuzu]

<a id="tree-stature-thorns"></a>
At maturity on Carrizo or C-35 citrange rootstock at Riverside, 26-year-old yuzu trees grow to roughly `14 ft` (`4.3 m`) tall with upright, rigid branches and winged petioles; unpruned canopies become tall and stiff, and **each leaf axil carries sharp thorns up to `5 mm` long**.[^ucr-yuzu]

<a id="fruit-metrics-and-seeds"></a>
Fruit are oblate (`~4.7 cm` wide × `4.3 cm` high at UCR; `52 g` mean in Sept–Oct California samples, expanding to `124–128 g` by late November in Shizuoka, Japan) with a bumpy, pebbly `3.9 mm` rind, `~27.7` plump seeds, modest juice yield (`~18%`), and high titratable acidity (`~4.5%` citric acid).[^ucr-yuzu]

<a id="november-peel-oil-yield"></a>
Unlike sudachi, which loses quality on yellowing, yuzu serves two distinct culinary windows: tight, aromatic **immature green fruit (*aoyuzu*)** picked in late summer/early autumn for fresh zest and condiments, and **full-yellow winter fruit** peaking in November–December when flavedo essential oil (`0.18–0.27%` cold-pressed) and characteristic floral/sesquiterpene depth crest.[^ucr-yuzu][^lanphi-2008-yuzu]

<a id="seedling-juvenility-grafting"></a>
Because citrus seedlings undergo an intensely thorny juvenile phase lasting over a decade before flowering, orchardists and gardeners establish yuzu from **grafted, certified nursery trees** on cold-hardy trifoliate or citrange rootstocks.[^omura-2016][^uga-b804]

<a id="hlb-quarantine-and-diagnostics"></a>
Under endemic or spreading **Huanglongbing (HLB)** pressure, growers must source state-certified pathogen-free stock and watch for asymmetrical blotchy leaf mottle and lopsided fruit—distinct from symmetrical micronutrient deficiencies—because no curative treatment exists once a tree is infected.[^uf-hlb][^uga-b804]

<a id="essential-oil-phototoxicity-caution"></a>
While yuzu pulp and grated zest are standard culinary ingredients, concentrated cold-pressed citrus peel essential oils can contain nonvolatile furocoumarins and terpene skin sensitizers requiring topical phototoxicity caution unless bergapten-free fractions are verified.[^citrus-eo-safety]

## Quick reference

Seed-packet-style summary linking directly to actionable establishment, harvest, and research notes inside this reference bundle.

| Field | Guidance |
| --- | --- |
| **Material** | Labelled grafted tree on cold-hardy *Poncirus trifoliata* ('Rubidoux', 'Rich 16-6', dwarf 'Flying Dragon') or citrange/citrumelo rootstock (`US-812`, `US-942`, `Carrizo`) from a certified nursery; avoid uncertified budwood or seedling propagation unless accepting >10 years of thorny juvenility ([establish yuzu](../procedures/establish-yuzu.md#certified-stock-selection)). |
| **Site, Soil & pH** | Full sun (`>=6–8 h/day`), elevated slope or frost-draining exposure avoiding enclosed frost pockets and stagnant water; well-drained loam/sandy loam at **`pH 6.0–7.0`** (`5.5–8.0` tolerably; container mixes acid-buffered). Protected USDA Zones `8b–10` outdoors (margin `8a` with microclimate shelter) or overwintered in containers ([site and soil](../procedures/establish-yuzu.md#soil-and-drainage)). |
| **Planting & Spacing** | Spring planting after last hard freeze; plant with **crown/first lateral roots level with soil** and graft union well above grade (`~4–6 in`), spacing `8–15 ft` (`6–10 ft` compact) in ground or progressive terracotta/air-pruned pots. Keep mulch **`12 in` clear of trunk** ([planting depth & spacing](../procedures/establish-yuzu.md#planting-depth-and-union)). |
| **Care, Pruning & Thorny Wood** | Wear heavy leather gloves and eye protection when pruning/picking near **`5 mm` axillary spines**. Pinch upright vigor after spring bloom, trim inward-crossing thorny shoots to prevent wind-scarred rinds, remove rootstock suckers below the graft union cleanly, and **withhold fertilizer Aug 1–Feb 15** so autumn shoots harden before winter ([thorny pruning & suckers](../procedures/establish-yuzu.md#thorny-canopy-and-suckers)). |
| **Diagnostics / Investigate** | **Asymmetrical blotchy leaf mottle + lopsided fruit with aborted seeds** -> suspect **HLB**, contact Extension/ag department immediately (vs *symmetrical* interveinal chlorosis = zinc/iron deficiency). **Waterlogged decline / brown sloughing feeder-root cortex or basal bark gumming** -> *Phytophthora* root/foot rot. **Scrape cold-damaged bark** after thaw: green cambium = alive vs tan/brown = dead, and **delay freeze pruning until spring flush** shows true dieback line ([diagnostics & freeze recovery](../procedures/establish-yuzu.md#post-freeze-wait-and-prune)). |
| **Harvest & Postharvest** | Two harvests: **Green *aoyuzu*** (late Aug–Oct prior to color break) for high- chlorophyll, tightly adherent sharp zest; **Mature yellow** (Nov–Jan) once peel turns vivid yellow (`4` to orange-yellow) and fruit reaches `~110–128 g`, maximizing flavedo essential oil (`0.18–0.27%`) and juice percentage. **Clip flush stems cleanly** with blunt snips (`~2 mm` button) rather than pulling ([harvest windows & clipping](../procedures/harvest-yuzu.md#green-vs-yellow-windows)). |
| **Safety & Quarantine** | **5 mm spines** risk puncture wounds and fruit wind-rub; **citrus quarantine rules** prohibit moving backyard scion wood or fruit across HLB/canker zones; concentrated cold-pressed citrus peel oils may carry skin-irritating terpenes and unquantified furocoumarins—avoid undiluted skin + UV exposure ([extracting oil safely](../procedures/harvest-yuzu.md#safe-zest-and-oil-handling)). |
| **Sources & Research Gaps** | Grounded in UCR CRC 1216, USDA GRIN, Shimizu et al. (2016), Kim et al. (2019), Lan Phi & Sawamura (2008), Kon & Shimba (1987), UGA Bulletins 804/1589, UF/IFAS, UC IPM, and RHS. Key gaps remain on own-root seedling years-to-bloom, yuzu-specific cold-storage RH/temp shelves, and cultivar-level furocoumarin assays ([yuzu research summary](../sources/yuzu-research.md)). |

Full workflows: [establish and maintain yuzu](../procedures/establish-yuzu.md), [harvest green vs yellow yuzu](../procedures/harvest-yuzu.md), and [research provenance](../sources/yuzu-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Own-root polyembryonic seedling vs grafted trifoliate years-to-bearing specifically in *C. × junos* | Setting realistic timeline expectations for seed-started rootstock or heirloom seedling trees | Track controlled seedling-vs-grafted bloom year trials in Japanese extension or botanical reports. |
| Cultivar-specific *aoyuzu* (green) vs mature yellow volatile shift and quantitative green condiment salt-curing stability | Timing early green harvests and safe shelf-life rules for fresh grated peel pastes | Inspect NARO / Kochi Prefecture horticulture trials comparing August–September vs November flavedo volatiles and processing stability. |
| Direct linear furocoumarin (bergapten/oxypeucedanin) quantification in cold-pressed *C. × junos* oil | Defining precise dermal phototoxicity limits for topical vs culinary peel oil extraction | Obtain peer-reviewed HPLC/MS furocoumarin panels specifically measuring yuzu cold-pressed flavedo oil. |

[^ucr-yuzu]: [UCR Givaudan Citrus Variety Collection — Yuzu CRC 1216](https://citrusvariety.ucr.edu/crc1216)
[^grin-yuzu]: [USDA-ARS GRIN-Global — Citrus × junos Siebold ex Yu. Tanaka](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10725)
[^shimizu-2016]: [Shimizu et al. (2016) — Hybrid Origins of Citrus Varieties (PMC5130255)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/)
[^kim-2019-yuzu]: [Kim, Koh, & Kim (2019) — Freeze Damage Occurrence of Yuzu Trees in Goheung, Res. Plant Dis. 25(2):71–78](https://www.online-rpd.org/upload/pdf/RPD-2019-25-2-71.pdf)
[^omura-2016]: [Omura & Shimada (2016) — Citrus breeding, genetics and genomics in Japan (PMC4780800)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/)
[^lanphi-2008-yuzu]: [Lan Phi & Sawamura (2008) — Mature Yuzu Cold-Pressed Peel Oil Composition, Food Sci. Technol. Res. 14(4):359–366](https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
