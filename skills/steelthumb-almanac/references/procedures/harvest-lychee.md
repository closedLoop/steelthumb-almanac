---
type: Procedure
title: 'Harvest, Prune, Store, and Safely Handle Lychee'
status: draft
license: MIT
sources:
  - id: ctahr_lychee_fn2
    kind: extension-guide
    title: 'UH-CTAHR F&N-2: Growing Lychee in Hawaii (Zee, Yen, and Nishina 1999)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
  - id: ctahr_lychee_fn29
    kind: extension-guide
    title: 'UH-CTAHR F&N-29: Lychee Postharvest Quality-Maintenance Guidelines (Paull, Chen, and Ketsa 2014)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
  - id: uf_hs6_lychee
    kind: extension-guide
    title: 'UF/IFAS Extension HS6: Lychee Growing in the Florida Home Landscape (Crane, Balerdi, and Maguire 2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116068/114251
  - id: pmc_isenberg_2016
    kind: study
    title: 'Quantification of Toxins in Soapberry (Sapindaceae) Arils: Hypoglycin A and Methylenecyclopropylglycine (Isenberg et al. 2016)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
  - id: pmc_sinha_2020
    kind: study
    title: 'A recurring outbreak of litchi fruit consumption among children of Muzaffarpur, Bihar (Sinha et al. 2020)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/lychee.md
  claims:
    - id: lychee-preharvest-irrigation-cutoff
      kind: recommendation
      statement: "Stop irrigation 2 to 3 weeks before lychee harvest to concentrate soluble solids, improve sugar:acid balance, and reduce pre-harvest fruit skin cracking."
      quantity:
        property: preharvest_irrigation_cutoff_window
        unit: weeks
        min: 2
        max: 3
        basis: 'UH-CTAHR F&N-2 pre-harvest irrigation stop window'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
    - id: lychee-harvest-maturity-indices
      kind: recommendation
      statement: "Pick lychee only after full red pericarp color and characteristic cultivar sweetness develop on the tree—clipping whole panicle stems several inches behind fruit clusters—and remove unripe, split, or fungal-spotted fruit immediately rather than waiting for postharvest ripening."
      evidence:
        - source_id: ctahr_lychee_fn29
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
    - id: lychee-harvest-pruning-node
      kind: recommendation
      statement: 'Prune fruiting branches 15 to 30 cm back behind each panicle at or immediately after harvest to remove the barren "dragon head" terminal node and stimulate one or two vigorous summer flushes that mature before autumn; never tip-prune after August.'
      quantity:
        property: harvest_pruning_cut_depth
        unit: cm
        min: 15
        max: 30
        basis: 'UH-CTAHR F&N-2 panicle pruning length removing terminal dragon-head node'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
    - id: lychee-cold-pe-bag-storage
      kind: recommendation
      statement: "Cool harvested lychees promptly out of the sun and store inside moisture-retentive polyethylene bags at 2 to 5 C and 90 to 95 percent relative humidity for 3 to 5 weeks of market life (versus only 3 to 5 days at 20 C and 60 percent RH), without sulfur dioxide fumigation where prohibited for fresh US produce."
      quantity:
        property: cold_storage_temp
        unit: C
        min: 2
        max: 5
        basis: 'UH-CTAHR F&N-29 optimal postharvest temperature at 90-95% RH'
      evidence:
        - source_id: ctahr_lychee_fn29
          relation: supports
        - source_id: uf_hs6_lychee
          relation: qualifies
    - id: lychee-harvest-toxin-triage
      kind: recommendation
      statement: "Segregate and discard unripe green fruit, windfall unripe drops, and extracted seeds during harvest sorting, ensuring household members—particularly young or malnourished children—consume only fully ripe peeled arils after a regular meal."
      evidence:
        - source_id: pmc_isenberg_2016
          relation: supports
        - source_id: pmc_sinha_2020
          relation: supports
---
# Harvest, Prune, Store, and Safely Handle Lychee

This procedure guides pre-harvest conditioning, on-tree maturity selection, cluster cutting, dragon-head canopy pruning, cold humid storage, and food-safety culling for [Lychee](../crops/lychee.md).

## Purpose and Scope

Applies to home trees and commercial blocks during final maturation, harvest, post-harvest cooling, and immediate post-harvest canopy renewal[^ctahr_lychee_fn2][^ctahr_lychee_fn29][^uf_hs6_lychee].

## Prerequisites

- Mature fruit clusters nearing cultivar skin color change (typically 100–120+ days from bloom depending on cultivar and climate; May–early July in Florida)[^uf_hs6_lychee].
- Clean bypass shears, padded shallow harvest crates, shaded staging zone, vented/unvented polyethylene liners, and cold room capable of `2 to 5 °C` (`36 to 41 °F`)[^ctahr_lychee_fn29][^uf_hs6_lychee].
- Strict compliance with any pre-harvest interval (PHI) for orchard insecticides/fungicides before picking[^pmc_sinha_2020].

## Step-by-Step Harvest and Postharvest Workflow

1. <a id="lychee-preharvest-irrigation-cutoff"></a>**Withhold pre-harvest water:** Cease routine orchard irrigation `2 to 3 weeks` prior to expected harvest to raise fruit soluble solids and reduce splitting near maturity[^ctahr_lychee_fn2].
2. <a id="lychee-harvest-maturity-indices"></a>**Confirm on-tree non-climacteric ripeness:** Sample-taste representative fruit across sunlit and shaded sides of the canopy. Because lychee produces `<1 nL/kg/h` ethylene and **cannot gain sugar after harvest**, pick only clusters whose skin segments have filled out smoothly/evenly to cultivar-full pink or bright red and whose arils taste sweet with balanced acidity[^ctahr_lychee_fn29][^uf_hs6_lychee].
3. **Cut entire clusters carefully:** Use sharp shears to sever the panicle stem several centimeters behind the cluster—never pull single fruits off the pedicel without stems, as tearing the pericarp at the stem end initiates rapid juice leakage and browning/decay[^uf_hs6_lychee][^ctahr_lychee_fn29]. Lower clusters gently into padded shallow crates placed immediately in shade[^uf_hs6_lychee].
4. <a id="lychee-harvest-pruning-node"></a>**Combine harvest with post-harvest structural pruning:** Cut fruiting twigs back `15 to 30 cm` (`6 to 12 in`) below each harvested panicle to remove the barren swollen **"dragon head"** terminal node so strong lateral buds break evenly into summer shoots[^ctahr_lychee_fn2]. Perform any selective upper-limb height-containment cuts (keeping canopies `3.0 to 4.6 m` tall) **immediately after harvest**; **stop all tip pruning by August** so shoots mature before autumn rest[^uf_hs6_lychee].
5. <a id="lychee-harvest-toxin-triage"></a>**Sort and cull unsafe fruit:** Discard all immature green fruit, windfall unripe drops, anthracnose-spotted fruit (`'Mauritius'`), and split berries from eating/market batches[^uf_hs6_lychee][^pmc_sinha_2020]. Never chew or consume raw seeds, and advise families with young children to avoid unripe fruit or heavy aril consumption during fasting/skipped evening meals due to hypoglycin A and MCPG risk (`44.9–220 ug/g` MCPG and `12.4–152 ug/g` HGA recorded in dried outbreak-associated litchi arils)[^pmc_isenberg_2016][^pmc_sinha_2020].
6. <a id="lychee-cold-pe-bag-storage"></a>**Pack in moisture barriers and chill rapidly:** Prevent rapid pericarp browning—driven principally by skin desiccation rather than chilling injury—by sealing or bagging clusters in polyethylene bags (`90 to 95% RH`) and cooling rapidly to `2 to 5 °C` (`36 to 41 °F`)[^ctahr_lychee_fn29]. Properly bagged and chilled fruit hold acceptable color and flavor for **3 to 5 weeks**, compared with just **3 to 5 days at 20 °C and 60% RH** (note: UF/IFAS home guidance suggests 5–10 days in home refrigerator PE bags; whole fruit also freeze well in the peel)[^ctahr_lychee_fn29][^uf_hs6_lychee]. Do **not** apply sulfur dioxide ($SO_2$) fumigation in jurisdictions such as the United States where $SO_2$ is prohibited on fresh produce[^ctahr_lychee_fn29].

## Follow-up: Post-Harvest Orchard Reset

- Immediately resume irrigation and apply post-harvest NPK fertilizer right after final picking and pruning (see [Establish Procedure](../procedures/establish-lychee.md#lychee-postharvest-flush-cutoff)) to fuel summer shoot flushes prior to the late-summer cutoff[^ctahr_lychee_fn2][^uf_hs6_lychee].
- Disinfest shears with `10%` bleach between trees if *Dolabra nepheliae* corky bark galls are present in the block (see [Lychee Diagnostics](../crops/lychee.md#lychee-diag-splitting-and-corky-bark)).

## Limits and Failure Modes

- **Sun exposure after picking:** Even 1–2 hours of direct sun on cut panicles desiccates pericarp tubercles irreversibly into dull brown shells[^ctahr_lychee_fn29].
- **Tearing vs. clipping:** Pulling individual lychees from panicles tears the calyx collar and halves cold-storage longevity[^uf_hs6_lychee][^ctahr_lychee_fn29].
- **Late pruning:** Pruning branches in September or later forces tender vegetative growth during cool-dry induction and sacrifices the following spring bloom[^uf_hs6_lychee][^ctahr_lychee_fn2].

[^ctahr_lychee_fn2]: Zee, Yen, & Nishina (1999), UH-CTAHR F&N-2 *Growing Lychee in Hawaii* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
[^ctahr_lychee_fn29]: Paull, Chen, & Ketsa (2014), UH-CTAHR F&N-29 *Lychee Postharvest Quality-Maintenance Guidelines* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
[^uf_hs6_lychee]: Crane, Balerdi, & Maguire (2005), UF/IFAS HS6 *Lychee Growing in the Florida Home Landscape* — https://journals.flvc.org/edis/en/article/download/116068/114251
[^pmc_isenberg_2016]: Isenberg et al. (2016), *Quantification of Toxins in Soapberry Arils*, PMC5098216 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
[^pmc_sinha_2020]: Sinha et al. (2020), *Recurring Outbreak of Litchi Fruit Consumption in Muzaffarpur*, PMC7774918 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
