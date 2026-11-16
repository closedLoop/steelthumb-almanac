---
type: Source
title: Yuzu Research Summary
description: Synthesized botanical, freeze-physiology, horticultural extension, and essential-oil literature supporting yuzu (Citrus × junos) cultivation and harvest guidance.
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
- id: kon-1987-yuzu
  title: Seasonal Changes in Color and Carotenoid Composition of Yuzu (Citrus junos Tanaka) and Lisbon Lemon Peel — Kon & Shimba (1987)
  resource: https://www.jstage.jst.go.jp/article/nskkk1962/34/1/34_1_28/_pdf
- id: jircas-rootstocks
  title: Rootstocks for Citrus in Japan — Takahara / JARQ (1986)
  resource: https://www.jircas.go.jp/sites/default/files/publication/jarq/20-4-253-259_0.pdf
- id: citrus-aroma-2026
  title: Integrated metabolomic and transcriptomic analyses reveal aroma diversity and its regulatory networks in aromatic acidic citrus (PMC12963248)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12963248/
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uga-b1589
  title: Freeze Injury and Protection Practices in Georgia Citrus (Bulletin 1589) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/
- id: uf-hlb
  title: Citrus Greening FAQ — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
- id: rhs-citrus
  title: Citrus Grow Your Own — Royal Horticultural Society
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucr-prop
  title: Citrus Propagation — UCR Citrus Variety Collection (O. J. Bier)
  resource: https://mg.ucr.edu/Citrus_Propagation.pdf
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-taxonomy-lineage
    kind: descriptive
    statement: 'Molecular SSR/organelle typing places yuzu (cytotype C09) with Citrus ichangensis and identifies yuzu as a progenitor of hanayu, jabara, kabosu, kizu, and mochiyu.'
    evidence:
    - source_id: shimizu-2016
      relation: supports
      locator: Cytoplasmic genotyping and Fig 8 genealogy
    - source_id: grin-yuzu
      relation: supports
      locator: Hybrid formula C. ichangensis × C. reticulata
  - id: synthesis-cold-tolerance-variance
    kind: descriptive
    statement: 'Reported yuzu freeze limits diverge between -8 °C to -10 °C in field-injured Korean orchards and -12.2 °C (10 °F) in historical Gansu/USDA zone notes depending on tree age, dormancy stage, wind/drought stress, and local adaptation.'
    evidence:
    - source_id: kim-2019-yuzu
      relation: supports
      locator: pp. 72 and 75 freeze limit discussion
    - source_id: ucr-yuzu
      relation: supports
      locator: F. N. Meyer 1914/1918 China notes
  - id: synthesis-rootstock-resistance
    kind: descriptive
    statement: 'Yuzu rootstock showed resistance to foot rot (Phytophthora) in historical rejuvenation trials and intermediate vigor relative to Flying Dragon (dwarf) and Shiikuwasha (vigorous) in Japanese CTV/scab rootstock comparisons.'
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: The Citrus Industry Vol. 1 (Nagai & Takahashi 1928 note)
    - source_id: jircas-rootstocks
      relation: supports
      locator: Otani Iyo rootstock comparison, Table 6 & 7 (pp. 258–259)
  - id: synthesis-aroma-uniqueness
    kind: descriptive
    statement: 'Comparative VOC profiling across seven yuzu cultivars and aromatic acid citrus highlights extremely potent trace odorants such as 1-p-menthen-8-thiol (odor threshold 0.000034 ng/L) alongside sesquiterpene-rich flavedo oil profiles.'
    evidence:
    - source_id: citrus-aroma-2026
      relation: supports
      locator: Abstract and Introduction
    - source_id: lanphi-2008-yuzu
      relation: supports
      locator: Results and Discussion (Mon/Ses ratio 14.9)
---

# Yuzu Research Summary

Source synthesis supporting [the yuzu crop profile](../crops/yuzu.md), [establishment procedure](../procedures/establish-yuzu.md), and [harvest procedure](../procedures/harvest-yuzu.md).

## Taxonomy and genetic context

<a id="synthesis-taxonomy-lineage"></a>
Botanical and DNA-marker studies treat yuzu (*Citrus × junos* Sieb. ex Tanaka) as an *ichandarin* hybrid of *Citrus ichangensis* (*C. cavaleriei*) and sour mandarin (*C. reticulata* var. *austera*) that arose in upper Yangtze China and entered Japan during the Tang era.[^grin-yuzu][^ucr-yuzu] Shimizu et al. (2016) confirmed yuzu's close nuclear affinity to *C. ichangensis*, assigned it cytotype `C09` (shared with *hanayu* and *Kourai tachibana*), and inferred yuzu as a parent (`yuzu × kunenbo-A` or `yuzu × tachibana-A`) of *kabosu*, *jabara*, *kizu*, *mochiyu*, and *henka mikan*.[^shimizu-2016] Omura & Shimada (2016) report Japanese yuzu production area at `2,216 ha` (2014 MAFF statistics) and document long citrus seedling juvenility (`>10 years` in breeding populations) shortened operationally by grafting onto *Poncirus trifoliata*.[^omura-2016]

## Cold hardiness and environmental limits

<a id="synthesis-cold-tolerance-variance"></a>
Published freeze thresholds reflect biological nuance rather than conflict:[^kim-2019-yuzu]
- **Korean agrometeorological threshold:** In Goheung orchards (2018 epidemic averaging `43.6%` dieback incidence and `56.6%` mortality among affected trees), Kim, Koh, & Kim (2019) cite domestic freeze-damage thresholds of `-8 °C` for young yuzu trees and `-10 °C` for mature dormant trees, documenting major orchard damage when winter minima fell to `-11.5 °C` and `-12.6 °C` (`7 days < -10 °C`) and again after warm mid-March/early-April (`13 °C` min) de-acclimation followed by sudden `~0 °C` drops.[^kim-2019-yuzu]
- **Historical Gansu/USDA Zone 8a baseline:** Meyer's 1914/1918 collection notes and USDA Plant Hardiness zone assignments (`8a` minimum `-12.2 °C / 10 °F`) describe extreme mature-tree survival limits, whereas `8b` (`> -9.4 °C`) defines safer economic orchard zones in Korea, especially when winter drought and northwest winds elevate desiccation stress.[^ucr-yuzu][^kim-2019-yuzu]
- **Southeastern US extension synthesis:** UGA Bulletins 804 and 1589 establish autumn nitrogen cutoff (`Aug 1–Feb 15`), `pH 6.0–7.0`, cold-air slope drainage, graft-union microsprinklers (`>=10 gal/h/tree`), and waiting until spring growth to prune freeze dieback.[^uga-b804][^uga-b1589]

## Rootstocks, propagation, and horticultural notes

<a id="synthesis-rootstock-resistance"></a>
UCR Riverside maintains CRC 1216 on `Carrizo` and `C-35` citrange (`~14 ft` at 26 years, `5 mm` axillary spines, zero observed incompatibility).[^ucr-yuzu] Historically in Japan, yuzu was used as a foot-rot-resistant (*Phytophthora*-resistant) rootstock before *Poncirus trifoliata* became dominant because trifoliate supplies abundant worthless-fruit seed;[^ucr-yuzu] JIRCAS rootstock trials on 'Otani Iyo' measured yuzu rootstock at intermediate trunk vigor/yield with thickish rind compared to dwarfing `Hiryo` (*Flying Dragon*).[^jircas-rootstocks] UCR propagation guidance emphasizes polyembryonic seed trueness alongside **extreme seedling thorniness and long non-fruiting juvenility**, `1:9` bleach knife sanitation, and container culture practices echoed by RHS.[^ucr-prop][^rhs-citrus] UF/IFAS and UC IPM provide HLB blotchy-mottle diagnostics, *Phytophthora* crown care (`12 in` mulch clearance), and leafminer restraint.[^uf-hlb][^uga-b804]

## Fruit maturation, peel aroma, and safety

<a id="synthesis-aroma-uniqueness"></a>
Kon & Shimba (1987) tracked Shizuoka yuzu fruit development from September (`51 g`, high chlorophyll) through early October (`75 g`, green) to full yellow on November 9 and late-November peak weight (`124–128 g`), demonstrating a steep post-chlorophyll rise in peel carotenoids distinct from 'Lisbon' lemon.[^kon-1987-yuzu] Lan Phi & Sawamura (2008) quantified November cold-pressed peel oils (`0.18–0.27%` yield, `55.9–64.8%` d-limonene, `Mon/Ses` ratio `12.3–19.4`), while `citrus-aroma-2026` identified potent aroma-active trace VOCs such as `1-p-menthen-8-thiol` (`0.000034 ng/L` threshold) across seven Chinese and Japanese yuzu cultivars.[^lanphi-2008-yuzu][^citrus-aroma-2026] Safety review `citrus-eo-safety` highlights pesticide retention in waxy citrus flavedo and general furocoumarin phototoxicity concerns across cold-pressed citrus oils while noting a gap in cultivar-specific furocoumarin dosing tables for *C. junos*.[^citrus-eo-safety]

## Remaining knowledge gaps

- Controlled multi-year side-by-side bearing-age counts for own-root polyembryonic *C. × junos* seedlings vs *Poncirus*/citrange grafts.
- Quantitative essential-oil and green-aldehyde shifts comparing early green *aoyuzu* (Aug–Sept) vs November mature yuzu from the same orchard block, plus validated food-safety acidity/salt targets for traditional grated yuzu-chile condiments.
- Quantitative postharvest cold-storage temperature/packaging trials specifically for fresh green vs yellow yuzu (analogous to Kitagawa et al. 1982 on sudachi).
- Direct HPLC/MS linear furocoumarin (e.g., bergapten/oxypeucedanin) measurements in cold-pressed *C. × junos* flavedo oil.

[^ucr-yuzu]: [UCR Givaudan Citrus Variety Collection — Yuzu CRC 1216](https://citrusvariety.ucr.edu/crc1216)
[^grin-yuzu]: [USDA-ARS GRIN-Global — Citrus × junos Siebold ex Yu. Tanaka](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10725)
[^shimizu-2016]: [Shimizu et al. (2016) — Hybrid Origins of Citrus Varieties (PMC5130255)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/)
[^kim-2019-yuzu]: [Kim, Koh, & Kim (2019) — Freeze Damage Occurrence of Yuzu Trees in Goheung, Res. Plant Dis. 25(2):71–78](https://www.online-rpd.org/upload/pdf/RPD-2019-25-2-71.pdf)
[^omura-2016]: [Omura & Shimada (2016) — Citrus breeding, genetics and genomics in Japan (PMC4780800)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/)
[^lanphi-2008-yuzu]: [Lan Phi & Sawamura (2008) — Mature Yuzu Peel Oil Composition, Food Sci. Technol. Res. 14(4):359–366](https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf)
[^kon-1987-yuzu]: [Kon & Shimba (1987) — Seasonal Changes in Color and Carotenoid Composition of Yuzu Peel](https://www.jstage.jst.go.jp/article/nskkk1962/34/1/34_1_28/_pdf)
[^jircas-rootstocks]: [Takahara (1986) — Rootstocks for Citrus in Japan, JARQ 20(4):253–259](https://www.jircas.go.jp/sites/default/files/publication/jarq/20-4-253-259_0.pdf)
[^citrus-aroma-2026]: [Integrated metabolomic and transcriptomic analyses in aromatic acidic citrus (PMC12963248)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12963248/)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uga-b1589]: [UGA Cooperative Extension Bulletin 1589 — Freeze Injury and Protection Practices in Georgia Citrus](https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
