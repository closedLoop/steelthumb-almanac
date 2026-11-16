---
type: Procedure
title: Establish Yellow Gentian
description: 'Sourcing Annex V-compliant seed, breaking dormancy via 60–90 d cold stratification at 1–2 °C, raising 2-year outdoor winter nursery crowns, deep-tilling permeable cambisol/loam, transplanting at 50–70 × 20 cm, and managing early weed/water stress.'
status: draft
sources:
- id: radanovic-2013
  title: 'Possibilities for Establishment of Seedlings of Yellow Gentian (Gentiana lutea L.) Using Different Cultivation Methods (Radanović et al., 2013)'
  resource: https://scindeks-clanci.ceon.rs/data/pdf/1821-3944/2013/1821-39441303013R.pdf
- id: iadk-gentian
  title: 'Gentiana – Gentiana lutea L. Cultivation Guide — Initiative for Agricultural Development of Kosovo (IADK)'
  resource: https://iadk.org/en/news/gentiana-gentiana-lutea-l
- id: pmc7210811-germination
  title: 'Seed Germination Ecology of Gentiana lutea: Cold Stratification and Warm Inhibition (PMC7210811)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7210811/
- id: pmc4106047-conservation
  title: 'In Vitro Propagation and Conservation of Gentiana lutea (PMC4106047)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4106047/
- id: sobral-2015-annex-v
  title: 'Conservation Status and Habitats Directive Annex V Listing of Gentiana lutea — Sobral et al. (2015), PLOS ONE'
  resource: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132522
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/yellow-gentian.md
  claims:
  - id: cultivated-seed-and-cold-stratification
    kind: recommendation
    statement: 'Source verified cultivated seed (respecting EU Habitats Directive Annex V bans on unregulated wild harvest), account for ~30% hollow seed weight, and moist-stratify for >=60–90 days near 1–2 °C (or winter snow-sow in open outdoor beds) rather than warm sowing at 25–30 °C or relying routinely on GA3.'
    quantity:
      property: cold_stratification_days
      unit: d
      min: 60
      max: 90
      basis: 'PMC7210811 >=60–90 d at 1±1 °C alongside IADK 70–75 d at ~2 °C schedule'
    evidence:
    - source_id: sobral-2015-annex-v
      relation: supports
      locator: EU Habitats Directive Annex V cultivated-origin requirement
    - source_id: pmc7210811-germination
      relation: supports
      locator: '>=60–90 d stratification at 1±1 °C and 25–30 °C inhibition'
    - source_id: iadk-gentian
      relation: supports
      locator: ~30% hollow seed allowance and 70–75 d moist cold schedule
    - source_id: pmc4106047-conservation
      relation: supports
      locator: GA3 off-type cautions vs cold-stratified propagation
  - id: two-year-nursery-crown-protocol
    kind: recommendation
    statement: 'Never direct-seed field plots; grow cold-stratified seedlings for 2 full seasons in open winter nursery beds (targeting 195–243 plants/m², ~4.9 g fresh root, 10.8 cm root length, and 1.2 cm root collar) to eliminate winter frost-heave and >30 °C summer die-off seen in 1-year plantlets while avoiding overly forked 3-year crowns.'
    quantity:
      property: transplant_crown_age
      unit: yr
      value: 2
      basis: 'Optimal Radanović et al. (2013) 2-year open winter-bed seedling standard outperforming 1-yr and 3-yr stock'
    evidence:
    - source_id: radanovic-2013
      relation: supports
      locator: Direct-seeding failure and 2-yr (~4.9 g / 1.2 cm collar) survival vs 1-yr frost heave
  - id: deep-field-transplant-weeding-watering
    kind: recommendation
    statement: 'Prepare weed-free, deeply tilled aerated loam/cambisol after cereals (pH <=6.5–6.7 recommended in managed mountain beds), transplant in early autumn or following spring at 50–70 cm between rows × ~20 cm in-row, irrigate consistently through Year 1 post-transplant, and cultivate or hand-weed 3–5 times yearly until closed canopies establish.'
    quantity:
      property: in_row_spacing
      unit: cm
      value: 20
      basis: 'IADK field layout 50–70 cm inter-row × 20 cm in-row (~50,000–100,000 plants/ha)'
    evidence:
    - source_id: iadk-gentian
      relation: supports
      locator: Deep pre-crop cereal rotation, 50–70 × 20 cm layout, 3–5x/yr weeding, and Year-1 irrigation
    - source_id: radanovic-2013
      relation: supports
      locator: Cambisol pH 5.6–6.7 tolerance and heat-drought survival sensitivity
---

# Establish Yellow Gentian

This procedure applies to [Yellow Gentian](../crops/yellow-gentian.md) (*Gentiana lutea* L.) raised cleanly from legal cultivated seed into a `5–7+ year` commercial or garden root stand.

## Step 1 — Source cultivated seed and break dormancy cold

<a id="cultivated-seed-and-cold-stratification"></a>Never dig wild crowns or strip protected alpine stands—*Gentiana lutea* sits on **EU Habitats Directive Annex V** and carries national collection bans[^sobral-2015-annex-v]. Follow these nursery steps:
1. **Adjust seed weights for blanks:** Fresh cultivated lots average `0.82–0.88 g` per `1,000` seeds (up to `1.3 g`), with roughly **`30%` hollow/undeveloped winged achenes**[^iadk-gentian].
2. **Moist cold stratification (`>=60–90 d`):** Mix clean seed into damp sand/peat or place in winter outdoor seedbeds under snow cover (January–April), holding near **`1–2 °C` for `60–90 days`** (`0–30 d` leaves dormancy intact, and holding sown trays at **`25–30 °C` actively blocks germination**)[^pmc7210811-germination][^iadk-gentian]. Avoid relying routinely on `200 ppm GA3` (`24 h`) unless laboratory-validated, as GA3 can produce off-type seedlings[^pmc4106047-conservation].
3. **Germinate cool & shallow:** Sow chilled seed thinly with only **`a few mm` grit cover** and sprout near **`18–20 °C`** (`18 °C` day / `12 °C` night preferred after emergence; initial germination starts in `10–14 d`)[^iadk-gentian].

## Step 2 — Raise robust 2-year outdoor nursery crowns

<a id="two-year-nursery-crown-protocol"></a>Direct field seeding fails under field weeds and crusting, and transplanting tiny **1-year** spring plantlets (`~1.5 g` root) into open soil leads to heavy **winter frost heaving** and **`>30 °C` summer losses**[^radanovic-2013]. Instead:
- Grow seedlings for **2 full years** in open winter-sown nursery beds thinned to roughly **`195–243 plants/m²`**, protecting from weed smothering[^radanovic-2013].
- Dig dormant grading-ready **2-year crowns** averaging **`~4.9 g` fresh root**, **`10.8 cm` length**, and **`1.2 cm` root collar diameter**—avoid holding plants to Year `3` (`15.6 g`) when thick twisted taproots become difficult to set straight at transplanting[^radanovic-2013].

## Step 3 — Deep soil prep, spacing, Year-1 water, and weeding

<a id="deep-field-transplant-weeding-watering"></a>Follow a clean cereal pre-crop so perennial rhizomatous weeds are eliminated ahead of a `5+ year` stand[^iadk-gentian]:
1. **Deep tillage:** Subsoil/plough deeply (autumn plowing left weathered over winter for spring planting, or immediate pre-plant preparation for autumn planting) in loose, permeable, non-stony soil (`mountain cambisol pH ~5.6–6.7` or well-aerated cool loam; `IADK` targets **`pH <=6.5`** and high elevation `>1,100 m` for peak `amarogentin`)[^iadk-gentian][^radanovic-2013].
2. **Transplant layout:** Set 2-year crowns vertically without J-rooting at **`50–70 cm` between rows × `~20 cm` in-row** (`50,000–100,000 plants/ha`) in early autumn or early spring[^iadk-gentian].
3. **Protect Year-1 shallow roots:** Irrigate regularly throughout **Year 1** post-transplant until deep taproots anchor downward (`water stress severely stunts Year-1 crowns`), and weed carefully **`3–5 times/year`** during the slow-rosette Years `1–3`[^iadk-gentian].

[^radanovic-2013]: Establishment of Gentiana lutea Seedlings — Radanović et al. (2013) — [scindeks-clanci.ceon.rs](https://scindeks-clanci.ceon.rs/data/pdf/1821-3944/2013/1821-39441303013R.pdf)
[^iadk-gentian]: Gentiana – Gentiana lutea L. Cultivation Guide — IADK — [iadk.org](https://iadk.org/en/news/gentiana-gentiana-lutea-l)
[^pmc7210811-germination]: Seed Germination Ecology of Gentiana lutea — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7210811/)
[^pmc4106047-conservation]: Conservation and Propagation of Gentiana lutea — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC4106047/)
[^sobral-2015-annex-v]: Habitats Directive Annex V Listing of Gentiana lutea — Sobral et al. (2015) — [journals.plos.org](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132522)
