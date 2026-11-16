---
type: Procedure
title: 'Harvest, Handle, and Troubleshoot White Sapote (Casimiroa edulis)'
description: >-
  Stem-stub clipping before tree drop, foam-padded single-layer trays to prevent black bitter
  bruises, postharvest temperature regimes (FL vs CTAHR), Rutaceae pest/scab triage, and
  bitter-skin/toxic-seed exclusion for Casimiroa edulis.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/white-sapote.md
  claims:
    - id: harvest-white-sapote-clip-stub-maturity
      kind: recommendation
      statement: >-
        Learn individual cultivar peel clues (golden-yellow 'Dade'/'Reinekie' vs green/yellow-green
        'Suebelle'/'Pike'), harvest mature-firm fruit several days before natural drop (or ~3/4 ripe
        for local handling, never picking 'Pike' a month early), and ALWAYS clip leaving a short stem
        stub attached—never pull or twist off twigs—watching the stub drop naturally at eating
        ripeness.
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.5 & Table 1 (Clip with stem stub, cultivar color variation)
        - source_id: morton_white_sapote
          relation: supports
          locator: Section Harvesting (Twist spot rot, stub release cue, 'Pike' 1-mo-early quality drop)
        - source_id: ctahr_fn36
          relation: supports
          locator: p.11 (Know individual tree hues; pick 3/4 ripe)
    - id: harvest-white-sapote-foam-packing-cold
      kind: recommendation
      statement: >-
        Place clipped fruit only in single-layer foam-padded trays to prevent bruises that blacken
        peel and turn flesh bitter beneath; reconcile regional postharvest guides carefully—Florida
        ripens firm picks warm at 26-28 °C then refrigerates ripe fruit 7-10 d (>=14 d in Morton),
        whereas UH-CTAHR text urges field chilling 3/4-ripe trays quickly while listing 20 °C (68 °F),
        85-90% RH for 14-21 d in Table 1.
      quantity:
        property: Florida ambient ripening temperature
        min: 26
        max: 28
        unit: °C
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.5 (Thin peel bruising turns pulp bitter; 26-28 °C ripen, 7-10 d fridge)
        - source_id: ctahr_fn36
          relation: qualifies
          locator: p.11 & Table 1 (Single-layer foam padding, field chill advice vs 20 °C Table 1)
        - source_id: morton_white_sapote
          relation: qualifies
          locator: Section Harvesting (Wrap individually, padded wooden boxes, >=2 wk home fridge)
    - id: harvest-white-sapote-diagnostics-psyllids
      kind: recommendation
      statement: >-
        Investigate white sapote disorders by checking raised corky brown splitting peel lesions for
        scab, black scales on shoots/nursery stock, fruit-fly oviposition stings (a limiting pest in
        susceptible clones), sprinkler-induced root decline, aborted-stigma/pollenless drop, and—as
        a Rutaceae citrus relative—alternate hosting of Trioza erytreae psyllids in citrus regions.
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.4 (Fruit flies, leaf scales, scab brown corky splits, timer root rot)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Pollination & Pests (Fruit flies in Israel, California black scale, drop)
        - source_id: pmc_white_sapote_psyllid
          relation: supports
          locator: Abstract & Results (C. edulis Rutaceae alternate host of African citrus psyllid)
    - id: harvest-white-sapote-toxic-seeds-processing
      kind: recommendation
      statement: >-
        Peel fruit cleanly to exclude the bitter, oil-glanded inedible rind, remove all 1-5 poisonous
        seeds intact before serving fresh or heating at 90 °C for dairy/dessert mixes (PMC9304470),
        and avoid home syrup canning or freezing unheated puree, which USDA processing trials found
        unsuitable.
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.2, p.5 (Bitter peel pulp, poisonous seeds, fresh/shakes use)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Food Uses & Toxicity (USDA Albany canning/freezing failure, fatal raw seeds)
        - source_id: pmc_white_sapote_yoghurt
          relation: supports
          locator: Materials & Methods (90 °C 5-min blended pulp heat-step for dairy yoghurt; pH 5.80)
        - source_id: pmc_white_sapote_peel_seed
          relation: supports
          locator: Results (Concentrated peel/seed bioactive secondary metabolites vs pulp)
sources:
  - id: edis_white_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116115/114292
  - id: morton_white_sapote
    resource: https://hort.purdue.edu/newcrop/morton/white_sapote.html
  - id: ctahr_fn36
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: pmc_white_sapote_peel_seed
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
  - id: pmc_white_sapote_yoghurt
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
  - id: pmc_white_sapote_psyllid
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
---

# Harvest, Handle, and Troubleshoot White Sapote (*Casimiroa edulis*)

This procedure applies to [White Sapote](../crops/white-sapote.md) (*Casimiroa edulis*, Rutaceae) stem-stub clipping, bruise-free cushioning, postharvest ripening and cold holding, Rutaceae pest/scab triage, and seed-safe preparation.

## 1. Cultivar Maturity Checks & Mandatory Short-Stub Clipping

<a id="harvest-white-sapote-clip-stub-maturity"></a>
White sapote varieties mature across contrasting skin hues (`golden-yellow` on `'Dade'` and `'Reinekie'` vs pale green or yellow-green on `'Suebelle'` and `'Pike'`), so never wait for every tree to turn gold before checking firmness[^edis_white_sapote][^ctahr_fn36].

1. **Pick days before natural drop—without stripping flavor early**: Cut fruit full-sized when background skin brightens slightly and yields barely or precedes drop (`~3/4 ripe` for local market trays)[^edis_white_sapote][^ctahr_fn36]. Most cultivars develop decent flavor picked `1–2 weeks` early, yet `'Pike'` picked a full month early takes `2 weeks` to soften and finishes bland and substandard[^morton_white_sapote].
2. **Clip with a short stem stub intact**: Use bypass clippers to leave a short pedicel stub on every fruit[^edis_white_sapote][^morton_white_sapote]. **Never twist or pluck fruit by hand**: twisting leaves an invisible tear/bruise at the stem scar that turns watery and decays rapidly across the fruit[^morton_white_sapote]. When clipped fruit reaches eating ripeness on the counter, that stem stub loosens and falls off on its own[^edis_white_sapote][^morton_white_sapote].

## 2. Zero-Bruise Foam Packing & Postharvest Temperature Split

<a id="harvest-white-sapote-foam-packing-cold"></a>
1. **Pack strictly single-layer with foam sleeves or dividers**: Even unripe green white sapote peel is paper-thin (`non-Sapotaceae` skin lacks leathery rubbery protection); **any impact bruise turns skin black and turns underlying flesh bitter**[^edis_white_sapote][^morton_white_sapote]. Never stack harvested white sapote in buckets or multi-layer lugs; place each fruit individually in single-layer foam-padded trays[^ctahr_fn36][^morton_white_sapote].
2. **Match temperature handling to pick stage and regional practice**:
   - *Firm-mature counter ripening (`FL / Morton`)*: Hold unbruised firm fruit at warm room temperature (`26–28 °C` / `79–82 °F` in Florida `HS1054`) until the flesh yields gently and the stem stub detaches, then move eating-ripe fruit to a home refrigerator (`7–10 days` in Florida `HS1054`, `>=14 days` in Morton)[^edis_white_sapote][^morton_white_sapote].
   - *Three-quarter-ripe / transit handling (`CTAHR`)*: Hawaiian `F_N-36` advises chilling fragile `3/4-ripe` fruit quickly in field coolers to curb bruising decay while its summary Table 1 prints `20 °C` (`68 °F`), `85–90% RH` for `14–21 days`[^ctahr_fn36], and Morton notes commercial padded wooden crates are wrapped individually to slow ripening under refrigeration[^morton_white_sapote].

## 3. Diagnostic Symptom Triage

<a id="harvest-white-sapote-diagnostics-psyllids"></a>
| Observed Symptom | Likely Cause | Diagnostic Check / Action | Source |
| :--- | :--- | :--- | :--- |
| **Black sunken peel spot + bitter pulp directly below** | Mechanical drop or finger-squeeze bruising (even while hard green) | Switch immediately to pole/hand bypass clippers + single-layer foam trays; trim bruised flesh away. | [^edis_white_sapote][^morton_white_sapote][^ctahr_fn36] |
| **Watery rapid decay spreading from stem cavity** | Stem pulled/twisted at harvest instead of clipped with stub | Inspect stem attachment for torn skin; keep short pedicel stub until self-detachment. | [^edis_white_sapote][^morton_white_sapote] |
| **Irregular brown corky peel patches that split open** | White sapote **scab** disease | Inspect susceptible clones; open upper canopy after harvest for airflow; check local extension sprays. | [^edis_white_sapote] |
| **Heavy flower drop / seedless pea-sized drop** | Aborted stigmas, sterile pollen, or isolated self-incompatible tree | Inspect bee activity and anther pollen; interplant or top-work a compatible pollinizer (`'Wilson'`, `'Suebelle'`, `'Pike'`). | [^edis_white_sapote][^morton_white_sapote] |
| **Maggots / stings on softening fruit** | Mediterranean, Mexican, or Caribbean fruit flies | Bag/pick before drop (`Israel` and `FL` note high fly susceptibility); sanitize fallen fruit daily. | [^edis_white_sapote][^morton_white_sapote] |
| **Sooty leaves, black scales, or psyllid curling** | Black scale (*CA*) / leaf scales / Rutaceae psyllid vectors (*Trioza erytreae*) | Inspect nursery bark and new flushes carefully; remember *C. edulis* shares Rutaceae psyllid risk in citrus zones. | [^morton_white_sapote][^edis_white_sapote][^pmc_white_sapote_psyllid] |
| **Tree thinning & decline under lawn** | Frequent turf sprinkler root rot or high turf N | Disconnect sprinklers inside drip zone and cease excessive turf N near wide roots. | [^edis_white_sapote] |

## 4. Culinary Preparation, Processing Limits & Seed Toxicology

<a id="harvest-white-sapote-toxic-seeds-processing"></a>
- **Exclude skin and seeds strictly**: Spoon custard pulp cleanly out of the **thin bitter, resinous peel** (`especially bitter right beneath the rind` in cultivars like `'Golden'`/`'Coleman'`, whereas `'Dade'`, `'Pike'`, and `'Suebelle'` are notably non-bitter); remove and discard all **`1–5` large hard white seeds** intact[^edis_white_sapote][^morton_white_sapote]. Florida extension states the seeds are **poisonous**, and chemical/toxicological literature documents raw-seed fatality reports alongside narcotic and blood-pressure-lowering compounds (`casimiroedine`, `casimiroin`, `N-benzoyltyramine`, `N,N-dimethylhistamine`, `zapotin`) concentrated in seeds and peel[^edis_white_sapote][^morton_white_sapote][^pmc_white_sapote_peel_seed].
- **Low-acid processing constraints**: White sapote pulp averages `pH 5.80` (`~0.16%` citric acidity, `15.6 °Brix`, `28.25 mg/100 g` vitamin C)[^pmc_white_sapote_yoghurt]; never water-bath can low-acid puree or expect standard syrup canning/raw frozen puree to hold flavor (`USDA Western Regional Research Lab` rated canned/frozen puree unsuitable)[^morton_white_sapote]. For cooked dairy desserts (`milkshakes`, `ice cream`, `flavored yoghurt`), use fresh cold/chilled seeded pulp or gently pasteurize pulp (`90 °C / 5 min`) immediately before cooling and folding into chilled bases[^edis_white_sapote][^pmc_white_sapote_yoghurt].

[^edis_white_sapote]: Crane, J.H. & Balerdi, C.F. (Nov 2005), *White Sapote Growing in the Home Landscape*, UF/IFAS Extension HS1054 (HS304), https://journals.flvc.org/edis/en/article/download/116115/114292
[^morton_white_sapote]: Morton, J.F. (1987), *White Sapote*, Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/white_sapote.html
[^ctahr_fn36]: Love, K., Chen, N., & Paull, R.E. (July 2014), *Harvest and Postharvest Tips*, UH-CTAHR F_N-36, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
[^pmc_white_sapote_peel_seed]: Elkady, W.M. et al. (2017), *Chemical Profile and Biological Activity of Casimiroa Edulis Non-Edible Fruit's Parts*, PMC5788222, https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
[^pmc_white_sapote_yoghurt]: Shalaby, A.S. et al. (2022), *Probiotic yoghurt flavored with white sapote fruit*, PMC9304470, https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
[^pmc_white_sapote_psyllid]: *African Citrus psyllid Trioza erytreae alternate host Casimiroa edulis*, PMC8156214, https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
