---
type: Procedure
title: 'Establish Kava (Piper methysticum)'
description: 'Propagating sterile Noble kava cultivars via woody mid-stem node cuttings, shading, windbreaks, nematode-safe spacing, and disease/false-kava screening.'
status: draft
sources:
  - id: ctahr_fn72
    title: 'UH CTAHR F_N-72: Cultivation of Awa (Piper methysticum) in Hawaii'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf'
  - id: ctahr_pd28
    title: 'UH CTAHR PD-28: Kava Dieback and Root Rot'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf'
  - id: ctahr_pd66
    title: 'UH CTAHR PD-66: Phoma Shot Hole of Awa (Kava)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf'
  - id: ctahr_bio4
    title: 'UH CTAHR BIO-4: Micropropagation of Awa (Piper methysticum)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/bio-4.pdf'
  - id: spc_kava
    title: 'SPC: Pacific Kava — A Producer Guide'
    resource: 'https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf'
  - id: harc_awa
    title: 'Hawaii Agriculture Research Center (HARC): Awa Propagation and Harvest Poster'
    resource: 'https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf'
  - id: nelson_agroforestry
    title: 'Agroforestry.net: Piper methysticum (Kava) Specialty Crop Profile'
    resource: 'https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf'
  - id: kisc_false_kava
    title: 'Kauai Invasive Species Committee (KISC): False Kava (Piper auritum) Identification'
    resource: 'https://www.kauaiisc.org/pests/false-kava/'
  - id: tari_2026
    title: 'Dry Kava Quality Control: Chemotypes, Flavokavain B, Acetonic Absorbance, and Oven Moisture Validation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kava.md
  claims:
    - id: establish-kava-noble-true-type-screening
      kind: recommendation
      statement: 'Source verified Noble mother stock (FKB <0.2% w/w; Codex 400 nm absorbance <=0.9) free of Cucumber Mosaic Virus dieback symptoms, confirm palmate leaf veins without safrole anise smell to exclude invasive false kava (Piper auritum), and prefer dark-stemmed Phoma-tolerant cultivars (such as Hawaiian Nene) over susceptible green-stemmed clones in wet monocrops.'
      evidence:
        - source_id: tari_2026
          relation: supports
          locator: 'Noble chemotype and FKB <0.2% verification'
        - source_id: kisc_false_kava
          relation: supports
          locator: 'False kava P. auritum exclusion key'
        - source_id: ctahr_pd28
          relation: supports
          locator: 'CMV dieback and vector rogueing'
        - source_id: ctahr_pd66
          relation: supports
          locator: 'Phoma shot hole cultivar resistance table (Nene vs Mapulehu)'
    - id: establish-kava-woody-midstem-node-prep
      kind: recommendation
      statement: 'Select woody mature 2-3 year mid-stem canes >=12 mm (1/2 in) diameter on the day of root harvest (cutting stems 2-4 weeks early reduces kavalactone yield ~15-17%), optionally pre-prune top nodes 2 weeks prior to swell buds, strip all leaves and lateral branches, sterilize blades between clumps, and discard soft apical top two nodes.'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: '>=12 mm stem gauge, top-2-node discard, pre-pruning, same-day cutting, tool sanitation'
        - source_id: spc_kava
          relation: supports
          locator: '2-3 yr woody mid-stem cuts near node without lateral branches'
    - id: establish-kava-nursery-shading-time
      kind: recommendation
      statement: 'Root 1-node cuttings in clean sphagnum moss or 1:1 perlite:vermiculite under 60-80% shade for 2.5-3 months until ready for field transplanting (or use micropropagated clean plantlets per CTAHR BIO-4, or lay 3-node cuttings horizontally 2.5 cm deep), then harden to ~30% field shade.'
      quantity:
        property: nursery-propagation-duration
        min: 2.5
        max: 3.0
        unit: months
        basis: 'single-node cutting rooting period to field transplant size in sphagnum/mist nursery'
      evidence:
        - source_id: harc_awa
          relation: supports
          locator: '2.5-3 month sphagnum moss single-node nursery workflow'
        - source_id: ctahr_fn72
          relation: supports
          locator: '1-node vs 3-node 2.5 cm trench planting and 60-80% to 30% shade transition'
        - source_id: ctahr_bio4
          relation: qualifies
          locator: 'MS tissue culture option for clean clonal stock'
    - id: establish-kava-spacing-nematode-beds
      kind: recommendation
      statement: 'Set plants in loose, porous, well-drained pH 5.5-6.5 loam mounds or raised nematode-excluding 3:2 compost:cinder mesh containers spaced 1.2-1.8 x 1.8 m (4-6 x 6 ft) for hand digging, 2.4-3.0 m (8-10 ft) for backhoe harvest, or 10,000 -> 5,000 -> 2,500 plants/ha in sequential Pacific agroforestry thinning, sheltered by windbreaks 3.0-4.5 m away.'
      quantity:
        property: hand-harvest-spacing
        min: 1.2
        max: 1.8
        unit: m
        basis: 'within-row spacing (4-6 ft) for hand-harvested monocrops (rows ~1.8 m / 6 ft apart)'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Hand vs backhoe spacing, 3:2 compost:cinder mesh cages, windbreaks, moderate fertility'
        - source_id: nelson_agroforestry
          relation: supports
          locator: 'pH 5.5-6.5 friable organic-rich site'
        - source_id: spc_kava
          relation: qualifies
          locator: 'Vanuatu sequential thinning density (10,000 -> 5,000 -> 2,500 plants/ha)'
        - source_id: ctahr_pd28
          relation: supports
          locator: 'Pythium drainage control and Meloidogyne clean-media/soil assay'
---

# Establish Kava (*Piper methysticum*)

This establishment procedure applies to [Kava](../crops/kava.md) and details mother-plant verification, woody stem-node cutting preparation, shade hardening, and nematode/disease prevention.

## 1. Cultivar Verification & Clean Mother-Stock Screening

<a id="establish-kava-noble-true-type-screening"></a>Before taking a single cutting:

- **Confirm Noble genetics:** Propagate only verified **Noble** cultivars (`FKB < 0.2%`, kavain-dominant chemotypes such as `245`, `246`, `426,351`) rather than Tudei types.[^tari_2026]
- **Rule out *Piper auritum* ("false kava"):** Inspect leaves for true *P. methysticum* **palmate veins radiating from the base** and zero licorice scent; reject any clone showing pinnate central mid-veins, unequal lobed leaf bases, aggressive suckers, or **safrole root-beer/anise aroma** when crushed.[^kisc_false_kava][^spc_kava]
- **Screen for CMV dieback & *Phoma*:** Do not propagate mottled, dwarfed, or aphid-infested stalks (Cucumber Mosaic Virus kava dieback); in high-rainfall monocrops, favor resistant dark-stemmed selections (e.g., `'Nēnē'`) over highly susceptible green-stemmed clones (`'Mapulehu'`), or plant beneath agroforestry canopy shade where *Phoma* shot-hole incidence drops dramatically.[^ctahr_pd28][^ctahr_pd66]

## 2. Stem Cutting Preparation & Nursery Rooting

<a id="establish-kava-woody-midstem-node-prep"></a>Harvest mature **`2–3 year` woody mid-stem canes** **`>= 12 mm` (`1/2 in`) diameter** **on the same day roots are dug**—cutting stems `2–4 weeks` early cuts eventual kavalactone yield by roughly `15–17%`.[^ctahr_fn72][^spc_kava] Optional `2-week` prior topping of apical shoots swells lateral buds; discard the soft green top two nodes (they dent easily with a thumbnail and rot), strip off every leaf and horizontal lateral branch, make clean cuts just outside swollen nodes rather than soft hollow internodes, and sterilize pruning blades between clumps to block virus spread.[^ctahr_fn72][^spc_kava]

<a id="establish-kava-nursery-shading-time"></a>Choose one of three clean nursery paths:

1. **Single-node bag/tray rooting (standard nursery):** Bury `1-node` segments just below moist sterile sphagnum moss or `1:1` perlite:vermiculite under **`60–80%` shade** with gentle mist/humidity; expect transplant-ready rooted stock in **`2.5–3.0 months`**.[^ctahr_fn72][^harc_awa]
2. **Direct or bed 3-node trenches:** Lay woody `3-node` cuttings horizontally **`~2.5 cm` (`1 in`) deep** in friable nursery/field soil with moist mulch.[^ctahr_fn72][^spc_kava]
3. **Micropropagation (`BIO-4`):** Use Murashige-Skoog shoot multiplication where virus/nematode-indexed elite Noble mother stock must be scaled cleanly.[^ctahr_bio4]

Harden nursery transplants down to **`~30%` field shade** (`50%` continuous field shade slightly depressed kavalactone yields in Hawaiʻi trials, whereas `>80%` shade fosters fungal/oomycete disease).[^ctahr_fn72]

## 3. Site Prep, Spacing, Nutrition & Windbreaks

<a id="establish-kava-spacing-nematode-beds"></a>Prepare deep, friable, organic-matter-rich beds at **`pH 5.5–6.5`** free of hardpan or standing water; where *Meloidogyne* root-knot nematodes or *Pythium splendens* infest native soil, test soils beforehand or establish clumps in `60–90 cm` x `30 cm` mesh cages filled with **`3:2` compost:cinder** isolated on weedmat/concrete.[^nelson_agroforestry][^ctahr_fn72][^ctahr_pd28]

- **Spacing:** Plant **`1.2–1.8 x 1.8 m` (`4–6 x 6 ft`)** for hand harvesting, **`2.4–3.0 m` (`8–10 ft`)** for mechanical backhoe digging, or Vanuatu-style **sequential agroforestry thinning (`10,000 -> 5,000 -> 2,500 plants/ha` thinned at years `2, 3, and 5`)**.[^ctahr_fn72][^spc_kava]
- **Windbreaks & Fertility:** Site vegetative windbreaks **`3.0–4.5 m` (`10–15 ft`)** outside crop rows; apply moderate balanced fertilizer and avoid heavy early nitrogen, which burns shallow feeder roots (mimicking *Pythium*) and attracts CMV-vectoring aphids.[^ctahr_fn72][^ctahr_pd28]

[^ctahr_fn72]: UH CTAHR `F_N-72` — *Cultivation of Awa in Hawaii*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf
[^ctahr_pd28]: UH CTAHR `PD-28` — *Kava Dieback and Root Rot*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-28.pdf
[^ctahr_pd66]: UH CTAHR `PD-66` — *Phoma Shot Hole of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf
[^ctahr_bio4]: UH CTAHR `BIO-4` — *Micropropagation of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/bio-4.pdf
[^spc_kava]: SPC (2001) — *Pacific Kava: A Producer's Guide*: https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf
[^harc_awa]: HARC — *Awa Propagation and Harvest Poster*: https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf
[^nelson_agroforestry]: Agroforestry.net — *Piper methysticum (Kava) Specialty Crop Profile*: https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf
[^kisc_false_kava]: Kauai Invasive Species Committee — *False Kava (Piper auritum)*: https://www.kauaiisc.org/pests/false-kava/
[^tari_2026]: Tari et al. (2026) — *Dry Kava QC & Oven Moisture Validation*: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/
