---
type: Procedure
title: 'Care, misty humidity control, ventilation, and mold prevention for wood ear mushrooms'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/wood-ear.md
  claims:
    - id: care-wea-fruiting-humidity-light
      kind: recommendation
      statement: 'Maintain misted fruiting relative humidity at 85 to 90 percent for slit sawdust bags (raising to 95 percent RH if forcing outdoor logs indoors) alongside 22 to 28 degrees C temperature, active ventilation, and light (such as 2000 lux on a 12-hour photoperiod) so gelatinous ears hydrate without turning mushy or stalling under high CO2.'
      quantity:
        property: indoor_bag_fruiting_temperature
        min: 22
        max: 28
        unit: degC
      evidence:
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: supports
        - source_id: fieldforest_wood_ear_log
          relation: qualifies
    - id: care-wea-shed-vs-open-air
      kind: descriptive
      statement: 'Shed-type hanging bag cultivation yields superior fruiting quality compared with open-air ground-swing beds or small arches, while primary mycelial invasive molds (Trichoderma, Penicillium, Aspergillus, Neurospora, Alternaria, and Mucor) are controlled through thorough substrate sterilization (121 C) and swift removal of contaminated blocks.'
      evidence:
        - source_id: pmc_heimuer_review
          relation: supports
    - id: care-wea-log-irrigation-overwinter
      kind: recommendation
      statement: 'Supply outdoor hardwood logs with 1 inch of combined rain or overhead irrigation per week (accepting that cold-hardy Auricularia mycelium survives winter freezing and naturally pauses and resumes between wet cool weather cycles) while keeping logs raised off bare soil.'
      quantity:
        property: weekly_log_moisture_target
        value: 1
        unit: inch_per_week
      evidence:
        - source_id: fieldforest_wood_ear_log
          relation: supports
    - id: care-wea-fruiting-disorder-triage
      kind: descriptive
      statement: 'Scout developing fruiting bags for invasive mycelial mold patches (green Trichoderma/Penicillium/Aspergillus, fast orange-pink Neurospora, dark Mucor/Alternaria) versus environmental fruiting defects ("red ears", distorted malformed ears, and bacterial/physiological "rotten ears"), adjusting misting cadence and air exchange rather than misting stagnant warm rooms.'
      evidence:
        - source_id: pmc_heimuer_review
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: qualifies
sources:
  - id: pmc_cornea_bag
    title: 'PMC9942997: Modeling cultivation substrate of Auricularia cornea Native to Iran'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/'
  - id: pmc_hybrid_auricularia
    title: 'PMC10643175: Interspecies hybridization between Auricularia cornea and Auricularia heimuer'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/'
  - id: pmc_heimuer_review
    title: 'PMC9685806: Research progress of Auricularia heimuer on cultivation physiology and molecular biology'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/'
  - id: fieldforest_wood_ear_log
    title: 'Field and Forest Products: How to Grow Wood Ear Mushrooms on Logs'
    resource: 'https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/'
---

This care and environmental management procedure applies to **[wood ear mushrooms (*Auricularia* spp.)](../crops/wood-ear.md)** (cultivated basidiomycete fungi fruiting bodies rather than true plants).

## Purpose

Keep exposed gelatinous *Auricularia* fruiting bodies hydrated and expanding under dense mist (`85–95% RH`) without letting stagnant moisture trigger distorted or rotten ears, hang/orient bags cleanly to minimize soil splash, and sustain multi-year outdoor logs through dry spells and freezes.[^pmc_cornea_bag][^pmc_heimuer_review][^fieldforest_wood_ear_log]

## Prerequisites

- Fine misting/fogging capability plus clean filtered fresh air exchange and `~2000 lux` day/night lighting in indoor fruiting rooms or hanging sheds.[^pmc_cornea_bag][^pmc_hybrid_auricularia][^pmc_heimuer_review]
- Shaded racking/pallets, rain gauge or timer sprinkler, and bird/woodpecker exclusion netting for outdoor log yards.[^fieldforest_wood_ear_log]

## Steps

### 1. Manage Misted Pinning, Ventilation & Light (`Indoor / Hanging Sheds`)
- **Choose shed-type hanging layouts where feasible:** Among Chinese production systems (`open-air ground-swing`, `small arch`, and `shed-type hanging bag`), shed-type hanging bags consistently produce cleaner, higher-quality *Auricularia heimuer* than ground-level beds exposed to dirt splash.<a id="care-wea-shed-vs-open-air"></a>[^pmc_heimuer_review]
- **Balance mist (`85–90% RH`) with airflow & light:** Once slits/V-pores open, run foggers or fine intermittent misting to hold **`85–90% RH`** at **`22–28 C`** (`~72–82 F` fruiting zone; `PMC9942997` cooled bags `15–20 C` 3 days first) with **`2000 lux` (`12 h on/off`) light** and steady fresh ventilation.<a id="care-wea-fruiting-humidity-light"></a>[^pmc_cornea_bag][^pmc_hybrid_auricularia] *Auricularia* clusters shrivel leathery-hard when air dries out, yet suffocate or soften into "rotten ears" if continuously wet with zero air exchange.[^pmc_heimuer_review][^pmc_hybrid_auricularia]

### 2. Irrigate & Protect Outdoor Logs Year-Round
- **Maintain `1 inch/week` during active seasons:** Supplement rainfall so outdoor hardwood logs receive **`1 inch` of water per week** while resting elevated off damp soil in full shade.<a id="care-wea-log-irrigation-overwinter"></a>[^fieldforest_wood_ear_log]
- **Forcing indoor logs (`95% RH`) & overwintering:** Wood ear colonizes logs more slowly than oyster or shiitake mushrooms, naturally stalling during drought and rebounding once cool rainy weather returns; winter freezing will not kill established log mycelium outdoors, and colonized logs moved inside for winter forcing require **`95% RH`** to hydrate clean ears.[^fieldforest_wood_ear_log] Check woodpecker netting periodically to keep birds from excavating plugged wax sites.[^fieldforest_wood_ear_log]

### 3. Inspect Bags & Clusters Cleanly (Diagnostic Triage)
Isolate defective bags outside the fruiting shed before sporulation spreads:<a id="care-wea-fruiting-disorder-triage"></a>[^pmc_heimuer_review]

| Observation | Likely Cause | Response |
| --- | --- | --- |
| Green, blue-green, black, or bright orange-pink cottony mold patches inside bag (*Trichoderma*, *Penicillium*, *Aspergillus*, *Neurospora*, *Alternaria*, *Mucor*) | Incomplete `121 C` autoclave cycle, seam/filter tear, or unsterile spawn transfer | **Do not slit** near clean bags—seal and discard/compost far off-site; verify steam-cycle center time (`90–120 min`) [^pmc_heimuer_review][^pmc_cornea_bag] |
| **"Red ears"**, curled distorted ears, or slimy **"rotten ears"** | Excess stagnant surface water, high temperature/CO2 accumulation, or fluctuating humidity (`pathophysiology not fully resolved`, *A. heimuer* review) | Trim slimy/spoiled clusters immediately, improve shed airflow between mist cycles, widen shed overhang ventilation [^pmc_heimuer_review][^pmc_hybrid_auricularia] |
| **Hard leathery brittle ears** stalling halfway on log/bag | Ambient humidity dropped below `~80–85%` or missed weekly log rain (`<1 in/wk`) | Gently mist/soak outdoor logs or restore `85–90% RH` fog cycles; avoid pruning partially dry healthy pins—many re-plump after rewetting [^pmc_cornea_bag][^fieldforest_wood_ear_log] |
| Zero primordia at `>25 days` after V-pore slitting (experimental hybrids/degenerate spawns) | Sterile/degenerated dikaryon or strain mismatch | Cull non-productive bags so floor space stays clean [^pmc_hybrid_auricularia][^pmc_heimuer_review] |

## Follow-up

Collect mature clusters at crisp resilient thickness before drying out or softening per [Harvest, Drying, Safe Rehydration & Gyromitra Separation](../procedures/harvest-wood-ear.md).

## Limits

- Unlike *Agaricus* beds, **never apply chemical dips/hypochlorite directly to open gelatinous wood ear bags or over-salt logs**, and do not bury sawdust blocks outdoors mixed into raw compost expecting garden-bed fruiting like *A. subrufescens*.[^pmc_heimuer_review][^fieldforest_wood_ear_log]

## Footnotes

[^pmc_cornea_bag]: Jahedi et al. (2023) — *Modeling cultivation substrate of Auricularia cornea Native to Iran* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/`).
[^pmc_hybrid_auricularia]: Qian et al. (2023) — *Interspecies hybridization between Auricularia cornea and Auricularia heimuer* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/`).
[^pmc_heimuer_review]: Zhang & Wang (2022) — *Research progress of Auricularia heimuer on cultivation physiology and molecular biology* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/`).
[^fieldforest_wood_ear_log]: Field & Forest Products — *How to Grow Wood Ear Mushrooms on Logs* (`https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/`).
