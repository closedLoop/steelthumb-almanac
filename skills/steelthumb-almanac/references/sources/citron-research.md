---
type: Source
title: Citron Research Summary
description: Synthesized botanical, UCR cultivar, frost-tender horticultural, pest/mite, candying, and phytochemical evidence supporting Citrus medica documents.
status: draft
sources:
- id: morton-citron
  title: Citron (Citrus medica L.) — J. Morton (1987), Fruits of Warm Climates, Purdue NewCROP
  resource: https://hort.purdue.edu/newcrop/morton/citron.html
- id: grin-citron
  title: Taxon Citrus medica L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10745
- id: grin-sarcodactylis
  title: Accession PI 539445 (Buddha’s Hand, C. medica var. sarcodactylis) — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1434381
- id: ucr-diamante
  title: Diamante citron, CRC 3523 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3523
- id: ucr-corsican
  title: Corsican citron, CRC 1795 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc1795
- id: ucr-buddhas-hand
  title: Buddha’s Hand citron (C. medica var. sarcodactylis), CRC 3768 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3768
- id: ucr-etrog
  title: Etrog citron, CRC 3891 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3891
- id: shimizu-2016
  title: Hybrid Origins of Citrus Varieties Inferred from DNA Marker Analysis of Nuclear and Organelle Genomes — Shimizu et al. (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: umn-indoor
  title: Growing citrus indoors — University of Minnesota Extension (D. L. Brown, 2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
- id: rhs-citrus
  title: Citrus Grow Your Own — Royal Horticultural Society
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: mu-buddha
  title: Buddha’s Hand Citron — A Truly Extraordinary Fruit — University of Missouri IPM (Warmund, 2013/2015)
  resource: https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/
- id: ucipm-bud-mite
  title: Citrus Bud Mite — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/
- id: ucipm-gummosis
  title: Citrus Phytophthora Gummosis — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
- id: ucipm-leafminer
  title: Citrus Leafminer — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/
- id: uf-hlb
  title: Citrus Greening FAQ — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
- id: ucr-prop
  title: Citrus Propagation — UCR Citrus Variety Collection (O. J. Bier)
  resource: https://mg.ucr.edu/Citrus_Propagation.pdf
- id: nakahigashi-2025
  title: Citrus Peels in Health Foods — A Case Study of Pulp-Free Japanese-Grown Bushukan (Citrus medica var. sarcodactylis)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13118188/
- id: etrog-review
  title: Etrog Citron (Citrus medica) as a Novel Source of Antimicrobial Agents (PMC12196015)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196015/
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-ancestral-phylogeny
    kind: descriptive
    statement: 'Citron (Citrus medica) forms one of the three primary ancestral Citrus taxa alongside C. reticulata and C. maxima, encompassing at least 47 genetic morphotypes spanning acid purple-flushed and non-acid white-blossom forms.'
    evidence:
    - source_id: shimizu-2016
      relation: supports
      locator: Introduction and Factorial Analysis (three basic taxa)
    - source_id: grin-citron
      relation: supports
      locator: Taxon Citrus medica L.
    - source_id: etrog-review
      relation: supports
      locator: Section 1 Introduction (47 morphotypes)
    - source_id: morton-citron
      relation: supports
      locator: Varieties (acid vs non-acid groups)
  - id: synthesis-cultivar-diversity
    kind: descriptive
    statement: 'UCR Variety Collection vouchers document distinct morphotypes within C. medica: Diamante (CRC 3523, thick smooth acid rind), Corsican (CRC 1795, sweet acidless), Buddha’s Hand (CRC 3768 / PI 539445, seedless/pulp-free solid beta-ionone albedo), and Etrog (CRC 3891, Sukkot ritual morphotype complex).'
    evidence:
    - source_id: ucr-diamante
      relation: supports
      locator: Notes and observations
    - source_id: ucr-corsican
      relation: supports
      locator: Notes (sweet/acidless flesh)
    - source_id: ucr-buddhas-hand
      relation: supports
      locator: Description and use
    - source_id: grin-sarcodactylis
      relation: supports
      locator: Accession PI 539445
    - source_id: ucr-etrog
      relation: supports
      locator: Taxonomy, nomenclature and orthography
  - id: synthesis-frost-and-culture
    kind: descriptive
    statement: 'Unlike ichandarin hybrids, C. medica suffers severe freeze damage in the mid-to-high 20s °F (~-2 to -4 °C), enters dormancy late, reacts poorly to extreme heat/drought, overgrows some rootstocks, and benefits outdoors from low pruning, limb propping, and spine trimming.'
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Varieties (citrons/lemons/limes freeze limit)
    - source_id: morton-citron
      relation: supports
      locator: Climate, Propagation, and Culture
    - source_id: umn-indoor
      relation: supports
      locator: Selecting plants and indoor acclimation
    - source_id: rhs-citrus
      relation: supports
      locator: Overwintering
  - id: synthesis-peel-chemistry-and-safety
    kind: descriptive
    statement: 'Peel-specific chemistry varies widely inside Citrus: cold-pressed C. medica peel oil contains 0.2% oxypeucedanin (linear furocoumarin) and 2.5% citropten, while dried Japanese Bushukan contains only 75 mg/100 g hesperidin and <1 mg/100 g nobiletin.'
    evidence:
    - source_id: citrus-eo-safety
      relation: supports
      locator: Section 3.2 Table 2 and Safe Use
    - source_id: nakahigashi-2025
      relation: supports
      locator: Abstract and Results
    - source_id: mu-buddha
      relation: supports
      locator: Culinary non-bitter albedo and beta-ionone
---

# Citron Research Summary

Source synthesis supporting [the citron crop profile](../crops/citron.md), [establishment/overwintering procedure](../procedures/establish-citron.md), and [harvest/candying procedure](../procedures/harvest-citron.md).

## Taxonomy and ancestral standing

<a id="synthesis-ancestral-phylogeny"></a>
Botanical and genomic consensus treats *Citrus medica* L. as one of the **three foundational primary species** of cultivated *Citrus* (alongside *C. reticulata* and *C. maxima*).[^grin-citron][^shimizu-2016] Molecular surveys record at least `47` genetic morphotypes across its historical Mediterranean, Israeli, Yemeni, Indian, Chinese, and Japanese cultivation centers, while Morton (1987) divides horticultural cultivars cleanly into **acid types with purple-flushed shoots/buds** (`Diamante`, `Etrog`, `Buddha's Hand`) and **non-acid types lacking purple tinting** (`Corsican`).[^etrog-review][^morton-citron]

## Cultivar vouchers and propagation divergence

<a id="synthesis-cultivar-diversity"></a>
UCR Citrus Variety Collection vouchers (`CRC 3523`, `1795`, `3768`, `3891`) and GRIN accession `PI 539445` verify crucial operational differences within *C. medica*:[^ucr-diamante][^ucr-corsican][^ucr-buddhas-hand][^ucr-etrog][^grin-sarcodactylis]
- **`Diamante` (CRC 3523):** Principal Italian commercial brining/candying citron; thick fleshy rind, acid flesh, purple-tinted new shoots.[^ucr-diamante]
- **`Corsican` (CRC 1795):** Rough/bumpy thick rind, crisp sweet acidless flesh, pure white buds/flowers.[^ucr-corsican]
- **`Buddha’s Hand` (*var. sarcodactylis*, CRC 3768 / PI 539445):** Split fingered carpels (`6–12 in`), **zero juicy pulp or seeds**, non-bitter edible albedo scented with `beta`-ionone (`violets`/`osmanthus`), and tricky hand-cleaned postharvest handling due to crevice molding.[^ucr-buddhas-hand][^grin-sarcodactylis][^mu-buddha]
- **`Etrog` (CRC 3891):** Paraphyletic/polyphyletic ritual group requiring **strictly un-grafted seed/cutting trees descended from never-grafted lineage** for kosher Sukkot harvest (`late July–Oct`), contrasting sharply with standard CCPP budwood or grafted rootstocks (`C. macrophylla`, `Yuma Ponderosa lemon`, `citremon`) used for culinary trees.[^ucr-etrog]

## Cold sensitivity, rootstocks, and pest realities

<a id="synthesis-frost-and-culture"></a>
Unlike hardy *C. ichangensis* hybrids, *C. medica* enters winter dormancy late, sustains severe freeze kill in the mid-to-high 20s °F (`~-2` to `-4 °C`), and dislikes extreme dry heat.[^uga-b804][^morton-citron] Container culture outdoors in summer with shaded spring/autumn transitions (`~1 week`) and indoor winter shelter (`~65 °F` days or `10–13 °C` conservatory) enables non-tropical fruiting (`umn-indoor` notes shaking flowers indoors to pollinate).[^umn-indoor][^rhs-citrus] Field management requires **deep-planted 2–4-yr cuttings or compatible rootstocks** (avoiding gummosis-prone rough lemon; managing scion overgrowth), **low pruning, heavy branch propping, and trimming large stout spines** to avoid wind scarring, `1:9` bleach blade sanitation, *Phytophthora* crown clearance (`12 in`), leafminer flush restraint, HLB asymmetrical-mottle vigilance, and `20×` lens **citrus bud mite** monitoring.[^morton-citron][^ucr-prop][^uga-b804][^ucipm-gummosis][^ucipm-leafminer][^uf-hlb][^ucipm-bud-mite]

## Harvest processing, flavonoids, and safety

<a id="synthesis-peel-chemistry-and-safety"></a>
Morton (1987) details dual harvest tracks: firm green-mature **`5–6 × 3–4 in`** fruits picked ~3 months post-set for **`~40-day` biweekly brine fermentation** (or **`30 s` `170 °F`** fresh-cube blanching) before sugar-syrup candying, vs **`~5 oz`** hemp-wrapped early autumn *Etrog* picks and `Nov–Jan` yellow zest/Buddha’s Hand harvests—warning never to leave fruits hanging across years lest limbs snap.[^morton-citron][^ucr-etrog][^ucr-buddhas-hand] Phytochemical checks reinforce safety and label accuracy: cold-pressed *C. medica* peel oil contains **`0.2%` oxypeucedanin and `2.5%` citropten** (phototoxicity/coumarin risk alongside pesticide retention in waxy peel), while Japanese-grown *Bushukan* carries low hesperidin (`75 mg/100 g`) and undetectable `<1 mg/100 g` nobiletin relative to satsuma peel.[^citrus-eo-safety][^nakahigashi-2025]

## Remaining knowledge gaps

- Verified salt percentage (`% NaCl`) and home-preservation acid/water-activity safety endpoints for 40-day brine citron fermentation.
- Side-by-side cultivar freeze thresholds within *C. medica* (`Diamante`, `Corsican`, `Etrog`, `Buddha’s Hand`) and quantified indoor pollination fruit-set yields.
- Citron-specific NPK and micronutrient soil targets compared against lemon and sweet orange standards.

[^morton-citron]: [Morton (1987) — Citron (Citrus medica L.), Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/citron.html)
[^grin-citron]: [USDA-ARS GRIN-Global — Taxon Citrus medica L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10745)
[^grin-sarcodactylis]: [USDA-ARS GRIN-Global — PI 539445 Buddha’s Hand](https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1434381)
[^ucr-diamante]: [UCR Givaudan Citrus Variety Collection — Diamante citron CRC 3523](https://citrusvariety.ucr.edu/crc3523)
[^ucr-corsican]: [UCR Givaudan Citrus Variety Collection — Corsican citron CRC 1795](https://citrusvariety.ucr.edu/crc1795)
[^ucr-buddhas-hand]: [UCR Givaudan Citrus Variety Collection — Buddha’s Hand citron CRC 3768](https://citrusvariety.ucr.edu/crc3768)
[^ucr-etrog]: [UCR Givaudan Citrus Variety Collection — Etrog citron CRC 3891](https://citrusvariety.ucr.edu/crc3891)
[^shimizu-2016]: [Shimizu et al. (2016) — Hybrid Origins of Citrus Varieties (PMC5130255)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^umn-indoor]: [University of Minnesota Extension — Growing citrus indoors](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^mu-buddha]: [University of Missouri IPM — Buddha’s Hand Citron](https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/)
[^ucipm-bud-mite]: [UC IPM Pest Management Guidelines — Citrus Bud Mite](https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/)
[^ucipm-gummosis]: [UC IPM Pest Management Guidelines — Citrus Phytophthora Gummosis](https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/)
[^ucipm-leafminer]: [UC IPM Pest Management Guidelines — Citrus Leafminer](https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)
[^nakahigashi-2025]: [Nakahigashi (2025/2026) — Bushukan Citrus Peels in Health Foods (PMC13118188)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13118188/)
[^etrog-review]: [Dahan et al. — Etrog Citron (Citrus medica) Antimicrobial Review (PMC12196015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196015/)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
