---
type: Procedure
title: Harvest and Store Sudachi
description: Harvesting immature green Citrus × sudachi before yellowing destroys characteristic peel fragrance and executing the cured 0.02–0.03 mm LDPE 1–2 °C storage protocol.
status: draft
sources:
- id: kitagawa-1982-sudachi
  title: Effect of Temperature and Packaging on the Quality of Sudachi (Citrus sudachi Hort. ex Shirai) — Kitagawa, Kawada, & Tarutani (1982)
  resource: https://www.jstage.jst.go.jp/article/jjshs1925/51/3/51_3_350/_pdf
- id: noma-2009-sudachi
  title: Postharvest Ethanol Treatment of Sudachi — Noma, Suzuki, Terai, & Yamauchi (2009)
  resource: https://www.jstage.jst.go.jp/article/jafps/35/4/35_187/_pdf
- id: ucr-sudachi
  title: Sudachi ichandrin (papeda hybrid), CRC 3471 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3471
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/sudachi.md
  claims:
  - id: green-only-harvest
    kind: recommendation
    statement: 'Harvest sudachi strictly while full green—from mid-August to early October in Tokushima, and ahead of first-to-third week of September color break at Riverside—because yellowing destroys characteristic green fragrance and degrades juice quality.'
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Introduction and Summary (pp. 350, 357)
    - source_id: ucr-sudachi
      relation: supports
      locator: Season of ripeness and Notes (11/2009 TJS, 1963 WPB)
  - id: green-pick-sizing
    kind: descriptive
    statement: 'Harvested green sudachi averages roughly 20–35 g (UCR overall mean 27.2 g, 3.8 cm wide, 1.9 mm slightly pebbly rind), yielding ~26–38% juice (~5% citric acid) depending on picking date.'
    quantity:
      property: target_harvest_weight
      unit: g
      min: 20
      max: 35
      basis: typical green Tokushima and UCR September harvest fruit weight range
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes (1963 WPB and 2003–2007 CVC data table)
  - id: ambient-curing-window
    kind: recommendation
    statement: 'Before sealed refrigerated storage, cure freshly picked green sudachi 2–4 days at warm ambient temperatures (23–28 °C) until 3.6–7.1% weight loss occurs to prevent chilling/CO2 peel injury.'
    quantity:
      property: pre_storage_weight_loss
      unit: percent
      min: 3.6
      max: 7.1
      basis: 2–4 day ambient curing weight-loss range before sealed film packaging
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Summary and Results (2–4 days at 23–28 °C curing)
  - id: ldpe-cold-storage-regime
    kind: recommendation
    statement: 'Seal cured green sudachi in 0.02–0.03 mm low-density polyethylene (LDPE) bags at 1–2 °C to hold green peel and quality 4–6 months; avoid thicker 0.06–0.08 mm PE (CO2 sunken brown/black rind injury) and avoid 5–15 °C or perforated bags (rapid yellowing).'
    quantity:
      property: ldpe_film_thickness
      unit: mm
      min: 0.02
      max: 0.03
      basis: sealed LDPE film gauge preventing degreening without CO2 injury
    evidence:
    - source_id: kitagawa-1982-sudachi
      relation: supports
      locator: Results and Summary (pp. 351–357)
    - source_id: noma-2009-sudachi
      relation: qualifies
      locator: Abstract (20 °C ethanol pad 1 retards degreening; 3–6 brown peel)
  - id: clipping-thorny-fruit
    kind: recommendation
    statement: 'Wear leather gloves to guard against 5 mm axillary spines inside dense foliage, clip stems flush with clean snips without tearing rind, strip unharvested old mummies, and scrub waxy green peels before culinary slicing.'
    evidence:
    - source_id: ucr-sudachi
      relation: supports
      locator: Notes (5 mm spines, 2/26/1988 persistent mummies)
    - source_id: citrus-eo-safety
      relation: supports
      locator: Introduction (waxy peel pesticide retention)
---

# Harvest and Store Sudachi

Procedure for picking immature green [sudachi](../crops/sudachi.md) (*Citrus × sudachi*) at peak sharp fragrance and holding green market quality beyond the short autumn season.

## Purpose

Capture sudachi's signature volatile green-peel aroma and `~5%` citric acid punch in the narrow window before natural yellowing sets in, and prevent the postharvest yellowing or CO2-induced sunken rind pitting that ruins mishandled stored fruit.

## Prerequisites

- Gloved hand protection and sanitized blunt-nose citrus snips for reaching into densely branched foliage carrying **`5 mm` axillary spines**.[^ucr-sudachi]
- Clean shallow picking crates, ambient ventilated curing trays (`~23–28 °C`), **`0.02–0.03 mm` low-density polyethylene (LDPE)** bags + heat/twist sealer, and a calibrated **`1–2 °C`** cold room (if storing long term).[^kitagawa-1982-sudachi]

## Steps

1. <a id="green-only-harvest"></a>**Time the pick strictly to the green stage:** Harvest **before color break**—typically mid-August to early October outdoors in Japan, or late August through mid-September in warmer climates (at Riverside, color break occurs between the 1st and 3rd week of September).[^kitagawa-1982-sudachi][^ucr-sudachi] Do not delay waiting for orange/yellow color: once chlorophyll degrades, sudachi's characteristic fragrance vanishes and juice flavor drops.[^kitagawa-1982-sudachi]
2. <a id="green-pick-sizing"></a>**Target proper green sizing and juice recovery:** Pick plump, tight green fruit around **`20–35 g`** (`~3.4–4.1 cm` diameter; UCR September picks averaged `27.2 g` and `~29–37%` juice with `~5%` citric acid), remembering that early August fruit can have firmer rinds and lower juice percent than September green fruit still well ahead of color break.[^ucr-sudachi]
3. <a id="clipping-thorny-fruit"></a>**Clip cleanly and sort out scarred fruit:** Guard eyes and hands around **`5 mm` spines**, clip stems neatly near the green calyx button (never twist/pull thin `1.9 mm` rind), and remove any brown persistent year-old "mummy" fruit so they aren't mixed into storage crates.[^ucr-sudachi] Wash harvested fruit thoroughly before halving or zesting raw wedges, as waxy citrus peel can hold field residues, and avoid unverified skin + UV exposure with extracted cold-pressed peel oil.[^citrus-eo-safety]
4. <a id="ambient-curing-window"></a>**Pre-cure green fruit before sealing for long storage:** For fruit destined for `>2 weeks` cold storage, spread sound unblemished green sudachi cleanly at warm ambient temperatures (**`23–28 °C`**) for **`2–4 days`** until they lose **`3.6–7.1%` fresh weight**.[^kitagawa-1982-sudachi] Never pack freshly picked high-turgor fruit directly into sealed plastic film—skipping curing sharply raises CO2 rind damage.[^kitagawa-1982-sudachi]
5. <a id="ldpe-cold-storage-regime"></a>**Seal in thin LDPE and hold at 1–2 °C:** After curing, pack fruit into **`0.02–0.03 mm` LDPE bags** (tightly sealed—not perforated!) and store at **`1–2 °C`**.[^kitagawa-1982-sudachi] Properly cured, sealed lots remain bright green and aromatic for **`4–6 months`**.[^kitagawa-1982-sudachi] Do not substitute thick `0.06–0.08 mm` PE (accumulates excess CO2, causing sunken brown/black rind spots and decay) or perforated bags / `5–15 °C` storage (rapid degreening and yellowing).[^kitagawa-1982-sudachi] Where refrigeration is unavailable short-term at `20 °C`, gentle controlled ethanol-pad exposure (`1` level in experimental trials) slowed yellowing relative to dark perforated bags, though higher ethanol doses (`3–6`) yellowed/browned peels.[^noma-2009-sudachi]

## Follow-up

- Monitor cold-stored LDPE bags biweekly for any collapsed sunken brown spots (early sign of excess thickness/uncured CO2 injury or condensed moisture rot) and discard damaged bags immediately.[^kitagawa-1982-sudachi]
- When removing bags from `1–2 °C` cold storage to market, consume or slice promptly as re-warming accelerates degreening.

## Limits

- Ethanol-vapor pads (`1` level) at `20 °C` in Noma et al. (2009) remain experimental rather than standard commercial home storage and caused severe peel browning at higher doses (`3–6`).[^noma-2009-sudachi]
- LDPE gas-permeability specifications (`0.02–0.03 mm`) were validated specifically on uniform Tokushima green sudachi at `1–2 °C` (`3.6–7.1%` weight loss); bags lacking verified LDPE thickness specs risk anoxia/CO2 pitting.

[^kitagawa-1982-sudachi]: [Kitagawa, Kawada, & Tarutani (1982) — Effect of Temperature and Packaging on the Quality of Sudachi](https://www.jstage.jst.go.jp/article/jjshs1925/51/3/51_3_350/_pdf)
[^noma-2009-sudachi]: [Noma et al. (2009) — Postharvest Ethanol Treatment of Sudachi](https://www.jstage.jst.go.jp/article/jafps/35/4/35_187/_pdf)
[^ucr-sudachi]: [UCR Givaudan Citrus Variety Collection — Sudachi CRC 3471](https://citrusvariety.ucr.edu/crc3471)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
