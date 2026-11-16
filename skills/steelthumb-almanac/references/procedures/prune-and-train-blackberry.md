---
type: Procedure
title: 'Prune and Train Blackberry'
description: 'Distinguish erect, semi-erect, trailing, and primocane-fruiting blackberry pruning—summer soft-tipping vs no-tip red raspberry rules—and separate orange rust roguing from cane-rust sanitation.'
status: draft
sources:
- id: ncsu_pruning
  title: 'NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide'
  resource: https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: isu_tipping
  title: 'Iowa State University Extension — Summer Pruning and Tipping Raspberries, Blackberries, Black Raspberries, and Other Brambles'
  resource: https://yardandgarden.extension.iastate.edu/article/2022/06/summer-pruning-and-tipping-raspberries-blackberries-black-raspberries-and-other-brambles
- id: isu_prune
  title: 'Iowa State University Extension — How to Prune Blackberries'
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-prune-blackberries
- id: wsu_ch9
  title: 'Washington State University Extension — The Pacific Northwest Gardener''s Handbook: Chapter 9, Berries and Small Fruits'
  resource: https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/
- id: csu_blackberry
  title: 'Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens'
  resource: https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/
- id: cornell_swd
  title: 'Cornell Fruit Resources — Pruning Caneberries to Minimize SWD Habitat'
  resource: https://blogs.cornell.edu/swd1/2017/06/27/pruning-caneberries-to-minimize-swd-habitat-within-the-planting/
- id: psu_orange_rust
  title: 'Penn State Extension — Bramble Disease: Managing Orange Rust'
  resource: https://extension.psu.edu/bramble-disease-managing-orange-rust
- id: isu_orange_rust
  title: 'Iowa State University Extension — Orange Rust of Brambles'
  resource: https://yardandgarden.extension.iastate.edu/encyclopedia/orange-rust-brambles
- id: ucipm_cane_rust
  title: 'UC IPM — Cane and Leaf Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/
- id: ucipm_orange_rust
  title: 'UC IPM — Orange Rust on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/orange-rust/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/blackberry.md
  claims:
  - id: prune-blackberry-soft-vs-hard-tipping
    kind: recommendation
    statement: 'Make 2 to 4 summer passes on erect and semi-erect floricane blackberries to soft-tip tender green shoots by hand at 3 to 4.5 ft height (never summer-tip red raspberries or trailing blackberries), applying labeled wound protection within 24 hours if hardened stems require shears.'
    quantity:
      property: summer_tipping_passes
      min: 2
      max: 4
      unit: passes per season
      basis: 'Repeated passes as staggered primocanes reach target trellis height'
    evidence:
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Summer Tipping — soft vs hard tipping'
    - source_id: isu_tipping
      relation: supports
      locator: 'Summer tipping rule across blackberries vs red raspberries'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Summer tipping height and lateral branching yield impact'
  - id: prune-blackberry-dormant-laterals
    kind: recommendation
    statement: 'During January-February dormant pruning of erect and semi-erect blackberries, retain 3 to 8 vigorous canes per plant (or 3 to 4 floricanes per foot of row), clear laterals below 2 ft, and shorten lateral branches.'
    quantity:
      property: retained_canes_per_plant
      min: 3
      max: 8
      unit: canes
      basis: 'Healthy upright main canes retained per crown/stool during dormancy'
    evidence:
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Dormant Pruning Steps 1-7'
    - source_id: cornell_swd
      relation: supports
      locator: 'Pruning suggestions for blackberries (3-4 floricanes/ft)'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Floricane-erect and semi-erect winter lateral shortening'
  - id: prune-blackberry-primocane-fruiting-modes
    kind: recommendation
    statement: 'Manage primocane-fruiting blackberries either by mowing all canes to the ground in late fall/winter for one higher-quality fall crop, or by removing dead floricanes plus spent upper primocane tips for a double crop.'
    evidence:
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Additional Notes — single- vs double-cropping'
    - source_id: isu_prune
      relation: supports
      locator: 'Primocane-fruiting blackberry cutback'
    - source_id: wsu_ch9
      relation: supports
      locator: 'Primocane-erect blackberry management'
  - id: prune-blackberry-floricane-removal-timing
    kind: recommendation
    statement: 'Remove spent brown floricanes cleanly to the crown and carry them out of the planting after harvest, or delay until late February in cold-winter trailing plantings only when canes are healthy and insulated on the ground.'
    applicability:
      conditions: 'Prompt summer removal minimizes cane blight and SWD; Colorado guidance notes delaying removal of healthy canes until dieback preserves root nutrient translocation unless disease is present.'
    evidence:
    - source_id: ncsu_pruning
      relation: supports
      locator: 'Pruning Calendar — Aug-Oct sanitation'
    - source_id: csu_blackberry
      relation: qualifies
      locator: 'Trailing blackberries nutrient withdrawal note'
    - source_id: osu_ec1303
      relation: supports
      locator: 'Late-Aug vs late-Feb training in cold-winter areas'
  - id: prune-blackberry-rust-triage
    kind: recommendation
    statement: 'Scout leaf undersides in spring before spore burst: rogue and destroy entire roots-and-all plants showing systemic orange rust, whereas non-systemic cane and leaf rust needs only spent-cane pruning and leaf sanitation.'
    evidence:
    - source_id: psu_orange_rust
      relation: supports
      locator: 'Orange rust scouting and eradication'
    - source_id: isu_orange_rust
      relation: supports
      locator: 'Life cycle of aeciospores and basidiospores'
    - source_id: ucipm_orange_rust
      relation: supports
      locator: 'Management of orange rust'
    - source_id: ucipm_cane_rust
      relation: supports
      locator: 'Diagnostic distinction from orange rust'
---

Applies to [Blackberry](../crops/blackberry.md). Effective blackberry pruning separates summer-tipping types (**erect** and **semi-erect**) from **trailing** types (see [Prune and Train Hybrid Caneberries](./prune-and-train-hybrid-caneberries.md)) and never borrows red [raspberry](../crops/raspberry.md) no-tipping practices.[^isu_tipping][^osu_ec1303]

## 1. Spring Disease & Canopy Scouting (Before Tipping)

- <a id="prune-blackberry-rust-triage"></a>**Orange rust vs Cane & leaf rust**: Inspect emerging shoots weekly in spring before orange spore blisters break open:
  - **Systemic orange rust** (*Arthuriomyces peckianus* / *Gymnoconia nitens*): Weak, spindly, clustered shoots with small yellowish/deformed leaves followed by bright waxy orange pustules **only on the lower leaf surface**. Because mycelium pervades the crown and roots permanently, **dig up and destroy the entire plant and roots immediately** before spores rupture (`psu` recommends removing nearby wild brambles too).[^psu_orange_rust][^isu_orange_rust][^ucipm_orange_rust] Orange rust infects blackberries and black/purple raspberries, never red raspberries.[^isu_orange_rust]
  - **Non-systemic cane and leaf rust** (*Kuehneola uredinis*): Lemon-yellow pustules splitting bark on fruiting **floricanes** and also appearing on leaf undersides without witches'-broom shoot distortion -> manage by cutting and disposing of old fruited floricanes and raking fallen leaves; do **not** pull up the crown.[^ucipm_cane_rust]

## 2. Summer Tipping (June–July) — Erect & Semi-Erect Only

- <a id="prune-blackberry-soft-vs-hard-tipping"></a>**Do NOT summer-tip trailing blackberries or red raspberries**: Red raspberries suffer winter dieback and no yield benefit from summer tipping, while trailing blackberries lose fruiting buds if shortened excessively.[^isu_tipping][^wsu_ch9]
- **Target heights**:
  - **Floricane erect**: pinch out `3–6 in` of terminal growth at **`3–4 ft`** height (`2 ft` in extreme cold regions such as northern Iowa to trap protective winter snow[^isu_tipping]; `3 ft` OSU[^osu_ec1303]; top wire or `3.5–4 ft` untrellised at NC State[^ncsu_pruning]). Wait up to 4–5× lateral branching yield increase.[^osu_ec1303]
  - **Floricane semi-erect**: pinch out `2–6 in` at **`4.5–5 ft`** (`3–5 ft` WSU; `4.5 ft` OSU; `5 ft` CSU).[^osu_ec1303][^wsu_ch9][^csu_blackberry]
  - **Primocane-fruiting erect**: pinch `6–12 in` when primocanes reach **`3–3.5 ft`** to double fall-fruiting lateral tips.[^wsu_ch9][^csu_blackberry]
- **Soft-tipping vs Hard-tipping**: Expect **2 to 4 passes** as new canes elongate.[^ncsu_pruning] Snap tender shoot tips cleanly with gloved fingers (**soft tipping**); if stems harden and require pruners (**hard tipping**), NC State advises applying a labeled FRAC 3 fungicide within **24 hours** to keep cane blight out of woody pruning wounds.[^ncsu_pruning]

## 3. Post-Harvest Sanitation & Trailing Cane Protection (Aug–Oct)

- <a id="prune-blackberry-floricane-removal-timing"></a>**Standard sanitation**: Immediately after summer harvest finishes, cut dark, spent **floricanes** cleanly at ground/crown level and remove cuttings from the field to break leaf spot, cane blight, and Spotted Wing Drosophila (SWD) humidity cycles.[^ncsu_pruning][^cornell_swd]
- **Sucker edging (erect types)**: Hoe or till emerging root suckers outside a **12 in** hedgerow width throughout summer.[^osu_ec1303][^wsu_ch9]
- **Trailing winter-cold nuance**: In mild coastal Pacific Northwest plantings, cut spent floricanes and weave next year's primocanes onto the 2-wire trellis in August; in cold-winter inland zones (risk of `<13 °F` Dec–Jan or `20s °F` freeze), leave ground-hugging primocanes under winter mulch or old canes and delay lifting onto wires until **late February**.[^osu_ec1303][^csu_blackberry] *(Colorado Extension notes that if floricanes are disease-free, waiting until natural cane dieback allows carbohydrates/nutrients to move back into the crown.)*[^csu_blackberry]

## 4. Dormant Pruning (January–February)

- <a id="prune-blackberry-dormant-laterals"></a>**Floricane erect & semi-erect**:
  1. Cut out dead, broken, diseased, and galled canes (crown gall / red-necked cane borer swellings).[^ncsu_pruning]
  2. Retain **3 to 8 vigorous canes per crown** (NC State[^ncsu_pruning]; ISU `4–6`[^isu_prune]) — or keep **3 to 4 floricanes per linear foot** of hedgerow for open SWD airflow and sunlight.[^cornell_swd]
  3. Clear lateral branches below the bottom wire (`<2 ft` height) to keep fruit off soil splash.[^ncsu_pruning]
  4. **Shorten fruiting laterals**: Trim laterals to **`12–18 in`** (NC State / ISU eastern erect[^ncsu_pruning][^isu_prune]) — note Pacific Northwest guidance allows longer laterals (`1.5–2.5 ft` erect, `2.5–4 ft` semi-erect[^wsu_ch9][^osu_ec1303]).
  5. Tie retained canes/laterals securely and carry every pruning out of the row.[^ncsu_pruning]
- <a id="prune-blackberry-primocane-fruiting-modes"></a>**Primocane-fruiting erect (`'Prime-Ark 45'`, `'Prime-Jim'`, `'Prime-Jan'`)**:
  - **Single-crop (fall only, simplest & best quality)**: Mow or cut **all** canes cleanly to the ground in late winter/early spring (`2–3 in` stub or flush) and remove debris; summer-tip emerging primocanes as above.[^ncsu_pruning][^wsu_ch9][^isu_prune]
  - **Double-crop (early summer floricane + fall primocane)**: Remove spent dead floricanes after summer harvest, then during winter prune out only the dead upper portion of each primocane just below last autumn's fruited tips, shorten long/crossing laterals, and tie to wires.[^ncsu_pruning][^wsu_ch9] Because fall berries mature during peak SWD activity, keep canopies heavily thinned and well aerated.[^cornell_swd]

[^ncsu_pruning]: [NC State Extension (AG-990) — Blackberry Pruning: A Practical Guide](https://eit-wagpress-prod.s3.amazonaws.com/media/documents/blackberry-pruning-a-practical-guide.pdf)
[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden)
[^isu_tipping]: [Iowa State University Extension — Summer Pruning and Tipping Raspberries, Blackberries, Black Raspberries, and Other Brambles](https://yardandgarden.extension.iastate.edu/article/2022/06/summer-pruning-and-tipping-raspberries-blackberries-black-raspberries-and-other-brambles)
[^isu_prune]: [Iowa State University Extension — How to Prune Blackberries](https://yardandgarden.extension.iastate.edu/how-to/how-prune-blackberries)
[^wsu_ch9]: [Washington State University Extension — The Pacific Northwest Gardener's Handbook: Chapter 9, Berries and Small Fruits](https://extension.wsu.edu/pnw-gardeners-handbook/chapter-9-berries-and-small-fruits/)
[^csu_blackberry]: [Colorado State University Extension (GardenNotes #762) — Growing Blackberries in Colorado Gardens](https://extension.colostate.edu/resource/growing-blackberries-in-colorado-gardens/)
[^cornell_swd]: [Cornell Fruit Resources — Pruning Caneberries to Minimize SWD Habitat](https://blogs.cornell.edu/swd1/2017/06/27/pruning-caneberries-to-minimize-swd-habitat-within-the-planting/)
[^psu_orange_rust]: [Penn State Extension — Bramble Disease: Managing Orange Rust](https://extension.psu.edu/bramble-disease-managing-orange-rust)
[^isu_orange_rust]: [Iowa State University Extension — Orange Rust of Brambles](https://yardandgarden.extension.iastate.edu/encyclopedia/orange-rust-brambles)
[^ucipm_cane_rust]: [UC IPM — Cane and Leaf Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/cane-and-leaf-rust/)
[^ucipm_orange_rust]: [UC IPM — Orange Rust on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/orange-rust/)
