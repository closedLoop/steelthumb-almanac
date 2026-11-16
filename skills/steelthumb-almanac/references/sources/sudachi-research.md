---
type: Source
title: Sudachi Research Summary
description: Synthesized genomic, UCR germplasm evaluation, green-only harvest timing, and postharvest LDPE cold-storage evidence supporting Citrus × sudachi documents.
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
- id: noma-2009-sudachi
  title: Postharvest Ethanol Treatment of Sudachi — Noma, Suzuki, Terai, & Yamauchi (2009)
  resource: https://www.jstage.jst.go.jp/article/jafps/35/4/35_187/_pdf
- id: omura-2016
  title: Citrus breeding, genetics and genomics in Japan — Omura & Shimada (2016)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/
- id: lanphi-2008-yuzu
  title: Characteristic Aroma Composition Profile of Mature Stage Citrus junos (Yuzu) Peel Oil from Different Origins — Lan Phi & Sawamura (2008)
  resource: https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf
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
  - id: synthesis-hybrid-classification
    kind: descriptive
    statement: 'Botanical treatments split between classical ichandarin placement (C. ichangensis × C. reticulata) at UCR and GRIN / Shimizu DNA evidence linking sudachi to C. × junos / pummelo ancestry with the Koji C18 cytoplasmic type.'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Parentage/origins
    - source_id: grin-sudachi
      relation: supports
      locator: Taxon Citrus × sudachi
    - source_id: shimizu-2016
      relation: supports
      locator: Cluster III and Table 12 (cytotype C18)
  - id: synthesis-yuzu-contrast
    kind: descriptive
    statement: 'Compared directly at UCR Riverside on identical Carrizo/C-35 rootstocks, sudachi makes a smaller (~8 ft) tree, thinner rind (1.9 mm), higher juice share (34.4%), higher acidity (~5%), fewer seeds (9.1), and higher peel oil Mon/Ses ratio (~22) than yuzu (~14 ft, 3.9 mm, 18% juice, 4.5% acid, 27.7 seeds, Mon/Ses 14.9).'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes and observations (2003–2007 CVC summary)
    - source_id: lanphi-2008-yuzu
      relation: supports
      locator: Results and Discussion (sudachi Mon/Ses = 22 vs yuzu 14.9)
  - id: synthesis-degreening-storage
    kind: descriptive
    statement: 'Sudachi cannot use late winter tree-hanging like yuzu because yellow color break strips its culinary fragrance; preserving green marketability requires 2–4 day ambient curing (3.6–7.1% weight loss) plus sealed 0.02–0.03 mm LDPE at 1–2 °C.'
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Abstract, Results, and Summary (pp. 350–357)
    - source_id: noma-2009-sudachi
      relation: supports
      locator: Abstract (20 °C ethanol degreening retardation vs browning)
---

# Sudachi Research Summary

Source synthesis supporting [the sudachi crop profile](../crops/sudachi.md), [establishment procedure](../procedures/establish-sudachi.md), and [harvest/storage procedure](../procedures/harvest-sudachi.md).

## Taxonomy and genetic divergence

<a id="synthesis-hybrid-classification"></a>
Historical citrus treatments (Tanaka; UCR CRC 3471) describe sudachi (*Citrus × sudachi* hort. ex Shirai) as a Tokushima chance seedling combining *Citrus ichangensis* and *C. reticulata*.[^ucr-sudachi] More recent germplasm and DNA evidence complicates a simple `F1` narrative: USDA-ARS GRIN lists parentage involving *Citrus × junos* × *C. maxima*,[^grin-sudachi] while Shimizu et al. (2016) found sudachi groups in nuclear `Cluster III` (mandarin/*ichandarin* hybrids alongside *kabosu* and *kizu*) and shares the `C18` ("Koji") organelle cytotype with *C. leiocarpa* and *girimikan* rather than yuzu's `C09`.[^shimizu-2016] Both views separate sudachi completely from *Citrus medica* (true citron).[^shimizu-2016]

## Horticultural comparison against Yuzu

<a id="synthesis-yuzu-contrast"></a>
Direct multi-year evaluations at UCR Riverside on `Carrizo` and `C-35` citrange establish clear operational distinctions from yuzu:[^ucr-sudachi]
- **Canopy & resistance:** Sudachi stayed **`~8 ft` tall at 26 years** with dense branching and `5 mm` axillary spines, displaying good field resistance to citrus canker, gummosis, and citrus root borer (W. P. Bitters 1963), whereas UCR yuzu grew to `~14 ft`.[^ucr-sudachi]
- **Fruit composition:** Across 2003–2007 September–October Riverside samples, sudachi averaged `27.2 g`, `3.8 × 3.4 cm`, `1.9 mm` rind, `9.1` seeds, `34.4%` juice, and `~5%` citric acid (individual picks `2.9–8.9%`), yielding nearly double yuzu's early juice proportion.[^ucr-sudachi] Lan Phi & Sawamura (2008) note sudachi's cold-pressed peel oil monoterpene-to-sesquiterpene ratio (`22`) sits above yuzu (`14.9`) and far below kabosu (`149`).[^lanphi-2008-yuzu]
- **Extension alignment:** UGA Bulletins 804/1589, UF/IFAS HLB guidance, RHS container management, Omura & Shimada (2016) breeding/juvenility notes, and UCR propagation sanitation (`1:9` bleach, seedling thorniness) supply certified rootstock/establishment practices.[^uga-b804][^uga-b1589][^uf-hlb][^rhs-citrus][^omura-2016][^ucr-prop]

## Green-only harvest physiology and LDPE cold storage

<a id="synthesis-degreening-storage"></a>
Kitagawa, Kawada, & Tarutani (1982) established the classic Japanese storage protocol explaining sudachi's strict green-only harvest: outdoor harvest spans `<2 months` (mid-August to early October) because yellowing eliminates characteristic green flavor and drops juice quality.[^kitagawa-1982-sudachi] UCR records confirm Sept 1–3rd week color break and note unharvested fruit never drop cleanly, drying into winter mummies on the branch.[^ucr-sudachi] Long green storage (`4–6 months`) depends on **curing `2–4 days` at `23–28 °C` (`3.6–7.1%` weight loss)** followed by **sealed `0.02–0.03 mm` LDPE at `1–2 °C`**, whereas `0.06–0.08 mm` film causes CO2 sunken rind injury and `5–15 °C` or perforated bags yellow rapidly.[^kitagawa-1982-sudachi] Noma et al. (2009) tested `20 °C` perforated-bag ethanol-vapor pads (`1` level slowed chlorophyll loss without shifting TSS/TA/ascorbate, while `3–6` caused peel browning).[^noma-2009-sudachi] General cold-pressed citrus essential-oil review `citrus-eo-safety` underpins peel-residue washing and phototoxicity caution.[^citrus-eo-safety]

## Remaining knowledge gaps

- Cultivar-specific dormant and spring freeze-injury thresholds (`°C`/`°F`) verified specifically for *C. × sudachi* (currently bridged conservatively from yuzu/UGA cold-hardy citrus ranges).
- Longitudinal volatile and titratable-acid curves comparing mid-August vs late-September Tokushima picks to pinpoint optimal harvest start vs green storage longevity.
- Direct HPLC/MS linear furocoumarin assays specifically measuring cold-pressed *C. × sudachi* peel oil.

[^ucr-sudachi]: [UCR Givaudan Citrus Variety Collection — Sudachi CRC 3471](https://citrusvariety.ucr.edu/crc3471)
[^grin-sudachi]: [USDA-ARS GRIN-Global — Citrus × sudachi hort. ex Shirai](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314333)
[^shimizu-2016]: [Shimizu et al. (2016) — Hybrid Origins of Citrus Varieties (PMC5130255)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130255/)
[^kitagawa-1982-sudachi]: [Kitagawa, Kawada, & Tarutani (1982) — Effect of Temperature and Packaging on the Quality of Sudachi](https://www.jstage.jst.go.jp/article/jjshs1925/51/3/51_3_350/_pdf)
[^noma-2009-sudachi]: [Noma et al. (2009) — Postharvest Ethanol Treatment of Sudachi](https://www.jstage.jst.go.jp/article/jafps/35/4/35_187/_pdf)
[^omura-2016]: [Omura & Shimada (2016) — Citrus breeding, genetics and genomics in Japan (PMC4780800)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4780800/)
[^lanphi-2008-yuzu]: [Lan Phi & Sawamura (2008) — Mature Yuzu Peel Oil Composition, Food Sci. Technol. Res. 14(4):359–366](https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^uga-b1589]: [UGA Cooperative Extension Bulletin 1589 — Freeze Injury and Protection Practices in Georgia Citrus](https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^rhs-citrus]: [RHS — Citrus: Grow Your Own](https://www.rhs.org.uk/fruit/citrus/grow-your-own)
[^ucr-prop]: [O. J. Bier, UCR — Citrus Propagation](https://mg.ucr.edu/Citrus_Propagation.pdf)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
