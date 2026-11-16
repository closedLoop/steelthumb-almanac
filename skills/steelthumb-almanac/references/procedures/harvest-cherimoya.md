---
type: Procedure
title: 'Harvest, Ripen, and Store Cherimoya (Annona cherimola)'
description: 'Firm pale-green harvest maturity cues, avoidance of GA3 cracking, ambient 3-to-4-day climacteric softening, chilling-injury cold threshold, and strict toxic-seed exclusion for cherimoya.'
status: draft
sources:
  - id: ucanr-cherimoya
    title: 'UC ANR Cooperative Extension Ventura County: Cherimoya'
    resource: https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya
  - id: morton-cherimoya
    title: 'Morton (1987) Fruits of Warm Climates: Cherimoya'
    resource: https://hort.purdue.edu/newcrop/morton/cherimoya.html
  - id: pmc-cherimoya-chilling
    title: 'Medina-Santamarina et al. (2023): Chilling Injury and Cold Storage Limits in Cherimoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/
  - id: icraf-cherimola
    title: 'ICRAF Agroforestree Database 4.0: Annona cherimola'
    resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF
  - id: pmc-mex-annona
    title: 'Hernández Fuentes et al. (2022): Fruit Annonaceae in Mexico — Agronomy, Nutrition, and Acetogenins'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cherimoya.md
  claims:
    - id: cherimoya-firm-harvest-cue
      kind: recommendation
      statement: 'Clip cherimoya with short stems while fruit is full-grown and still firm as skin shifts from dark green to pale light-green or yellowish-tan (around 36 N/mm firmness in Fino de Jete), rather than letting fruit soften on the branch; avoid experimental gibberellic acid (GA3) sprays that promote deep pre-harvest cracking.'
      applicability:
        conditions: 'Commercial and home-orchard harvest across winter-spring California or autumn-winter Mediterranean seasons.'
      evidence:
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Firm greenish-tan February-April harvest cue'
        - source_id: pmc-cherimoya-chilling
          relation: supports
          locator: 'Harvest firmness (~36.45 N/mm) before climacteric drop (<10 N/mm)'
        - source_id: morton-cherimoya
          relation: supports
          locator: 'Stem-clipping and GA3 deep-cracking hazard'
    - id: cherimoya-room-ripening-window
      kind: descriptive
      statement: 'Picked mature cherimoya completes fast climacteric softening in 3 to 4 days at warm room temperature (roughly 20 degrees C), shifting to custard texture as aroma esters surge and sugar content rises.'
      applicability:
        conditions: 'Mature-green harvested fruit held at ambient room temperature (~20 C).'
      quantity:
        property: ambient_ripening_duration
        unit: days
        min: 3
        max: 4
      evidence:
        - source_id: morton-cherimoya
          relation: supports
          locator: '3-4 d ambient room softening'
        - source_id: pmc-cherimoya-chilling
          relation: supports
          locator: 'Fast softening at 20 C to <10 N/mm'
    - id: cherimoya-chilling-threshold-conflict
      kind: recommendation
      statement: 'Hold unripe cherimoya strictly above the chilling-injury zone: UC ANR sets a conservative minimum above 10 degrees C (50 degrees F), while controlled trials on Fino de Jete place cultivar-dependent cold tolerance at 8 to 15 degrees C (with 7 degrees C triggering peel browning and membrane ion leakage unless eased by 3-6 kPa CO2 + 3 kPa O2 controlled atmosphere).'
      applicability:
        conditions: 'Cold storage prior to final ripening.'
      quantity:
        property: chilling_injury_damage_temp
        unit: degC
        value: 7
      evidence:
        - source_id: ucanr-cherimoya
          relation: qualifies
          locator: 'Do not store below 50 F (10 C)'
        - source_id: pmc-cherimoya-chilling
          relation: supports
          locator: '7 C chilling injury vs 8-15 C safe band and CA storage'
    - id: cherimoya-discard-seeds-prepare
      kind: recommendation
      statement: 'Scoop custard flesh while removing and discarding every hard black seed intact before eating, blending, or straining puree; prevent crushed seed dust or juice from contacting eyes, and do not brew Annona leaf teas or seed remedies.'
      applicability:
        conditions: 'All culinary, juice, ice-cream, and domestic handling steps.'
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Ocular blindness risk from crushed seeds and alkaloid toxicity'
        - source_id: pmc-mex-annona
          relation: supports
          locator: 'Bullatacin and annonacin presence across Annona tissues'
        - source_id: pmc-cap-dose
          relation: supports
          locator: 'Warning against herbal Annonaceae leaf teas and chronic excess'
---
# Harvest, Ripen, and Store Cherimoya

Follow these maturity, ripening, cold-chain, and seed-safety steps for [Cherimoya](../crops/cherimoya.md).

<a id="cherimoya-firm-harvest-cue"></a>
## 1. Harvest Firm at Mature Pale-Green Stage

1. Monitor maturing fruit in late autumn through spring (e.g., February–April in coastal southern California): harvest when scales flatten/smooth slightly and deep dark-green skin lightens to **pale green or pale greenish-tan/yellow**, while flesh remains **rock-firm** (`~36 N/mm` puncture resistance in commercial Spanish `'Fino de Jete'`).[^ucanr-cherimoya][^pmc-cherimoya-chilling]
2. **Clip with short stem stubs** rather than tearing from branches, and handle in single padded layers because rough carpels bruise brown at the slightest impact.[^morton-cherimoya][^pmc-cherimoya-chilling]
3. Skip experimental gibberellic acid (`GA₃`) parthenocarpy sprays; Morton notes `GA₃`-treated seedless fruit frequently splits deeply on the tree before reaching market maturity.[^morton-cherimoya]
4. Inspect harvested skins for tiny round emergence holes from **seed borers (*Bephrata* / *Bephratelloides*)**, fruit fly stings (*Anastrepha* / *Ceratitis*), or dry dark fungal spots, culling damaged fruit promptly.[^icraf-cherimola]

<a id="cherimoya-room-ripening-window"></a>
## 2. Ambient Climacteric Ripening (3–4 Days)

1. Hold firm harvested fruit out of direct sun at **~20 °C (68–72 °F)**; cherimoya exhibits a steep climacteric respiratory and ethylene surge, softening to yielding custard consistency (`<10 N/mm`) within **3 to 4 days**.[^morton-cherimoya][^pmc-cherimoya-chilling][^pmc-mex-annona]
2. Fruit is eating-ripe when gentle thumb pressure near the stem end indents slightly without cracking open.

<a id="cherimoya-chilling-threshold-conflict"></a>
## 3. Cold Storage Limits (Prevent Chilling Browning)

Unripe cherimoya is chilling-sensitive and turns gray-black inside or fails to soften flavorfully if chilled too hard:
- **Conservative home/extension rule (`UC ANR`):** Do **not** store unripe fruit below **10 °C (50 °F)**.[^ucanr-cherimoya]
- **Cultivar-resolved physiological range (`Medina-Santamarina et al. 2023`):** Safe cold storage spans **8 to 15 °C** depending on cultivar, whereas **7 °C** causes severe peel browning and electrolyte leakage unless paired with **3–6 kPa CO₂ + 3 kPa O₂** controlled atmosphere or short `20% CO₂` pre-treatment.[^pmc-cherimoya-chilling]
- **Fully ripe fruit:** Eat promptly or chill briefly only after fully softened to slow over-ripening.

<a id="cherimoya-discard-seeds-prepare"></a>
## 4. Safe Flesh Separation & Seed Disposal

1. Halve ripe fruit lengthwise and scoop creamy flesh out with a spoon, **removing and discarding every glossy black seed whole** — **never bite, mill, or high-speed blend whole fruit with seeds**, which contain emetic alkaloids plus **annonacin** and **bullatacin**.[^icraf-cherimola][^ucanr-cherimoya][^pmc-mex-annona]
2. Keep crushed seeds away from hands-to-eyes; ICRAF documents blindness/severe keratitis from crushed *A. cherimola* seed contact with eyes.[^icraf-cherimola]
3. **Avoid *Annona* leaf infusions, bark decoctions, or seed supplements** given cumulative acetogenin complex-I neurotoxicity links observed in clinical cohorts.[^pmc-mex-annona][^pmc-cap-dose]

## References

[^ucanr-cherimoya]: UC ANR Cooperative Extension Ventura County — Cherimoya (https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya)
[^morton-cherimoya]: Morton (1987), *Fruits of Warm Climates* — Cherimoya (https://hort.purdue.edu/newcrop/morton/cherimoya.html)
[^pmc-cherimoya-chilling]: Medina-Santamarina et al. (2023), *Frontiers in Plant Science* — Chilling injury and CA storage of cherimoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/)
[^icraf-cherimola]: ICRAF Agroforestree Database 4.0 — *Annona cherimola* (https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF)
[^pmc-mex-annona]: Hernández Fuentes et al. (2022), *Plants* — Mexican *Annona* agronomy and acetogenins (https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae exposure and atypical parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)
