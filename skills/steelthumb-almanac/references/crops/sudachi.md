---
type: Crop
title: Sudachi
description: Compact Tokushima aromatic sour citrus (Citrus × sudachi) of the yuzu-ichandarin lineage, harvested strictly immature green before degreening erodes its sharp peel fragrance and 5% citric acidity.
status: draft
sources:
- id: ucr-sudachi
  title: Sudachi ichandrin (papeda hybrid), CRC 3471 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3471
- id: grin-sudachi
  title: Taxon Citrus × sudachi hort. ex Shirai — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314333
- id: shimizu-2016
  title: Hybrid Origins of Citrus Varieties Inferred from DNA Marker Analysis of Nuclear and Organelle Genomes — Shimizu et al. (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/
- id: kitagawa-1982-sudachi
  title: Effect of Temperature and Packaging on the Quality of Sudachi (Citrus sudachi Hort. ex Shirai) — Kitagawa, Kawada, & Tarutani (1982)
  resource: https://www.jstage.jst.go.jp/article/jjshs1925/51/3/51_3_350/_pdf
- id: omura-2016
  title: Citrus breeding, genetics and genomics in Japan — Omura & Shimada (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/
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
  - id: tokushima-hybrid-lineage
    kind: descriptive
    statement: 'Sudachi (Citrus × sudachi) originated as a chance seedling in Tokushima Prefecture, Japan, traditionally described as an ichandarin hybrid (C. ichangensis × mandarin) while molecular and germplasm records place it with C. × junos / pummelo ancestry and Koji (C18) organelle cytotype.'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Parentage/origins and Notes (11/2009, TJS)
    - source_id: grin-sudachi
      relation: supports
      locator: Taxon Citrus × sudachi hort. ex Shirai
    - source_id: shimizu-2016
      relation: supports
      locator: Cluster III and Table 12 (cytotype C18)
  - id: compact-habit-and-thorns
    kind: descriptive
    statement: 'On Carrizo and C-35 citrange rootstocks at UCR Riverside, 26-year-old sudachi trees remained compact (~8 ft tall) with dense spreading branches, 5 mm axillary spines, and good field resistance to citrus canker, gummosis, and root borer.'
    applicability:
      conditions: 26-year UCR accession trees on Carrizo and C-35 citrange; seedling/own-root trees may differ.
    quantity:
      property: mature_grafted_tree_height
      unit: ft
      value: 8
      basis: 26-year height on Carrizo/C-35 citrange at Riverside
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes and observations (11/2009 TJS and 1963 WPB)
  - id: small-high-acid-fruit
    kind: descriptive
    statement: 'Sudachi bears small oblate green fruit averaging 27.2 g (1.9 mm rind, ~9.1 seeds) with higher early-season juice yield (34.4%) and sharper titratable acidity (~5% citric acid) than yuzu.'
    applicability:
      conditions: UCR Riverside September–October formal evaluation (2003–2007).
    quantity:
      property: juice_citric_acid_concentration
      unit: percent
      value: 5
      basis: 5-year UCR mean citric acid percent
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes and observations (2003–2007 CVC evaluation)
  - id: harvest-green-before-yellowing
    kind: recommendation
    statement: 'Harvest sudachi strictly in the immature green stage (mid-August through early October outdoors in Tokushima; before Sept color break at Riverside) because characteristic aroma vanishes and juice quality declines once peel yellows.'
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Introduction and Summary (p. 350, p. 357)
    - source_id: ucr-sudachi
      relation: supports
      locator: Season of ripeness and 1963 WPB note
  - id: cured-ldpe-cold-storage
    kind: recommendation
    statement: 'Extend green sudachi shelf life 4–6 months by pre-curing 2–4 days at ambient temperatures to ~3.6–7.1% weight loss before sealing in thin 0.02–0.03 mm LDPE bags at 1–2 °C; thicker 0.06–0.08 mm films or uncured sealing cause CO2 peel injury.'
    quantity:
      property: cold_storage_temperature
      unit: degC
      min: 1
      max: 2
      basis: post-curing 0.02–0.03 mm LDPE sealed storage optimum
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Results and Summary (pp. 351–357)
  - id: certified-grafted-establishment
    kind: recommendation
    statement: 'Establish sudachi from certified disease-free grafted nursery stock on cold-hardy rootstocks rather than seedlings, bypassing multi-year thorny juvenility while reducing Huanglongbing (HLB) and tristeza introduction risk.'
    evidence:
    - source_id: omura-2016
      relation: supports
      locator: Flowering (juvenile delay)
    - source_id: uga-b804
      relation: supports
      locator: Rootstocks and Selecting and Planting Trees
    - source_id: uf-hlb
      relation: supports
      locator: How is HLB spread?
  - id: essential-oil-phototoxicity-gap
    kind: descriptive
    statement: 'Cold-pressed citrus flavedo oils can carry skin-sensitizing terpenes and phototoxic furocoumarins alongside surface pesticide residues, though sudachi-specific linear furocoumarin assays remain unverified in the reviewed sources.'
    evidence:
    - source_id: citrus-eo-safety
      relation: supports
      locator: Introduction and Section 3.2 Nonvolatile Compounds
---

# Sudachi (*Citrus × sudachi*)

<a id="tokushima-hybrid-lineage"></a>
Sudachi (*Citrus × sudachi* hort. ex Shirai) is an aromatic green-culinary acid citrus arising as a chance seedling in Tokushima Prefecture on Shikoku Island, Japan.[^ucr-sudachi] Long grouped as an *ichandarin* hybrid of *Citrus ichangensis* × mandarin, USDA-ARS GRIN treats its parentage as involving yuzu (*C. × junos*) and *C. maxima*, while Shimizu et al. (2016) found it carries the Koji cytoplasmic type (`C18`) and nuclear affinities within the *C. reticulata* / *ichangensis* hybrid pool—wholly distinct in lineage, cold behavior, and culinary timing from frost-tender true citron (*C. medica*).[^ucr-sudachi][^grin-sudachi][^shimizu-2016]

<a id="compact-habit-and-thorns"></a>
In comparison with yuzu (`~14 ft` at 26 years on the same rootstocks at Riverside), sudachi forms a noticeably **smaller, slower-growing tree (~`8 ft` tall at 26 years on Carrizo and C-35 citrange)** with dense branching, small-winged petioles, **axillary spines up to `5 mm`**, and documented field resistance to citrus canker, gummosis, and citrus root borer.[^ucr-sudachi]

<a id="small-high-acid-fruit"></a>
Fruits are small, marble-to-golf-ball sized (`~27.2 g`, `3.8 cm` wide × `3.4 cm` high), oblate, thin-skinned (`1.9 mm` slightly pebbly rind), lightly seeded (`~9.1` seeds), and notably juicy (`34.4%` juice) with biting **`~5%` citric acid**.[^ucr-sudachi] Unpicked fruit cling persistently into winter as dry mummies rather than dropping cleanly.[^ucr-sudachi]

<a id="harvest-green-before-yellowing"></a>
Unlike yuzu (valued both green and November yellow), **sudachi is harvested exclusively immature and green**—between mid-August and early October outdoors in Tokushima, or late August/September ahead of Riverside's September color break—because turning yellow destroys its prized sharp green aroma and degrades juice quality.[^kitagawa-1982-sudachi][^ucr-sudachi]

<a id="cured-ldpe-cold-storage"></a>
Because that field window lasts under two months, Japanese postharvest research relies on a strict **2–4 day ambient pre-curing step (`~3.6–7.1%` weight loss)** followed by **`0.02–0.03 mm` LDPE film sealing at `1–2 °C`**, preserving vivid green color and aroma for **`4–6 months`**—whereas uncured fruit or thicker `0.06–0.08 mm` bags develop CO2-driven brown rind injury and rot.[^kitagawa-1982-sudachi]

<a id="certified-grafted-establishment"></a>
Although sudachi seed is polyembryonic, growers plant **certified grafted nursery trees** on cold-hardy trifoliate or citrange rootstocks to avoid citrus's lengthy thorny seedling juvenility and block Asian citrus psyllid / **Huanglongbing (HLB)** movement.[^omura-2016][^uga-b804][^uf-hlb]

<a id="essential-oil-phototoxicity-gap"></a>
Because whole wedges and grated green zest contact hot fish, vinegars, and hands, scrub field-harvested rinds clean of waxy surface residues and treat concentrated cold-pressed citrus peel oils with general phototoxicity/irritation caution until cultivar-specific furocoumarin assays are verified.[^citrus-eo-safety]

## Quick reference

Seed-packet-style summary linking directly to establishment, green-harvest/storage, and research documents inside this reference bundle.

| Field | Guidance |
| --- | --- |
| **Material** | Certified pathogen-free grafted tree on `Carrizo`/`C-35` citrange, `US-812`/`US-942`, or *Poncirus trifoliata* ('Rubidoux', 'Rich 16-6', or dwarf 'Flying Dragon' for pots/tight spaces). Polyembryonic seed grows clonal plants slowly and thorily ([establish sudachi](../procedures/establish-sudachi.md#certified-stock-selection)). |
| **Site, Soil & pH** | Full sun (`>=6–8 h/day`), wind-sheltered frost-draining slope (avoiding cold air basins), and well-drained mineral soil at **`pH 6.0–7.0`** or peat-free gritty citrus container mix. Note: *C. × sudachi*-specific lethal freeze limits remain an experimental gap relative to yuzu (`-8` to `-10 °C`) ([site and drainage](../procedures/establish-sudachi.md#site-soil-drainage)). |
| **Planting & Spacing** | Spring plant after hard freeze risk passes; space compact grafted trees **`6–10 ft`** (`8–12 ft` on standard rootstock). Set crown lateral roots **level with soil**, graft union well above grade, and keep a **`12 in` mulch- and weed-free ring** around trunk ([planting depth & spacing](../procedures/establish-sudachi.md#planting-depth-spacing)). |
| **Care, Pruning & Thorny Wood** | Dense canopy + **`5 mm` axillary spines** require leather gloves and eye protection. Thin rubbing interior twigs after spring set with **`1:9` bleach-sanitized** shears to aid air movement and thorny hand-picking; snap off trifoliate rootstock suckers below the union; stop fertilizer **Aug 1–Feb 15** outdoors ([thorny canopy & suckers](../procedures/establish-sudachi.md#pruning-thorny-wood)). |
| **Diagnostics / Investigate** | **Asymmetrical blotchy leaf mottle / corked veins / lopsided aborted-seed fruit** -> suspect **HLB**, contact Extension (contrast *symmetrical* zinc/iron deficiency). **Unpicked clinging dry winter fruit ("mummies")** -> normal persistent habit on sudachi if unharvested, not necessarily pathology, though mummies should be pruned off cleanly before spring. **Soft sloughing feeder-root cortex** -> *Phytophthora* root rot ([diagnostics & recovery](../procedures/establish-sudachi.md#freeze-check-diagnostics)). |
| **Harvest & Postharvest** | **Green-only culinary window:** Mid-August to early October outdoors (before Sept color break). Clip flush green `~20–35 g` fruit (`~3.4–3.8 cm` wide) cleanly—do not wait for yellow color. Store surplus **after `2–4 days` ambient curing (`~3.6–7.1%` weight loss)** sealed in **`0.02–0.03 mm` LDPE bags at `1–2 °C`** for `4–6 months` ([green harvest & MA storage](../procedures/harvest-sudachi.md#green-only-harvest)). |
| **Safety & Quarantine** | Wash waxy green peels before halving/zesting (`citrus-eo-safety` residue note); guard hands/eyes against `5 mm` spines inside dense foliage; obey HLB/canker quarantine rules prohibiting scion/fruit movement; treat cold-pressed peel oil as potentially phototoxic until assayed ([wash & spine precautions](../procedures/harvest-sudachi.md#clipping-thorny-fruit)). |
| **Sources & Research Gaps** | Supported by UCR CRC 3471, USDA GRIN, Shimizu et al. (2016), Kitagawa et al. (1982), Noma et al. (2009), Omura & Shimada (2016), UGA Bulletins 804/1589, UF/IFAS, UC IPM, and RHS. Gaps: direct *C. × sudachi* freeze-threshold assays, Tokushima leaf-to-fruit thinning counts, and sudachi peel-oil furocoumarin quantification ([sudachi research summary](../sources/sudachi-research.md)). |

Full workflows: [establish and maintain sudachi](../procedures/establish-sudachi.md), [harvest and store green sudachi](../procedures/harvest-sudachi.md), and [research provenance](../sources/sudachi-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Experimentally measured dormant & spring-flush freeze thresholds (`°C`/`°F`) specifically for *Citrus × sudachi* scions | Determining outdoor Zone 8a/8b winter survival margins relative to yuzu (`-10 °C`) | Locate Japanese prefectural/NARO cold-hardiness chamber or Tokushima orchard freeze-injury trials for sudachi. |
| Cultivar-level optimal picking-index Brix/citric-acid/chlorophyll threshold comparing August vs September harvests | Optimizing harvest timing for peak juice yield (`~34%+`) without triggering yellowing | Inspect Tokushima Agricultural Research Institute or J-STAGE studies tracking August–October sudachi juice & volatile curves. |
| Direct linear furocoumarin (e.g., bergapten/oxypeucedanin) quantification in sudachi cold-pressed peel oil | Assessing topical photosensitivity risk during commercial zesting or cold-pressed oil extraction | Obtain validated HPLC/MS coumarin and furocoumarin profiles for *C. × sudachi* flavedo. |

[^ucr-sudachi]: [UCR Givaudan Citrus Variety Collection — Sudachi CRC 3471](https://citrusvariety.ucr.edu/crc3471)
[^grin-sudachi]: [USDA-ARS GRIN-Global — Citrus × sudachi hort. ex Shirai](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314333)
[^shimizu-2016]: [Shimizu et al. (2016) — Hybrid Origins of Citrus Varieties (PMC5130255)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/)
[^kitagawa-1982-sudachi]: [Kitagawa, Kawada, & Tarutani (1982) — Effect of Temperature and Packaging on the Quality of Sudachi](https://www.jstage.jst.go.jp/article/jjshs1925/51/3/51_3_350/_pdf)
[^omura-2016]: [Omura & Shimada (2016) — Citrus breeding, genetics and genomics in Japan (PMC4780800)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
