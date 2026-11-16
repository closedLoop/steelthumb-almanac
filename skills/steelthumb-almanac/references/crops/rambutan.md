---
type: Crop
title: "Rambutan (Nephelium lappaceum): Botanical Profile, Irrigation Induction, Diagnostics, and Safety"
status: draft
license: MIT
aliases:
  - Nephelium lappaceum
sources:
  - id: nparks_rambutan
    kind: dataset
    title: "NParks Flora & Fauna Web: Nephelium lappaceum L."
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3042
  - id: grin_rambutan
    kind: dataset
    title: "USDA ARS GRIN-Global Accession: Nephelium lappaceum var. pallens (Hawaii)"
    resource: https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1455992
  - id: morton_rambutan
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Rambutan (Nephelium lappaceum)"
    resource: https://www.hort.purdue.edu/newcrop/morton/rambutan.html
  - id: icraf_rambutan
    kind: reference
    title: "ICRAF Agroforestree Database: Nephelium lappaceum Species Monograph"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF
  - id: uh_hilo_rambutan
    kind: extension-guide
    title: "UH Hilo Pacific Agriculture & Natural Resources: Rambutan Flower Induction & Harvesting (Kawabata et al. 2007)"
    resource: https://hilo.hawaii.edu/panr/writing.php?id=167
  - id: ctahr_fn49
    kind: extension-guide
    title: "UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_tabora_2006
    kind: study
    title: "Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees at Different Maturity Stages"
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: ctahr_pd86
    kind: extension-guide
    title: "UH-CTAHR PD-86: Corky Bark Disease of Rambutan (Combs, Nickum, and Nelson 2012)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
  - id: wur_rambutan_2008
    kind: study
    title: "WUR HORTIN-II Report: Quality of Rambutan — Pre- and Postharvest Physiology and MAP Storage (Knol et al. 2008)"
    resource: https://edepot.wur.nl/162888
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: pmc_rambutan_2022
    kind: study
    title: "Metabolomic Basis of Cold vs Room-Temperature Postharvest Browning in Rambutan 'Baoyan-7' (2022)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8991860/
  - id: pmc_melatonin_2022
    kind: study
    title: "Exogenous Melatonin Delays Pericarp Browning and Modulates Phenolic Oxidation in Rambutan (2022)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9251426/
  - id: pmc_isenberg_2016
    kind: study
    title: "Quantification of Toxins in Soapberry (Sapindaceae) Arils: Hypoglycin A and Methylenecyclopropylglycine (Isenberg et al. 2016)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
steelthumb:
  ontology_version: '0.2'
  claims:
    - id: rambutan-equatorial-climate-rule
      kind: recommendation
      statement: "Grow rambutan (Nephelium lappaceum L., Sapindaceae) strictly in humid, frost-free equatorial lowlands (0 to 600 m, mean temperatures above 22 to 27 C, >=1,800 to 3,000 mm annual rainfall, pH 5.0 to 6.5) because brief drops to 4 C defoliate trees and dry seasons exceeding 3 months suppress vigor."
      quantity:
        property: min_mean_growing_temp
        unit: C
        value: 22
        basis: "UH Hilo & ICRAF minimum mean temperature floor for productive tropical rambutan blocks; brief 4 C defoliates"
      evidence:
        - source_id: nparks_rambutan
          relation: supports
        - source_id: grin_rambutan
          relation: supports
        - source_id: morton_rambutan
          relation: supports
        - source_id: icraf_rambutan
          relation: supports
        - source_id: uh_hilo_rambutan
          relation: supports
    - id: rambutan-graft-bud-over-seedling
      kind: recommendation
      statement: "Plant patch-budded or wedge-grafted hermaphroditic female cultivars rather than seedlings or air-layers because seedlings lose viability rapidly (dropping to 0 percent after 30 C drying or at 13 percent seed moisture), delay bearing 5 to 6 years, produce ~67 percent unproductive male trees, and air-layers suffer high potting losses."
      evidence:
        - source_id: morton_rambutan
          relation: supports
        - source_id: icraf_rambutan
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
        - source_id: fshs_tabora_2006
          relation: supports
    - id: rambutan-pollination-cultivar-split
      kind: descriptive
      statement: "Match cultivar pollen biology at planting: clones producing 100 percent functionally female hermaphrodite flowers such as 'Seematjan' require male pollinator trees (roughly 1 per 15 to 20 females), whereas mixed-flower hermaphroditic clones such as 'Seenjonja' and 'Maharlika' self-pollinate more reliably."
      evidence:
        - source_id: morton_rambutan
          relation: supports
    - id: rambutan-water-stress-floral-induction
      kind: recommendation
      statement: "Trigger synchronized rambutan panicles in the humid tropics once terminal vegetative flushes harden by withholding irrigation for 2 to 4 weeks until leaf margins slightly curl, then breaking stress with a single 10 mm irrigation event."
      quantity:
        property: dry_stress_break_irrigation
        unit: mm
        value: 10
        basis: "UH Hilo (Kawabata et al. 2007) irrigation pulse ending 2-4 week leaf-curl stress on mature terminal flushes"
      evidence:
        - source_id: uh_hilo_rambutan
          relation: supports
    - id: rambutan-corky-bark-sanitation
      kind: recommendation
      statement: "Control Dolabra nepheliae corky bark canker by pruning only in dry weather, disinfesting tools with 10 percent bleach between trees, planting rows parallel to prevailing winds, favoring tolerant cultivars like 'Gula Batu', and never intercropping with lychee or pulasan."
      evidence:
        - source_id: ctahr_pd86
          relation: supports
    - id: rambutan-spintern-browning-mechanics
      kind: recommendation
      statement: "Harvest non-climacteric rambutan at 90 percent or full color break plus soluble-solids confirmation and transfer immediately into 10 to 15 C and 90 to 95 percent RH sealed or microperforated modified-atmosphere packaging (9 to 12 percent CO2), because spinterns bear 50 to 70 permanently open stomata/mm2 unresponsive to ABA that brown within days below 80 percent RH."
      quantity:
        property: storage_humidity_target
        unit: pct
        min: 90
        max: 95
        basis: "WUR HORTIN-II & UH-CTAHR F&N-36 high-humidity chamber target preventing stomatal spintern desiccation"
      evidence:
        - source_id: wur_rambutan_2008
          relation: supports
        - source_id: ctahr_fn36
          relation: supports
        - source_id: pmc_melatonin_2022
          relation: supports
        - source_id: pmc_rambutan_2022
          relation: qualifies
    - id: rambutan-seed-toxicity-and-aril-safety
      kind: descriptive
      statement: "Raw rambutan seeds are reported as poisonous and narcotic (requiring roasting if processed for seed fat/consumption), whereas laboratory testing of commercial fresh and canned rambutan arils detected below 1.00 ug/g (below reportable limit) of both hypoglycin A and methylenecyclopropylglycine."
      evidence:
        - source_id: morton_rambutan
          relation: supports
        - source_id: pmc_isenberg_2016
          relation: supports
---

<a id="rambutan-equatorial-climate-rule"></a>**Rambutan (*Nephelium lappaceum* L.)** is an ultra-tropical evergreen Sapindaceae tree native to Peninsular Malaysia and Indonesia requiring frost-free humid lowlands (`0–600 m` elevation, mean temperature `>22–27 °C`, `82%` average RH, `1,800–3,000 mm` annual rain with a dry season `<=3 months`) and moderately acidic, well-drained soil (`pH 5.0–6.5`).[^nparks_rambutan][^grin_rambutan][^morton_rambutan][^icraf_rambutan][^uh_hilo_rambutan] Even brief cold drops to `4 °C` defoliate canopies, sharply distinguishing rambutan from cool-winter subtropical lychee and longan.[^icraf_rambutan]

## Quick Reference

| Aspect | Baseline Guidance | Source / Scope |
| --- | --- | --- |
| **Material** | Patch-budded or wedge-grafted hermaphroditic clones (`'Binjai'`, `'Rongrien'`, `'Maharlika'`, `'Seenjonja'`, `'Gula Batu'`); pair `100%` female `'Seematjan'` with `1` male per `15–20` trees; avoid `~67%`-male seedlings and fragile air-layers. | [Propagation & Establishment](../procedures/establish-rambutan.md) |
| **Site / Soil / pH** | Deep, fertile, well-drained acid soils (`pH 5.0–6.5`); windbreaks essential in exposed sites, yet orient rows parallel to prevailing breeze for bark drying (`Dolabra` control); avoid stagnant water and dry cold pockets (`<22 °C` mean). | ICRAF, UH-CTAHR `PD-86` |
| **Planting / Spacing** | `10×10 m` to `13×13 m` final orchard spacing; shade newly planted grafted trees and shelter young stems; apply mulch **clear of trunk**, and **never spray glyphosate near the drip line**. | [Establishment Guide](../procedures/establish-rambutan.md) |
| **Care / Irrigation & Pruning** | Train open-center frame; head back harvested terminal shoots immediately post-harvest (`~4` shoots, `22%` flower next cycle); induce bloom via `2–4 wk` dry stress until leaves slightly curl, then apply a single `10 mm` irrigation break. | UH Hilo, ICRAF |
| **Diagnostics / Investigate** | Check *Dolabra nepheliae* corky bark cankers (`10%` bleach tools, remove lychee/pulasan hosts), *Acrocercops cramerella* cacao pod moth (`40%` hidden aril/seed boring), anthracnose (`30%`), `100%` female blossom failure (missing male pollinator), and glyphosate root chlorosis. | Diagnostics below |
| **Harvest & Postharvest** | Non-climacteric: clip whole panicles `16–20 wk` post-anthesis (`90%` color break + TSS check); store `10–15 °C / 90–95% RH` in microperforated MAP films (`9–12% CO2` up to `16–20 d`; `>20% CO2` causes off-flavors; `<5 °C` injures commercial skin); never heat-dip `>48 °C` (`<=1 min`) or sulfite fresh fruit. | [Harvest & Postharvest](../procedures/harvest-rambutan.md) |
| **Safety / Toxins / Quarantine** | Raw seed reported poisonous/narcotic; tested edible **arils had `<1.00 ug/g` HGA and MCPG**; `SO2` fresh-fruit ban in US since `1986`; Hawaii export fruit requires `250 Gy` USDA irradiation. | Safety section below |
| **Sources & Gaps** | 13 verified HTTP 200 primary botanical, extension, postharvest MAP, pathology, and toxicology sources. | [Research Log](../sources/rambutan-research.md) |

## Propagation & Floral Sex Biology

<a id="rambutan-graft-bud-over-seedling"></a>Do not establish orchards from seed or air-layers:
- **Seedlings fail three ways**: fresh seeds are deeply **recalcitrant** (`87–95%` germination at 2 d collapses to `50–65%` at 1 wk and `0%` after `30 °C` drying, `8 h` sun, or `13%` seed moisture), seedlings wait `5–6 years` to bear, and a Philippine trial yielded `~67%` non-bearing male trees with under `5%` of females yielding worthwhile fruit.[^morton_rambutan][^icraf_rambutan]
- **Patch budding and wedge grafting outperform marcots**: while marcots lose roots and suffer heavy potting mortality in rambutan, patch budding (`82–83.6%` take) bears in `2.5–3 years`, and third-flush (`8–9 mo`) seedling rootstocks achieve `85–95%` wedge-grafting success.[^morton_rambutan][^ctahr_fn49][^fshs_tabora_2006]

<a id="rambutan-pollination-cultivar-split"></a>Confirm cultivar floral type before laying out blocks: cultivars producing `100%` functionally female hermaphrodite flowers (`'Seematjan'`) fail to set commercially unless interplanted with functional male pollinator trees (`1` male per `15–20` females), whereas clones bearing mixed female and functional pollen flowers (`'Seenjonja'`, `'Maharlika'`) pollinate within uniform blocks.[^morton_rambutan]

## Irrigation Stress Induction & Orchard Diagnostics

<a id="rambutan-water-stress-floral-induction"></a>Unlike cool-winter subtropical lychee, rambutan does **not** use winter chill; instead, UH Hilo guidance induces synchronized bloom in mature terminal flushes using `2–4 weeks` of controlled water deficit until leaf margins slightly curl, immediately broken by a single **`10 mm` irrigation pulse** (excess rain during deficit prevents stress and delays flowering).[^uh_hilo_rambutan] Mature `'Binjai'` crops take `18–20 weeks` from bloom to harvest in Hawaii (`~16 weeks` in Thailand; `105–115 d` from fruit set).[^uh_hilo_rambutan][^icraf_rambutan]

- <a id="rambutan-corky-bark-sanitation"></a>**Rough, swollen cracked bark cankers & branch dieback (*Dolabra nepheliae*)**: Disinfest saws and loppers in `10%` household bleach between trees, restrict pruning to dry periods, keep tree rows aligned with prevailing winds for rapid bark drying, select tolerant cultivars (`'Gula Batu'` in Puerto Rico), and **never intercrop rambutan with lychee or pulasan** (which harbor *D. nepheliae*).[^ctahr_pd86]
- **Unblemished fruit hiding bored seed cavities**: *Acrocercops cramerella* (cacao pod moth) larvae tunnel into developing fruit up to `40%` incidence without obvious surface rot, while anthracnose causes up to `30%` pre-/postharvest fruit loss—sanitation pruning and clean orchard floors reduce inoculum.[^icraf_rambutan]
- **Herbicide dieback / root scorch**: Shallow feeder roots under the canopy are acutely injured if **glyphosate** contacts bark, root suckers, or soil near the drip line—use mulch or mechanical mowing instead.[^icraf_rambutan]

## Spintern Stomatal Biology & Browning Conflict

<a id="rambutan-spintern-browning-mechanics"></a>Fresh rambutan deteriorates faster than lychee or longan because the long flexible pericarp spinterns carry **`50–70` stomata per `mm²`** that remain permanently open even when exposed to abscisic acid (ABA).[^wur_rambutan_2008] Below `80% RH`, transpirational water loss dehydrates spinterns rapidly, rupturing membranes so polyphenol oxidase (PPO) and peroxidase (POD) oxidize phenolics into blackened hair tips within `2–4 days` at ambient `25–30 °C` (`4–6 d` max shelf life).[^wur_rambutan_2008][^pmc_melatonin_2022]

**Temperature conflict to preserve**: Commercial extension and WUR manuals recommend **`10–15 °C` (`90–95% RH`)** in microperforated or MAP PVC/PVDC/LLDPE films (`9–12% CO2` reaching `16–20 days`, strictly avoiding `>20% CO2` off-flavors), warning that `<5 °C` triggers chilling pericarp browning; meanwhile, metabolomic experiments on `'Baoyan-7'` tested `5 °C` (`85% RH`) cold-room shifts against `25 °C` controls (`PMC8991860`).[^wur_rambutan_2008][^ctahr_fn36][^pmc_rambutan_2022] Treat `10 °C / 90–95% RH` as the safe commercial baseline until cultivar-specific `<8 °C` tolerance is verified.[^wur_rambutan_2008][^ctahr_fn36]

## Food Safety, Quarantine & Seed Precaution

<a id="rambutan-seed-toxicity-and-aril-safety"></a>Unlike unripe muzaffarpur lychee, chemical assay of commercial dried/fresh and canned rambutan arils confirmed `<1.00 ug/g` (below limit of reportable level) for **both hypoglycin A (HGA) and MCPG**.[^pmc_isenberg_2016] However, **raw rambutan seeds are reported to be poisonous and narcotic** and must not be eaten raw (only roasted/processed in traditional fat or snack use).[^morton_rambutan] Never use sulfur dioxide on fresh rambutan (banned by US FDA on fresh produce since `1986`), and apply `250 Gy` USDA irradiation only where Hawaii/export quarantine mandates.[^wur_rambutan_2008]

## Linked Procedures & Resources

- [Propagate, Establish, and Irrigate-Induce Rambutan](../procedures/establish-rambutan.md) — Patch budding, wedge grafting, spacing, glyphosate exclusion, post-harvest shoot tipping, and `2–4 wk` stress induction.
- [Harvest, MAP-Pack, and Store Rambutan](../procedures/harvest-rambutan.md) — Maturity checks, panicle clipping, `<=48 °C` heat-dip ceiling, `90–95% RH` MAP films, and chilling limits.
- [Rambutan Research Source Log](../sources/rambutan-research.md) — Full list of inspected HTTP 200 primary sources.

[^nparks_rambutan]: [NParks Flora & Fauna Web: Nephelium lappaceum L.](https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3042)
[^grin_rambutan]: [USDA ARS GRIN-Global: Nephelium lappaceum var. pallens](https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?id=1455992)
[^morton_rambutan]: [Morton (1987) Fruits of Warm Climates: Rambutan](https://www.hort.purdue.edu/newcrop/morton/rambutan.html)
[^icraf_rambutan]: [ICRAF Agroforestree Database: Nephelium lappaceum](https://apps.worldagroforestry.org/treedb/AFTPDFS/Nephelium_lappaceum.PDF)
[^uh_hilo_rambutan]: [UH Hilo PANR: Rambutan Flower Induction & Harvesting](https://hilo.hawaii.edu/panr/writing.php?id=167)
[^ctahr_fn49]: [UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf)
[^fshs_tabora_2006]: [Tabora & Atienza (2006) Wedge Grafting of Tropical Fruit Trees](https://journals.flvc.org/fshs/en/article/download/86066/82982/0)
[^ctahr_pd86]: [UH-CTAHR PD-86: Corky Bark Disease of Rambutan](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf)
[^wur_rambutan_2008]: [WUR HORTIN-II: Quality of Rambutan](https://edepot.wur.nl/162888)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^pmc_rambutan_2022]: [Metabolomic Basis of Cold vs Room-Temp Browning in Rambutan 'Baoyan-7'](https://pmc.ncbi.nlm.nih.gov/articles/PMC8991860/)
[^pmc_melatonin_2022]: [Exogenous Melatonin Delays Pericarp Browning in Rambutan](https://pmc.ncbi.nlm.nih.gov/articles/PMC9251426/)
[^pmc_isenberg_2016]: [Isenberg et al. (2016) Hypoglycin A & MCPG in Sapindaceae Arils](https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/)
