---
type: Procedure
title: Harvest and Handle Yuzu
description: Distinguishing immature green aoyuzu zest harvests from mature yellow winter harvests, clipping thorny fruit cleanly, and handling cold-pressed peel oil safely.
status: draft
sources:
- id: ucr-yuzu
  title: Yuzu ichandrin (papeda hybrid), CRC 1216 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc1216
- id: kon-1987-yuzu
  title: Seasonal Changes in Color and Carotenoid Composition of Yuzu (Citrus junos Tanaka) and Lisbon Lemon Peel — Kon & Shimba (1987)
  resource: https://www.jstage.jst.go.jp/article/nskkk1962/34/1/34_1_28/_pdf
- id: lanphi-2008-yuzu
  title: Characteristic Aroma Composition Profile of Mature Stage Citrus junos (Yuzu) Peel Oil from Different Origins — Lan Phi & Sawamura (2008)
  resource: https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf
- id: uga-b1589
  title: Freeze Injury and Protection Practices in Georgia Citrus (Bulletin 1589) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/yuzu.md
  claims:
  - id: green-vs-yellow-windows
    kind: descriptive
    statement: 'Yuzu yields distinct culinary profiles across two harvest stages: immature green fruit (aoyuzu) picked in September–October with high chlorophyll and tightly adherent zest, versus mature full-yellow winter fruit harvested in November–December after chlorophyll breaks down and carotenoids plus essential oil peak.'
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Season of ripeness and Notes and observations
    - source_id: kon-1987-yuzu
      relation: supports
      locator: Summary and Results Section 1 (pp. 28–29)
    - source_id: lanphi-2008-yuzu
      relation: supports
      locator: Results and Discussion (p. 360)
  - id: weight-and-juice-progression
    kind: descriptive
    statement: 'From green September harvest to full-yellow late-November ripeness, yuzu fruit mass and juice recovery increase substantially (e.g., Shizuoka means expanding from 51 g on Sept 7 to 124–128 g in late Nov), while UCR early-season juice averaged 18% and ~4.5% citric acid.'
    quantity:
      property: mature_fruit_weight
      unit: g
      min: 51
      max: 128
      basis: Shizuoka mean fruit weight range from Sept green harvest (51 g) to late Nov full yellow peak (128 g)
    evidence:
    - source_id: kon-1987-yuzu
      relation: supports
      locator: Materials and Methods Section 1 (p. 28)
    - source_id: ucr-yuzu
      relation: supports
      locator: Notes and observations (2003–2007 CVC evaluation)
  - id: frost-before-juice-collapse
    kind: recommendation
    statement: 'In freeze-risk orchards, harvest mature yellow fruit before severe winter freezes below ~28 °F (-2.2 °C) cause ice formation inside fruit and juice-vesicle drying and collapse.'
    evidence:
    - source_id: uga-b1589
      relation: supports
      locator: Freeze Damage and Scion/Rootstock Selection
  - id: safe-zest-and-oil-handling
    kind: recommendation
    statement: 'Use protective gloves when reaching past 5 mm leaf-axil spines, clip fruit with clean citrus snips to prevent bark tearing, wash field-grown rinds thoroughly, and avoid unverified topical UV exposure to concentrated cold-pressed citrus peel oil.'
    evidence:
    - source_id: ucr-yuzu
      relation: supports
      locator: Notes and observations (thorns and rind)
    - source_id: citrus-eo-safety
      relation: supports
      locator: Abstract, Introduction (pesticide retention on waxy peel), and Safe Use overview
---

# Harvest and Handle Yuzu

Procedure for choosing harvest timing and picking/handling [yuzu](../crops/yuzu.md) (*Citrus × junos*) fruit cleanly across green and winter-yellow culinary uses.

## Purpose

Match harvest maturity to culinary purpose—preserving tight, pungent chlorophyll-rich green peel (*aoyuzu*) in early autumn vs maximizing yellow carotenoid color, juice extraction, and flavedo oil yield in winter—while preventing thorn-puncture fruit rot, tearing at the button, and freeze loss.

## Prerequisites

- Blunt-nosed citrus harvesting clippers/snips (sanitized) and puncture-resistant gloves (`5 mm` leaf-axil spines surround interior fruit).[^ucr-yuzu]
- Soft-lined picking totes or shallow crates (avoid deep stacking that presses spines/clipped stems into adjacent oil glands).
- Forecast monitoring if orchards lie in frost-marginal zones (`<=28 °F / -2.2 °C`).[^uga-b1589]

## Steps

1. <a id="green-vs-yellow-windows"></a>**Select the target maturity window:**
   - **Immature green (*aoyuzu*, Sept–early Oct before color break):** Pick while rind is still tight and rich in chlorophyll (high Hunter negative `a*` / `D–H–DD` peel state; UCR color break hits around the first week of October).[^ucr-yuzu][^kon-1987-yuzu] Expect smaller fruit (`~35–75 g`), **tightly adherent rind** suited for microplaning/zesting rather than hand-peeling, and lower juice fraction (`~12–19%` at UCR early picks).[^ucr-yuzu][^kon-1987-yuzu]
   - **Mature yellow winter harvest (Nov–Dec, peaking mid-November in Japan):** Wait until peel chlorophyll disappears and carotenoid pigments plus cold-pressed flavedo essential oil surge (reaching `0.18–0.27%` peel oil yield and full yellow-orange hue by Nov–Jan).[^lanphi-2008-yuzu][^kon-1987-yuzu] Mature rinds separate much more easily from segments, and fruit weight/juice fraction increase markedly (`~124–128 g` late-Nov Shizuoka peak).[^ucr-yuzu][^kon-1987-yuzu]
2. <a id="weight-and-juice-progression"></a>**Spot-check juice vs zest readiness:** Cut a representative sample fruit before stripping the tree: firm, bumpy `~3.9 mm` flavedo rich in oil glands serves zesting/oil extraction well even if `~25–30` plump seeds restrict fresh juice volume (`~18%` mean early season, rising later).[^ucr-yuzu][^kon-1987-yuzu] Note that later over-mature fruit past January–February (`109 g` Shizuoka Feb sample) can turn puffy and drop in weight.[^ucr-yuzu][^kon-1987-yuzu]
3. <a id="frost-before-juice-collapse"></a>**Clear crop ahead of hard fruit-damaging freezes:** Although dormant wood tolerates colder conditions (`~-8` to `-10 °C`), citrus fruit pulp is far more frost-tender; harvest yellow fruit before severe freezes rupture juice vesicles and leave the interior dry and unpalatable.[^uga-b1589]
4. <a id="safe-zest-and-oil-handling"></a>**Clip cleanly past thorns and wash peels:** Reach past axillary spines with gloved hands and **clip stems close to the calyx button** rather than pulling (pulling tears peel around the stem and opens rot entry). Avoid tossing or rubbing bumpy rinds together so oil glands stay intact; wash harvested rinds thoroughly before zesting or pressing because waxy citrus epicuticle can retain spray residues, and keep concentrated cold-pressed citrus essential oils off sun-exposed skin unless confirmed free of phototoxic furocoumarins.[^ucr-yuzu][^citrus-eo-safety]

## Follow-up

- Sort out any punctured or thorn-scratched fruit immediately for same-day juicing or zest processing so mold does not spread in storage.
- Track harvest date, peel color stage, fruit mass, and juice % in orchard records to separate Sept/Oct green *aoyuzu* thinning picks (which also lighten limb load) from main Nov yellow picks.

## Limits

- Quantitative storage duration/humidity curves specifically for fresh *C. × junos* (comparable to LDPE-sealed cold-storage curves established for sudachi) remain unverified in the inspected primary literature; avoid transferring sudachi polybag seal protocols blindly to thick-rinded yuzu without monitoring peel pitting/CO2 injury.
- Exact volatile shift (e.g., `1-p-menthene-8-thiol` and green aldehyde ratios) between August *aoyuzu* and November yellow yuzu was not directly quantified across harvest dates in the inspected sources.

[^ucr-yuzu]: [UCR Givaudan Citrus Variety Collection — Yuzu CRC 1216](https://citrusvariety.ucr.edu/crc1216)
[^kon-1987-yuzu]: [Kon & Shimba (1987) — Seasonal Changes in Color and Carotenoid Composition of Yuzu Peel](https://www.jstage.jst.go.jp/article/nskkk1962/34/1/34_1_28/_pdf)
[^lanphi-2008-yuzu]: [Lan Phi & Sawamura (2008) — Characteristic Aroma Composition Profile of Mature Yuzu Peel Oil](https://www.jstage.jst.go.jp/article/fstr/14/4/14_4_359/_pdf)
[^uga-b1589]: [UGA Cooperative Extension Bulletin 1589 — Freeze Injury and Protection Practices in Georgia Citrus](https://fieldreport.caes.uga.edu/publications/B1589/freeze-injury-and-protection-in-georgia-citrus/)
[^citrus-eo-safety]: [Citrus Essential Oils — Chemical Composition, Safe Use, and Potential Applications (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
