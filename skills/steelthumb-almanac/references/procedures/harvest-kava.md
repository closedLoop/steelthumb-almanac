---
type: Procedure
title: 'Harvest, Peel & Safely Process Kava (Piper methysticum)'
description: 'Digging 3-5+ year Noble kava roots and stumps, pressure-washing, peeling bark/basal portions, strictly discarding aerial stems/leaves, and gently drying below 38 degC to <=12% moisture.'
status: draft
sources:
  - id: ctahr_fn72
    title: 'UH CTAHR F_N-72: Cultivation of Awa (Piper methysticum) in Hawaii'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf'
  - id: ctahr_pd66
    title: 'UH CTAHR PD-66: Phoma Shot Hole of Awa (Kava)'
    resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf'
  - id: spc_kava
    title: 'SPC: Pacific Kava — A Producer Guide'
    resource: 'https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf'
  - id: nelson_agroforestry
    title: 'Agroforestry.net: Piper methysticum (Kava) Specialty Crop Profile'
    resource: 'https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf'
  - id: harc_awa
    title: 'Hawaii Agriculture Research Center (HARC): Awa Propagation and Harvest Poster'
    resource: 'https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf'
  - id: fao_who_2016
    title: 'FAO/WHO: Kava — A Review of the Safety of Traditional and Recreational Beverage Consumption'
    resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content'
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
    - id: harvest-kava-maturity-and-yield
      kind: recommendation
      statement: 'Dig Noble kava rootstocks after 3-5+ years (checking sliced lateral roots for clean yellowish color and ginger/pepper bite; expecting 9-27 kg fresh weight/plant composed of ~70% stump and ~30% lateral roots), harvesting early at ~2 years for early Hawaiian lines or 22-24 months only for Phoma-salvage stands.'
      quantity:
        property: fresh-root-stump-yield
        min: 9
        max: 27
        unit: kg
        basis: 'fresh harvested stump plus lateral root yield per 2-5 year clump'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: '>=3 yr dig timing and slice sensory readiness check'
        - source_id: nelson_agroforestry
          relation: supports
          locator: '9-27 kg (20-60 lb) fresh yield and 2-yr early cultivars'
        - source_id: spc_kava
          relation: supports
          locator: '70% rootstock / 30% lateral root mass ratio'
        - source_id: ctahr_pd66
          relation: qualifies
          locator: '22-24 month salvage under severe Phoma rot'
    - id: harvest-kava-trim-wash-peel-exclusion
      kind: recommendation
      statement: 'Separate woody planting canes before digging, pressure-wash dug crowns cleanly, peel dark outer bark from the stump and any non-green basal stem chips, and strictly exclude all green stems, leaves, and peelings from food/beverage batches to eliminate cytotoxic pipermethystine and peel-associated hepatotoxins.'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: 'Washing and root-stump separation'
        - source_id: spc_kava
          relation: supports
          locator: 'Peeling stump/basal segments before chipping'
        - source_id: nelson_agroforestry
          relation: supports
          locator: 'Exclusion of photosynthetic aerial tissues and peelings'
        - source_id: fao_who_2016
          relation: supports
          locator: 'Pipermethystine in leaves/stems and hepatotoxicity risk of unpeeled bark'
        - source_id: harc_awa
          relation: supports
          locator: 'High-pressure washing workflow'
    - id: harvest-kava-gentle-dry-moisture-qc
      kind: recommendation
      statement: 'Process fresh washed roots immediately as frozen macerated pulp, or slice peeled stumps cleanly off bare ground on raised racks/solar dryers below 38 degC (<100 degF) down to <=12% moisture in airtight dark storage, screening Noble purity via Codex acetonic absorbance (<=0.9 at 400 nm) on fully dried powder.'
      quantity:
        property: dry-kava-target-moisture
        value: 12
        unit: '%'
        basis: 'target maximum moisture ceiling (<=12%, spec cap 12.54%) after <38 degC drying to block mold and false absorbance reads'
      evidence:
        - source_id: ctahr_fn72
          relation: supports
          locator: '<38 C (<100 F) gentle drying and fresh-frozen option'
        - source_id: harc_awa
          relation: supports
          locator: 'Fresh-frozen pulp postharvest pathway'
        - source_id: spc_kava
          relation: supports
          locator: 'Sanitary raised drying racks and rain protection off bare soil'
        - source_id: nelson_agroforestry
          relation: supports
          locator: '<=12% moisture target (<=12.54% spec) and airtight dry storage'
        - source_id: tari_2026
          relation: supports
          locator: 'Codex <=0.9 (400 nm) QC, <=12% moisture warning against wet false-Noble pass, and heat sensitivity'
    - id: harvest-kava-cold-water-prep-cautions
      kind: recommendation
      statement: 'Prepare consumer beverages strictly by cold-water kneading/steeping (22-28 degC) rather than organic solvent concentration, and communicate clear cautions against alcohol, hepatotoxic co-medications (CYP450 inhibition), pre-existing liver disease, and chronic heavy use causing elevated GGT or kava dermopathy (>435 g/wk).'
      quantity:
        property: aqueous-steeping-temperature
        min: 22
        max: 28
        unit: degC
        basis: 'traditional cool water extraction temperature avoiding solvent concentration'
      evidence:
        - source_id: fao_who_2016
          relation: supports
          locator: 'Traditional aqueous safety vs solvent extracts, CYP450 interactions, alcohol/liver cautions, and dermopathy'
        - source_id: tari_2026
          relation: supports
          locator: 'Cold-water steeping temperature (22-28 C)'
---

# Harvest, Peel & Safely Process Kava (*Piper methysticum*)

This harvest, curing, and safety procedure applies to [Kava](../crops/kava.md) and separates root/stump preparation from toxic aerial and peel fractions.

## 1. Harvest Timing & Dug Mass Composition

<a id="harvest-kava-maturity-and-yield"></a>Most plantings reach strong root development and peak kavalactone balance after **`3–5+ years`** in the ground, yielding roughly **`9–27 kg` (`20–60 lb`)** fresh underground mass per clump composed of `~70%` basal stump/rootstock (`lewena`) and `~30%` fine lateral roots (`waka`).[^ctahr_fn72][^nelson_agroforestry][^spc_kava][^harc_awa] Before digging a full row, cut and slice a sample lateral root to verify clean yellowish internal tissue and the signature fresh ginger/black-pepper numbing bite; select early Hawaiian types (`'Papa Kea'`, `'Honokane Iki'`) can finish near `2 years`, and severely *Phoma*-infected stands may require early salvage at `22–24 months` before basal rot sets in.[^ctahr_fn72][^nelson_agroforestry][^ctahr_pd66]

Take mature mid-stem planting cuttings from the clump on the day of harvest (earlier defoliation/cutting reduces kavalactone yield `15–17%`).[^ctahr_fn72]

## 2. Washing, Peeling & Strict Part Exclusion

<a id="harvest-kava-trim-wash-peel-exclusion"></a>Follow strict anatomical sorting to avoid hepatotoxic contaminants:

1. **Remove all aerial stems and foliage:** Sever stems cleanly above the basal nodes—discard **all leaves and photosynthetic green stems**, which contain the cytotoxic alkaloid **pipermethystine**.[^fao_who_2016][^nelson_agroforestry]
2. **Pressure-wash & sort:** Blast soil from tangled lateral roots and split the crown carefully with clean tools (`waka` lateral roots carry **`15–20%`** dry-weight kavalactones vs **`8–12%`** in peeled stump `lewena`).[^harc_awa][^ctahr_fn72][^spc_kava]
3. **Peel the stump & basal portion:** Scrape/peel dark outer bark and root-crown skins from the stump before slicing; discard peelings entirely from human consumption.[^spc_kava][^nelson_agroforestry][^fao_who_2016]

## 3. Fresh-Frozen vs. Gentle Dehydration & QC

<a id="harvest-kava-gentle-dry-moisture-qc"></a>Process immediately via one of two sanitary paths:

- **Fresh-frozen Hawaiian pulp:** Grind clean washed roots/peeled stump pieces fresh and freeze immediately for cold-water squeezing later.[^ctahr_fn72][^harc_awa]
- **Dried chips/powder:** Slice peeled stumps cleanly and keep slender lateral roots whole; **never dry on bare ground**—use raised sanitary mesh racks, solar dryers, or low-temperature forced air held strictly **`< 38 °C` (`< 100 °F`)** until moisture reaches **`<= 12%`** (`<= 12.54%` spec ceiling), then pack airtight away from humidity and light.[^ctahr_fn72][^spc_kava][^nelson_agroforestry][^tari_2026] Do not overheat (`4 h` at `105–131 °C` alters kavalactone chemistry), and confirm **`<= 12%`** moisture before running Codex `400 nm` (`<= 0.9`) or `440 nm` (`<= 0.42` noble) acetonic absorbance screens, as residual moisture artificially lowers absorbance and can mask Tudei adulteration.[^tari_2026]

## 4. Cold-Water Preparation & Consumer Safety Boundaries

<a id="harvest-kava-cold-water-prep-cautions"></a>Knead ground root/stump in cool **`22–28 °C`** water inside a fine strainer bag—never concentrate kava at home with acetone or ethanol solvents, which magnify kavalactone titers `2–10x` and alter safety pharmacology.[^tari_2026][^fao_who_2016] Because kava components inhibit **CYP450 enzymes** (`CYP2D6`, `3A4`, `2C9`, `2C19`, `1A2`, `1A1`), **do not combine kava with alcohol, hepatotoxic herbs, or interactive pharmaceuticals**, avoid use in **liver disease or elevated GGT**, and note heavy chronic intake (`> 435 g/wk` powder) causes reversible **kava dermopathy**.[^fao_who_2016]

[^ctahr_fn72]: UH CTAHR `F_N-72` — *Cultivation of Awa in Hawaii*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-72.pdf
[^ctahr_pd66]: UH CTAHR `PD-66` — *Phoma Shot Hole of Awa*: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-66.pdf
[^spc_kava]: SPC (2001) — *Pacific Kava: A Producer's Guide*: https://www.awadevelopment.org/wp-content/uploads/2014/01/Kava-Production-Guide-Final-Edited1.pdf
[^nelson_agroforestry]: Agroforestry.net — *Piper methysticum (Kava) Specialty Crop Profile*: https://agroforestry.org/images/pdfs/Kava_specialty_crop.pdf
[^harc_awa]: HARC — *Awa Propagation and Harvest Poster*: https://www.harc-hspa.com/uploads/2/6/1/7/26170270/awa_poster.pdf
[^fao_who_2016]: FAO/WHO (2016) — *Kava Safety Review*: https://openknowledge.fao.org/server/api/core/bitstreams/f97fbe5f-244e-4301-be2a-03ac39ef630b/content
[^tari_2026]: Tari et al. (2026) — *Dry Kava QC & Oven Moisture Validation*: https://pmc.ncbi.nlm.nih.gov/articles/PMC13353233/
