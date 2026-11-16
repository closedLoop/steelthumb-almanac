---
type: Procedure
title: Manage Fertility, Staking, Pests, and Rotation in Cape Gooseberry
status: draft
sources:
  - id: morton_1987_cape_gooseberry
    title: 'Morton, J. 1987. Cape Gooseberry (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
  - id: uaex_cape_gooseberry
    title: 'University of Arkansas Division of Agriculture: Physalis peruviana (Cape Gooseberry / Golden Berry)'
    resource: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
  - id: ncsu_physalis_poison
    title: 'NC State Cooperative Extension Plant Toolbox: Physalis (Solanaceae Toxicity & Pollination)'
    resource: https://plants.ces.ncsu.edu/plants/physalis/
  - id: rhs_cape_gooseberry
    title: 'Royal Horticultural Society (RHS): Physalis peruviana'
    resource: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cape-gooseberry.md
  claims:
    - id: cape-gooseberry-withhold-excess-nitrogen
      kind: recommendation
      statement: 'Withhold supplemental high-nitrogen fertilization once plants establish; excessive nitrogen and soil moisture delay flowering and prevent bright orange fruit coloration.'
      evidence:
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Culture'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Soil'
    - id: cape-gooseberry-solanaceae-pest-rotation
      kind: recommendation
      statement: 'Monitor Cape gooseberry for cutworms, red spider mites, flea beetles, whiteflies, powdery mildew, and potato tuber moth (near potatoes), and replant blocks into rotated beds every 1 to 2 years to curb viral and root-rot decline.'
      quantity:
        property: planting_rotation_interval
        min: 1
        max: 2
        unit: year
        basis: recommended turnover to break perennial virus and root-rot accumulation
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Keeping Quality / Pests and Diseases'
    - id: cape-gooseberry-staking-pollinators
      kind: recommendation
      statement: 'Provide light stakes or low horizontal trellis wires for tall lax branches (0.9 to 1.8 m) and avoid broad insecticide sprays during bloom to protect specialist bee pollinators.'
      evidence:
        - source_id: rhs_cape_gooseberry
          relation: supports
          locator: 'Habit & growth'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Habit'
        - source_id: ncsu_physalis_poison
          relation: supports
          locator: 'Wildlife / Pollination'
---

Canopy support, nutritional restraint, pest monitoring, and block turnover for [Cape Gooseberry](../crops/cape-gooseberry.md).

## Steps

1. **Hold fertility lean during bloom and fruit fill:** <a id="cape-gooseberry-withhold-excess-nitrogen"></a>Do not side-dress with fast nitrogen fertilizers after establishment; let plants lean into reproduction so yellow purple-throated flowers set evenly and husks/berries color to deep golden-orange rather than staying smothered under rank `1.8 m` leafy shoots[^uaex_cape_gooseberry][^morton_1987_cape_gooseberry].
2. **Support tall lax canes cleanly:** <a id="cape-gooseberry-staking-pollinators"></a>Unlike low carpet-like annual ground cherries, *P. peruviana* branches grow `0.9–1.8 m` (`3–6 ft`) wide and split or trail in damp dirt during heavy fruit set[^rhs_cape_gooseberry][^uaex_cape_gooseberry]. Tie main stems loosely to wooden stakes or a simple two-wire trellis (`~0.6 m` and `~1.0 m` heights) to hold husks above wet mud. Preserve blooming flowers from daytime broad-spectrum sprays so general bees and specialist *Physalis* bees (*Colletes*, *Lasioglossum*) visit freely[^ncsu_physalis_poison].
3. **Scout key pests and damp-soil pathogens:** <a id="cape-gooseberry-solanaceae-pest-rotation"></a>
   - Check emerging seedlings for nocturnal **cutworms** (use protective collars).
   - Inspect dusty dry leaves for **red spider mites** and **whiteflies**, young foliage for **flea beetle** shot-holes, and warm dry stands for **powdery mildew**[^morton_1987_cape_gooseberry].
   - If planted near potatoes, inspect green stems and lantern husks for **potato tuber moth** tunneling and widen spatial separation next cycle[^morton_1987_cape_gooseberry].
4. **Cut back or replant on a `1–2` year cycle:** Although rootstocks in frost-free USDA Zone `8+` climates can overwinter and sprout again after spring cutback, Morton warns that **virus diseases and root rots accumulate sharply in multi-year stands and poorly drained sites**; replant fresh seed or clean stock into non-Solanaceae rotated ground every `1–2` years[^morton_1987_cape_gooseberry].
5. **Prevent volunteer livestock/pet browsing:** Pull pruned green stems, weeds, and fallen unripe husks cleanly from reach of horses, cattle, pets, and children because aerial green tissues carry solanine glycoalkaloids[^ncsu_physalis_poison][^morton_1987_cape_gooseberry].

## Diagnostics Summary

- **Rank giant bush (`~1.8 m`) with very few blossoms or slow coloring:** Excess nitrogen or heavy moisture; cut feeding completely and reduce water[^uaex_cape_gooseberry][^morton_1987_cape_gooseberry].
- **Yellowing wilting crowns on flat poorly drained plots:** Wet-soil root rot; move next planting onto sandy berms[^morton_1987_cape_gooseberry].

[^morton_1987_cape_gooseberry]: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
[^uaex_cape_gooseberry]: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
[^ncsu_physalis_poison]: https://plants.ces.ncsu.edu/plants/physalis/
[^rhs_cape_gooseberry]: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
