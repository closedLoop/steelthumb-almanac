---
type: Source
title: Tottori Swiss chard flow evidence
description: Source inspection and limits of transferring a container circulation experiment.
status: draft
sources:
- id: baiyin-chard-flow-2021
  title: Baiyin et al. (2021) — Effect of the Flow Rate on Plant Growth and Flow Visualization of Nutrient
    Solution in Hydroponics
  resource: https://www.mdpi.com/2311-7524/7/8/225
- id: baiyin-flow-supplement
  title: Baiyin et al. (2021) — supplementary archive, Supplymentary.pdf, Table S1
  resource: https://mdpi-res.com/horticulturae/horticulturae-07-00225/article_deploy/horticulturae-07-00225-s001.zip
- id: oat-house-manufacturer
  title: OAT Agrio — OAT House fertilizer series, manufacturer product tables; inspected 1 January 2027
  resource: https://www.oat-agrio.co.jp/product/oatハウス肥料シリーズ/
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# Tottori Swiss chard flow evidence

Inspected 2027-01-01. Original publisher HTML: methods 2.1–2.3, Figure 2 caption and rendered diagram/photo. Authors: Bateer Baiyin, Kotaro Tagawa, Mina Yamada, Xinyan Wang, Satoshi Yamada, Sadahiro Yamamoto and Yasuomi Ibaraki. Published 5 August 2021, Horticulturae 7(8), 225; DOI 10.3390/horticulturae7080225. The [methods guide](../guides/swiss-chard-tottori-flow.md) owns twelve claims.[^baiyin-chard-flow-2021]

The experiment has three container replicates per rate; within-container plants are averaged for analysis (section 2.3). Do not count the four plants as four independent hydraulic replicates. The figure shows a recirculating loop, not an NFT channel or fish system. No dimensions were inferred by scaling the photograph.

Follow-up inspection covered rendered PDF page 3 (Figures 1–2 and Table 1) and the supplementary Table S1. The publisher-linked main file was horticulturae-07-00225-v2.pdf, version query 1628505791. Its extracted text includes overlapping older layout text; the rendered page was used to verify labels and alignment. No fertilizer mixing recipe, statistical superiority or optimal flow was adopted. The text’s harvest interval is retained as reported, not converted to a universal maturity date. Climate observations have not been converted into environmental setpoints.

A separately discovered 2021 paper on nutrient flow and root morphology, indexed at PMC8465728, was blocked by browser verification. Do not merge its indoor/LED methods with this greenhouse experiment. Search snippets remain discovery only for that paper. No field report was created from either publication.

The method statements and limited outcome comparison are original summaries. External figures and publication retain their rights; no source image is distributed. Full operational replication and transfer to other cultivars, seasons or systems remain untested.

[^baiyin-chard-flow-2021]: [Baiyin et al. (2021) — Effect of the Flow Rate on Plant Growth and Flow Visualization of Nutrient Solution in Hydroponics](https://www.mdpi.com/2311-7524/7/8/225).


## Supplement inspection and arithmetic

The supplementary landing page failed browser access; the publisher CDN archive downloaded successfully. It contains five MP4 files and a one-page PDF named `Supplymentary.pdf`. Read and visually inspected that PDF; videos were listed but not viewed. The PDF supplies three rows per flow treatment, interpreted with the main methods’ container-replicate definition.[^baiyin-flow-supplement]

For the adopted contrast, whole-plant fresh-weight entries are 10.899, 11.088 and 10.944 g/plant at zero flow, and 12.890, 12.492 and 11.447 g/plant at 6 L/min. Arithmetic: average each group, then 100 × (mean at 6 / mean at 0 − 1), yielding about 11.837%. Rounding agrees with the paper’s 11.8%. No independent plant-level records or new significance test were used. Other columns and contrasts have not been audited for adoption.

Figure 1 plots solar irradiance and ambient air temperature; no graph-derived extrema or averages were adopted. Solar W/m² is not PPFD, air temperature is not nutrient temperature, and observations are not controller targets. The nutrient table uses mixed nutrient reporting bases; retain its headings and distinguish standard strength from applied dilutions. The manufacturer formulation reference and base product quantities are now inspected; historical product equivalence, low-EC supplementation, water chemistry and between-renewal corrections remain unresolved.

[^baiyin-flow-supplement]: [Baiyin et al. (2021) — supplementary archive, Supplymentary.pdf, Table S1](https://mdpi-res.com/horticulturae/horticulturae-07-00225/article_deploy/horticulturae-07-00225-s001.zip).


## Manufacturer reference follow-up

Read the legacy product URL cited as reference 16 and the current OAT Agrio product page. The legacy page was partly available through the browser; the current Japanese HTML supplied the inspected composition, standard formulation, concentration and stock tables and their notes. The manufacturer uses OAT; the paper prints OTA. Both are retained as source spellings rather than assuming separate products. No archived May 2021 page or experiment seed/fertilizer lot was verified.[^oat-house-manufacturer]

Compared the current A-column standard nutrient values to all eleven entries in the paper’s Table 1: the listed values and reporting bases match. This documentary match supports tracing the reference; it does not prove historical preparation or assay results. Product No. 2 lists elemental Ca with a CaO-equivalent footnote; do not interchange those bases. Current manufacturer notes about low-EC supplementation are absent from the experimental methods, which leaves the nursery preparation unresolved.

Read the linked two-page manufacturer flyer as extracted text; no new image-derived value was adopted from it. Its URL directory contains 2021/08, but that alone does not establish an edition date. No foliar products, other-crop EC schedules, concentrate recipe or pH-adjuster dose was adopted. Product handling and local water analysis still need to be incorporated before a complete preparation procedure can be published.

[^oat-house-manufacturer]: [OAT Agrio — OAT House fertilizer series, manufacturer product tables; inspected 1 January 2027](https://www.oat-agrio.co.jp/product/oatハウス肥料シリーズ/).
