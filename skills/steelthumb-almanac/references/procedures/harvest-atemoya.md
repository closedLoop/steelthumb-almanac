---
type: Procedure
title: 'Harvest, Ripen, and Store Atemoya (Annona x atemoya)'
description: 'Carpel-gap maturity cues, fruit bagging against Bephratelloides seed borers, mitigating on-tree and Day 2-3 ethylene fruit splitting, chilling-safe cold storage, and toxic seed exclusion.'
status: draft
sources:
  - id: ifas-hs64
    title: 'UF/IFAS EDIS HS64: Atemoya Growing in the Florida Home Landscape'
    resource: https://journals.flvc.org/edis/en/article/download/116069/114252
  - id: ifas-eny834
    title: 'UF/IFAS EDIS ENY-834: Insect and Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ctahr-fn38
    title: 'Paull & Chen (2014) UH-CTAHR F_N-38: Atemoya Postharvest Handling and Chilling Limits'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf
  - id: pmc-atemoya-crack
    title: 'Chen et al. (2019): Postharvest Fruit Splitting and Maturation Chemistry in African Pride Atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/
  - id: morton-atemoya
    title: 'Morton (1987) Fruits of Warm Climates: Atemoya'
    resource: https://hort.purdue.edu/newcrop/morton/atemoya.html
  - id: pmc-atemoya-chem
    title: 'Al Kazman et al. (2020): Phytochemistry, Esters, and Toxicity of Annona atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/atemoya.md
  claims:
    - id: atemoya-seed-borer-bagging
      kind: recommendation
      statement: 'Exclude the annona seed borer (Bephratelloides cubensis) physically by bagging small developing fruit at 1.5 to 5.5 cm diameter after first verifying stems and fruitlets are free of mealybugs, which proliferate rapidly inside bags.'
      applicability:
        conditions: 'Orchards with seed-borer emergence holes or mummified blackened fruit.'
      quantity:
        property: fruit_bagging_diameter
        unit: cm
        min: 1.5
        max: 5.5
      evidence:
        - source_id: ifas-eny834
          relation: supports
          locator: 'Bephratelloides cubensis 1.5-5.5 cm bagging threshold and mealybug inspection caution'
        - source_id: ifas-hs64
          relation: supports
          locator: 'Seed borer mummies and dry rot diagnostics'
    - id: atemoya-carpel-gap-harvest-cue
      kind: recommendation
      statement: 'Clip firm mature-green atemoya (typically 250 to 500 g, around 80% maturity and ~10% soluble solids in African Pride) as rind shifts from dark green to pale yellow-green with white/bluish bloom, carpel tips flatten/smooth, and creamy-yellow skin widens in inter-carpel gaps — never wait for tree-softening, especially on split-prone Page.'
      applicability:
        conditions: 'Summer-to-winter harvest maturity inspection across warm subtropical cultivars.'
      quantity:
        property: typical_market_fruit_mass
        unit: g
        min: 250
        max: 500
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: 'Yellow-green + white/bluish bloom + inter-carpel gap cue and Page splitting'
        - source_id: ctahr-fn38
          relation: supports
          locator: '250-500 g fruit size and color/carpel smoothing harvest standard'
        - source_id: pmc-atemoya-crack
          relation: supports
          locator: '80% harvest index (~10% SSC) and smoothing carpel morphology'
    - id: atemoya-ethylene-cracking-and-storage
      kind: recommendation
      statement: 'Expect extreme climacteric ethylene production (100 to 300 uL/kg/h at 20 degrees C) that softens fruit in 3 to 4 days (reaching ~25% TSS in African Pride) while triggering radial peduncle-end splitting around Day 2-3; CTAHR sets unripe cold storage at 10 to 13 degrees C (90-95% RH) because <10 degrees C induces severe gray-brown chilling injury, while fully soft ripe fruit holds 2 to 4 days at 2 to 5 degrees C.'
      applicability:
        conditions: 'Postharvest ripening, transport, and domestic cold holding.'
      quantity:
        property: climacteric_ethylene_rate
        unit: uL_per_kg_h
        min: 100
        max: 300
      evidence:
        - source_id: ctahr-fn38
          relation: supports
          locator: '100-300 uL/kg/h ethylene peak, 10-13 C unripe / 2-5 C ripe storage, <10 C chilling injury'
        - source_id: pmc-atemoya-crack
          relation: supports
          locator: 'Day 2-3 peduncle-end cracking via AMY1/BAM3 starch and PE/PG pectin breakdown to 25% TSS'
        - source_id: morton-atemoya
          relation: qualifies
          locator: 'Historical 15-25 C ambient 4-day holding baseline'
    - id: atemoya-toxic-seed-removal
      kind: recommendation
      statement: 'Remove and discard every smooth dark-brown/black atemoya seed whole before eating, spooning, or blending; never grind seeds or brew leaf infusions because seeds and foliage carry cytotoxic acetogenins (including bullatacin) and alkaloids.'
      applicability:
        conditions: 'Kitchen prep, puree extraction, and seed disposal.'
      evidence:
        - source_id: pmc-atemoya-chem
          relation: supports
          locator: 'Acetogenins (bullatacin) and toxic alkaloids in seeds/leaves'
        - source_id: morton-atemoya
          relation: supports
          locator: 'Toxic seed caution'
        - source_id: pmc-cap-dose
          relation: supports
          locator: 'Avoidance of Annonaceae leaf teas and chronic excess'
---
# Harvest, Ripen, and Store Atemoya

Use these pest-exclusion, harvest-index, cracking-prevention, and storage steps for [Atemoya](../crops/atemoya.md).

<a id="atemoya-seed-borer-bagging"></a>
## 1. Pre-Harvest Protection & Borer Exclusion

1. Watch for small black exit holes and shriveled blackened fruit caused by the **annona seed borer (*Bephratelloides cubensis*)** (`ENY-834`, `HS64`).[^ifas-hs64][^ifas-eny834]
2. **Bag developing fruitlets at 1.5 to 5.5 cm diameter** with breathable mesh or waxed-paper bags to block female wasps from ovipositing in seeds — **always inspect and wipe/treat mealybugs first**, because closed bags shelter runaway mealybug colonies (`ENY-834`).[^ifas-eny834]
3. Strip and destroy mummified fruit still hanging on limbs after harvest to cut overwintering borer carryover, and minimize bruising or stem-tear wounds where **anthracnose (*Colletotrichum*), *Phomopsis*, and *Rhizopus*** enter.[^ifas-hs64][^ctahr-fn38]

<a id="atemoya-carpel-gap-harvest-cue"></a>
## 2. Read the Carpel-Gap Maturity Cue

Never leave atemoya until tree-soft:
1. Clip stems neatly with clean pruners when fruit reaches **~250–500 g** (`~80%` maturity, `~10%` soluble solids in `'African Pride'`) and shows **three converging cues**:[^ctahr-fn38][^pmc-atemoya-crack][^ifas-hs64]
   - Rind shifts from deep dark green to **light yellow-green** overlaid with a dusty **white-to-bluish waxy bloom**.[^ifas-hs64]
   - Raised carpel points flatten and smooth slightly.[^ctahr-fn38][^pmc-atemoya-crack]
   - **Creamy light-yellow tissue becomes clearly visible** inside widening grooves between carpels.[^ifas-hs64][^pmc-atemoya-crack]
2. Harvest `'Page'` promptly at first carpel-gap widening because `'Page'` frequently splits open right on the branch if rained on or left late.[^ifas-hs64]

<a id="atemoya-ethylene-cracking-and-storage"></a>
## 3. Ripen Without Splitting & Respect Cold-Chain Bounds

1. **Ambient climacteric ripening (`3–4 days` at `~20 °C`):** Atemoya emits a massive respiratory and ethylene burst (**100–300 µL/kg/h** at 20 °C), rapidly converting starch (`AMY1`/`BAM3`) into **`~25%` soluble sugars** and fruity methyl/ethyl esters while pectin (`PE`/`PG`) softens.[^ctahr-fn38][^pmc-atemoya-crack]
2. **Watch for Day 2–3 peduncle splitting (`'African Pride'`):** Rapid turgor/pectin loosening frequently cracks `'African Pride'` radially from the stem end around Days 2–3 in warm summer ambient rooms — eat or refrigerate **promptly as soon as flesh yields to thumb pressure** near the stem.[^pmc-atemoya-crack][^ifas-hs64]
3. **Unripe vs. ripe cold storage (`CTAHR` vs `Morton`):**
   - **Unripe firm fruit:** Store at **10–13 °C (50–55.4 °F)** with **90–95% RH** (`ctahr-fn38`). Never chill unripe fruit below **10 °C**, where gray-brown peel/pulp discoloration and flat off-flavors lock in permanently (traditional `15–25 °C` holding in `morton-atemoya` shortens shelf life to ~4 days).[^ctahr-fn38][^morton-atemoya]
   - **Fully soft ripe fruit:** Once yielding all over, chill briefly at **2–5 °C** (`35–41 °F`) for **2 to 4 days** to halt splitting and decay.[^ctahr-fn38][^ifas-hs64]

<a id="atemoya-toxic-seed-removal"></a>
## 4. Discard Toxic Black Seeds Whole

1. Halve softened fruit, spoon out the white-cream custard flesh (rich in `94%` volatile methyl/ethyl butanoate and hexanoate esters), and **discard every hard dark-brown/black seed intact**.[^pmc-atemoya-chem][^morton-atemoya]
2. **Never chew, blend, mill, or steep seeds or leaves**: atemoya seeds and foliage carry cytotoxic alkaloids and mitochondrial complex-I **acetogenins** (`bullatacin` and parental-lineage `annonacin`), crushed seed sap irritates/injures eyes, and Annonaceae herbal teas pose cumulative neurotoxicity hazards.[^pmc-atemoya-chem][^morton-atemoya][^pmc-cap-dose]

## References

[^ifas-hs64]: Crane et al. (2005), UF/IFAS EDIS HS64 — Atemoya Growing in the Florida Home Landscape (https://journals.flvc.org/edis/en/article/download/116069/114252)
[^ifas-eny834]: UF/IFAS EDIS ENY-834 — Insect and Mite Management in *Annona* spp. (https://journals.flvc.org/edis/en/article/download/116101/114280/167090)
[^ctahr-fn38]: Paull & Chen (2014), UH–CTAHR F_N-38 — Atemoya Postharvest Handling (https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf)
[^pmc-atemoya-crack]: Chen et al. (2019), *BMC Plant Biology* — Postharvest Fruit Cracking in *African Pride* Atemoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/)
[^morton-atemoya]: Morton (1987), *Fruits of Warm Climates* — Atemoya (https://hort.purdue.edu/newcrop/morton/atemoya.html)
[^pmc-atemoya-chem]: Al Kazman et al. (2020), *Molecules* — Phytochemistry and Toxicity of *Annona atemoya* (https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae Exposure and Atypical Parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)
