---
type: Procedure
title: 'Establish Natal Plum: Tip-Notched Propagation, Coastal Drainage, Pollinator Pairing, and Dwarf Reversion Pruning'
description: 'How to root reluctant Carissa macrocarpa cuttings via on-branch notching or layering, space coastal barrier hedges, prevent limestone chlorosis and root rot, and maintain dwarf growth habits.'
status: draft
sources:
- id: morton_np
  title: 'Carissa (Carissa macrocarpa / C. grandiflora) - Julia Morton, Fruits of Warm Climates'
  resource: 'https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm'
- id: sanbi_np
  title: 'Carissa macrocarpa (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/carissa-macrocarpa'
- id: ncsu_np
  title: 'Carissa macrocarpa - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/'
- id: uf_sarasota_np
  title: 'Low-Maintenance Landscaping Shrubs: Natal Plum - UF/IFAS Extension Sarasota County'
  resource: 'https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/'
- id: uf_assess_np
  title: 'Carissa macrocarpa Assessment - UF/IFAS Assessment of Non-Native Plants'
  resource: 'https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/natal-plum.md
  claims:
  - id: np-est-notch-cuttings-layering
    kind: recommendation
    statement: 'Because fresh stem cuttings of Carissa macrocarpa root poorly and ooze latex, notch mature branch tips halfway through and leave them attached on the mother shrub for ~2 months to callus before severing and rooting ~30 days in moist sand, or use air-layering, ground-layering, or shield-budding.'
    applicability:
      conditions: 'Vegetative propagation of named fruiting or dwarf clones'
    quantity:
      property: on_plant_callus_notch_period
      unit: d
      value: 60
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Tip-notching halfway 2 months on shrub + 30 d sand rooting; layering/budding'
    - source_id: ncsu_np
      relation: supports
      locator: 'Cultivar propagation preserving Boxwood Beauty, Fancy, Tomlinson'
  - id: np-est-coastal-drainage-pollinizers
    kind: recommendation
    statement: 'Plant Natal plum 1 m apart for dense coastal hedges (or 2-3 m apart for fruiting bushes) in full-sun, well-drained sand or loam (pH 6.0-8.0), pair named fruiting lines with pollen-fertile partners (or Torrey Pines / Frank), protect young stems below 29 F (-1.7 C), and never waterlog heavy clay.'
    applicability:
      conditions: 'Coastal barriers, limestone beds, and cold-margin microclimates'
    quantity:
      property: hedge_plant_spacing
      unit: m
      value: 1
    evidence:
    - source_id: sanbi_np
      relation: supports
      locator: '1 m hedge spacing and sheltered frost protection'
    - source_id: morton_np
      relation: supports
      locator: '29 F young frost cutoff, no waterlogging, limestone trace minerals, pollinator pairing'
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'pH 6.0-8.0, salt tolerance, wet-weather blight avoidance'
    - source_id: uf_assess_np
      relation: supports
      locator: 'Non-invasive status in Florida landscape settings'
  - id: np-est-reversion-and-glove-ppe
    kind: recommendation
    statement: 'Prune away vigorous tall vertical shoots emerging from compact or dwarf Natal plum cultivars (such as Boxwood Beauty, Green Carpet, or Prostrata) to prevent foliage reversion, wearing leather gloves and eyewear to guard against 1-2 inch forked Y-spines and irritating white latex sap.'
    applicability:
      conditions: 'Dwarf cultivar maintenance and structural pruning'
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Vigorous reversion shoot removal in dwarf selections'
    - source_id: ncsu_np
      relation: supports
      locator: '1-inch 2-pronged spines, dwarf cvs, latex sap handling warning'
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'Sap skin irritation caution'
---
This procedure guides propagation, coastal site preparation, cross-pollinator selection, and structural maintenance for [Natal plum](../crops/natal-plum.md) (*Carissa macrocarpa*).

## 1. Propagate Named Clones via On-Bush Tip Notching or Layering

- <a id="np-est-notch-cuttings-layering"></a>**Solving slow rooting & sap bleed:** Untreated fresh cuttings root slowly and seal poorly because of sticky white latex.[^morton_np] For true-to-type fruiting or dwarf clones (`'Fancy'`, `'Tomlinson'`, `'Boxwood Beauty'`, `'Green Carpet'`), use **on-shrub tip notching**:[^morton_np][^ncsu_np]
  1. Wearing gloves and eyewear, cut a mature terminal shoot **halfway through** about `10–15 cm` below the tip and bend it gently so the cut gapes slightly without breaking off.[^morton_np]
  2. Leave the notched shoot **attached on the mother plant for ~2 months (`~60 days`)** while a thick heel callus forms.[^morton_np]
  3. Sever cleanly below the callused notch and plunge into warm coarse damp sand; roots emerge cleanly in **~30 days**.[^morton_np]
- **Alternative methods:** **Ground-layering** low arching branches, **air-layering**, or **shield-budding** onto fresh-seeded rootstocks succeed reliably (wash fresh seeds clean of berry pulp; older stored seed loses viability quickly).[^morton_np][^sanbi_np]

## 2. Site in Full Sun, Coastal Drainage & Compatible Pairings

- <a id="np-est-coastal-drainage-pollinizers"></a>**Light, soil & spacing:**
  - **Hedge barriers vs. fruit bushes:** Plant **~`1 m` apart** for an impenetrable coastal windbreak/dune hedge (`rated non-invasive in UF/IFAS Florida assessments`), or **`2–3 m` apart** for easy all-around fruit picking.[^sanbi_np][^uf_assess_np] Choose **full sun**—shade suppresses star-white blossoms and berries.[^morton_np]
  - **Drainage & pH (`6.0–8.0`):** *Carissa macrocarpa* shrugs off intense ocean salt spray and poor coral/limestone sand, but **suffocates quickly in waterlogged soils** where *Phytophthora* and *Pythium* attack roots.[^morton_np][^uf_sarasota_np] On high-pH oolitic limestone, supplement light fertilizer with foliar/drench **minor trace elements** (`Fe/Mn/Zn`) to prevent interveinal yellowing.[^morton_np]
- **Pollinator pairing & cold limit:** If growing fruit, avoid relying on a solitary bush of an uncertain clone—interplant diverse seedlings or include a known male-acting pollenizer (`'Torrey Pines'` or `'Frank'`) so night-flying hawkmoths set full crops.[^morton_np] Outside frost-free climates (`USDA 9a–10b` / sheltered `8A`), cover young bushes whenever temps dip near **`29 °F` (`-1.7 °C`)**, or pot and overwinter indoors (`mature limit ~25 °F / -3.9 °C`).[^morton_np][^ncsu_np]

## 3. Prune Dwarf Reversions & Handle Sap Safely

- <a id="np-est-reversion-and-glove-ppe"></a>**PPE first:** Forked Y-shaped thorns (`to 1–2 in / 2.5–5 cm`) inflict sharp puncture wounds coated with irritating milky sap; always wear **leather gloves, long sleeves, and safety glasses**, and wash sap off skin promptly with soap and water.[^ncsu_np][^uf_sarasota_np]
- **Stop dwarf reversion:** Prostrate and dwarf cultivars (`'Green Carpet'`, `'Boxwood Beauty'`, `'Prostrata'`) periodically throw aggressive upright thorny "reversion" canes; clip these flush back to base collars as soon as spotted so they do not overtake the dwarf habit.[^morton_np][^ncsu_np] Keep overhead irrigation off dense wet foliage to discourage *Rhizoctonia* web/thread blight.[^morton_np][^uf_sarasota_np]

[^morton_np]: Julia F. Morton, *Carissa (Carissa macrocarpa)*, *Fruits of Warm Climates* hosted at Growables (`https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm`).
[^sanbi_np]: SANBI PlantZAfrica, *Carissa macrocarpa* (`https://pza.sanbi.org/carissa-macrocarpa`).
[^ncsu_np]: North Carolina State Extension Plant Toolbox, *Carissa macrocarpa* (`https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/`).
[^uf_sarasota_np]: UF/IFAS Extension Sarasota County, *Low-Maintenance Landscaping Shrubs: Natal Plum* (`https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/`).
[^uf_assess_np]: UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas, *Carissa macrocarpa* (`https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/`).
