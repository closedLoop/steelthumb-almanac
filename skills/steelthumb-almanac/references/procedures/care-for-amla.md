---
type: Procedure
title: 'Train, Prune, Irrigate, and Diagnose Amla'
status: draft
sources:
  - id: morton_1987_emblic
    title: 'Morton, J. 1987. Emblic (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/emblic.html
  - id: tnau_amla
    title: 'TNAU Agritech Portal: Horticulture - Fruits - Amla'
    resource: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
  - id: eagri_lec31
    title: 'eAgri HORT 282 Lecture 31: Aonla (Emblica officinalis)'
    resource: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
  - id: priyanka_2025_si
    title: 'Priyanka, Anjinayya & Anikethan. 2025. Self-Incompatibility in Fruit Crops (Agri Magazine 2(7):450-456, reviewing Singh et al. 2001 Aonla pollination)'
    resource: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/amla.md
  claims:
    - id: amla-modified-central-leader
      kind: recommendation
      statement: 'Train young amla trees to a modified central leader system with 2 to 5 wide-crotch scaffold branches emerging 0.75 to 1.0 m above ground level so brittle limbs resist snapping under heavy fruit loads.'
      quantity:
        property: lowest_scaffold_height
        min: 0.75
        max: 1.0
        unit: m
        basis: modified central leader trunk clearance
      evidence:
        - source_id: tnau_amla
          relation: supports
          locator: 'Training and pruning'
        - source_id: eagri_lec31
          relation: supports
          locator: 'Training and pruning'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Culture'
    - id: amla-drip-postmonsoon-rate
      kind: recommendation
      statement: 'After monsoon rains end (October-December), supply bearing amla trees with 25 to 30 L per tree per day via drip irrigation (saving 40 to 45% water versus basin flooding) and mulch summer rootzones 15 to 20 cm away from the trunk.'
      quantity:
        property: post_monsoon_drip_irrigation
        min: 25
        max: 30
        unit: L_per_tree_per_day
        basis: October-December fruit fill irrigation
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Irrigation and Mulching'
        - source_id: tnau_amla
          relation: supports
          locator: 'Irrigation'
    - id: amla-pruning-window-conflict
      kind: descriptive
      statement: 'Indian orchard references differ on annual pruning timing: eAgri recommends dormant maintenance pruning of dead, weak, crisscrossing shoots and suckers at the end of December, whereas TNAU schedules thinning of crowded branches during March-April.'
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Training and pruning'
        - source_id: tnau_amla
          relation: supports
          locator: 'Training and pruning'
---

Procedure for [Amla](../crops/amla.md) (`Phyllanthus emblica`): canopy training for brittle wood, seasonal pruning and irrigation schedules, and diagnosing branchlet shedding, boron necrosis, pests, and rust.

## Canopy Training and Annual Pruning

1. <a id="amla-modified-central-leader"></a>**Build a strong scaffold early:** Train trees to a **modified central leader** system, keeping the trunk clean up to `0.75–1.0 m` above ground before encouraging `2–4` (TNAU) or `4–5` (eAgri) wide-crotch scaffold limbs facing opposite directions[^tnau_amla][^eagri_lec31]. Tight narrow crotches split easily because amla wood is brittle under heavy bearing[^morton_1987_emblic].
2. <a id="amla-pruning-window-conflict"></a>**Remove suckers and crowded shoots cleanly:** Always strip rootstock suckers below the bud union. Because annual maintenance timing varies by regional phenology, follow the matching local schedule:
   - **Late December (`eAgri` North/central schedule):** Prune dead, diseased, weak, crisscrossing limbs and suckers at the end of December while trees enter dormancy[^eagri_lec31].
   - **March–April (`TNAU` South India schedule):** Thin crowded branches in March–April immediately prior to post-pruning manuring (`10 kg` FYM plus `200 g N`, `500 g P`, `200 g K` per bearing tree per year at TNAU)[^tnau_amla]. (Morton also notes splitting fertilizer half after fruit set and half `4 months` later[^morton_1987_emblic].)

## Mulching and Seasonal Irrigation

- <a id="amla-drip-postmonsoon-rate"></a>Do not irrigate during rainy or cool dormancy unless drought is severe; use drip irrigation where possible (saving `40–45%` water) and deliver `25–30 L/tree/day` during October–December post-monsoon fruit development, plus bi-weekly summer watering for bearing trees[^tnau_amla][^eagri_lec31].
- Apply paddy or wheat straw (or black polythene) mulch around the rootzone leaving a `15–20 cm` bare collar around the trunk bark to avoid collar dampness; legumes (`green gram`, `black gram`, `cowpea`, `horse gram`) can be intercropped for the first `8 years`[^eagri_lec31][^tnau_amla].

## Seasonal Diagnostics and Pest/Disorder Triage

| Symptom Observed | Likely Cause | Action / Verification |
| --- | --- | --- |
| Clean drop of whole slim green-turning-brown leafy lateral twigs in winter | **Normal determinate branchlet shedding** | Do not mistake for vascular wilt; inspect permanent grey-brown barked scaffold wood for green cambium[^morton_1987_emblic] |
| Up to `70%` tiny blossoms shed within `3` weeks of bloom | **Unpollinated / self-incompatible flowers** | Verify mixed compatible cultivars (`NA-6`, `Krishna`, `Chakaiya`) and morning/evening honeybee activity[^morton_1987_emblic][^priyanka_2025_si] |
| Internal brown flesh turning into dark, corky, gummy surface spots (especially `'Francis'`) | **Boron-responsive fruit necrosis** (non-pathogenic) | Apply bi-monthly foliar borax sprays in September and October rather than fungicides[^morton_1987_emblic] |
| Webbed frass tunnels and bark-chewing along trunk or forks | **Bark-eating caterpillar** (*Indarbela* / *Inderbella tetronis*) | Clear frass webbing cleanly, probe gallery, and treat holes per local extension guidance (TNAU uses spot kerosene drop in tunnel)[^tnau_amla][^eagri_lec31][^morton_1987_emblic] |
| Swollen monsoon shoot tips with side branching underneath | **Apical shoot gall caterpillar** (or TNAU stem-swelling pruning trigger) | Cut off infected apical galls cleanly; consult TNAU threshold if severe[^tnau_amla][^morton_1987_emblic] |
| Circular reddish solitary or clustered pustules on leaves and fruits | **Amla rust** (*Ravenelia emblicae*, also leaf rust *Phakopsora* / *Bestonea*) | Maintain open pruned canopy; TNAU uses `0.2%` Mancozeb at `7–28` day intervals July–September if endemic[^tnau_amla][^eagri_lec31][^morton_1987_emblic] |

[^morton_1987_emblic]: https://hort.purdue.edu/newcrop/morton/emblic.html
[^tnau_amla]: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
[^eagri_lec31]: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
[^priyanka_2025_si]: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
