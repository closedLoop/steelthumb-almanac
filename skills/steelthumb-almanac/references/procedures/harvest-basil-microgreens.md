---
type: Procedure
title: 'Diagnose, Harvest at First True Leaf, and Avoid Chilling Injury in Basil Microgreens'
description: 'Canopy disease vs mucilage diagnosis, first true-leaf one-cut harvest, afternoon harvest advantage, and critical 54–55 F (12–13 C) chilling-safe postharvest storage for Ocimum basilicum microgreens.'
status: draft
sources:
  - id: vt_basil_mucilage
    title: 'The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks'
    resource: 'https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361'
  - id: cornell_downy_mildew
    title: 'Managing Basil Downy Mildew in the Greenhouse — Cornell Vegetables'
    resource: 'https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/'
  - id: uconn_downy_mildew
    title: 'Downy Mildew on Basil in the Greenhouse (EXT034) — UConn Extension'
    resource: 'https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/'
  - id: ncsu_fusarium_basil
    title: 'Fusarium Wilt of Basil — NC State Extension Growing Small Farms'
    resource: 'https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
  - id: egro_chilling_e306
    title: 'Preventing Chilling Injury on Sweet Basil — e-GRO Edible Alert Vol. 3 No. 6'
    resource: 'https://e-gro.org/pdf/E306.pdf'
  - id: rutgers_fs1283
    title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension (FS1283)'
    resource: 'https://extension.rutgers.edu/fs1283'
  - id: purdue_foodlink
    title: 'Microgreens — FoodLink, Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/basil-microgreens.md
  claims:
    - id: mucilage-vs-pathogen-diagnostics
      kind: recommendation
      statement: 'Distinguish healthy day 1–3 translucent mucilage halos around hydrated basil seeds and collar root hairs from cold-wet Pythium/Rhizoctonia damping-off, seed-borne Fusarium wilt stem streaks, Peronospora belbahrii downy mildew (vein-bounded yellowing above with gray-purple underside spores), and whole-tray cobwebby mold requiring disposal.'
      evidence:
        - source_id: vt_basil_mucilage
          relation: supports
          locator: 'Normal translucent/cloudy polysaccharide mucilage capsule around newly hydrated basil seed'
        - source_id: cornell_downy_mildew
          relation: supports
          locator: 'Downy mildew vein-bounded chlorosis mistaken for N deficiency and underside gray-purple sporulation'
        - source_id: uconn_downy_mildew
          relation: supports
          locator: 'Downy mildew symptom onset (5–10 d post-infection) and wet canopy threshold'
        - source_id: ncsu_fusarium_basil
          relation: supports
          locator: 'Seed-borne Fusarium stem streaking and sudden seedling wilt'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Whole-tray disposal for fuzzy canopy mold'
    - id: harvest-at-first-true-leaf
      kind: recommendation
      statement: 'Harvest basil microgreens dry and cleanly above the media with sanitized sharp scissors when the first true-leaf pair expands (~12–19 days for green types, averaging 19 d and 7.5 oz/tray at 6.5 g seed in Johnny''s Genovese/Italian trials; ~25.5 d and 5.5–6 oz for purple Red Rubin/Dark Opal), optionally scheduling afternoon (~4 PM) cuts to elevate leaf carbohydrate reserves.'
      quantity:
        property: days_to_harvest
        unit: d
        min: 12
        max: 25.5
        basis: 'first true-leaf harvest window (12–19 d green cultivars; up to ~25.5 d purple cultivars)'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '944M (19 d, 7.5 oz) vs 924MG/902M (25.5 d, 5.5–6 oz) harvested at first true leaf'
        - source_id: usu_microgreens
          relation: supports
          locator: '12–16 d estimated harvest at first true leaf (dense 28 g flat)'
        - source_id: egro_chilling_e306
          relation: supports
          locator: 'Afternoon (4 PM) harvest improves soluble starch reserves and reduces chilling injury vs 8 AM cuts'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Sharp scissor clean cut and dry media avoidance'
    - id: chilling-safe-storage-54-55f
      kind: recommendation
      statement: 'Never refrigerate cut Ocimum basilicum microgreens at 38–41 °F brassica temperatures or near ice packs: store dry unwashed packs at 54–55 °F (12–13 °C) and 90–95% RH (watching closely for Botrytis if moisture condenses), or market live rooted trays/clamshells and wash home cuts gently only immediately prior to plating.'
      quantity:
        property: optimal_postharvest_storage_temperature
        unit: degF
        min: 54
        max: 55
        basis: 'chilling-safe fresh basil storage (12–13 °C) preventing necrotic blackening below 50–54 °F'
      evidence:
        - source_id: egro_chilling_e306
          relation: supports
          locator: 'Chilling injury symptoms and threshold below 50–54 °F (10–12 °C); never use ice packs'
        - source_id: rutgers_fs1283
          relation: supports
          locator: '54–55 °F (12–13 °C) at 90–95% RH optimal basil storage and Botrytis humidity balance'
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: 'Live tray marketing avoids cold-chain blackening; general 41 °F rule does not suit basil'
        - source_id: purdue_foodlink
          relation: supports
          locator: 'Gentle running-water rinse immediately prior to raw service away from raw meat'
---

Inspect, cut, and store [Basil Microgreens](../crops/basil-microgreens.md) using sanitation controls in [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), noting two non-negotiable basil exceptions: mucilage halo diagnosis at emergence and **chilling-safe (`54–55 °F`) postharvest handling**.

<a id="mucilage-vs-pathogen-diagnostics"></a>
## 1. Pre-Harvest Diagnostic Triage

| Observed Sign | Likely Diagnosis | Action |
| :--- | :--- | :--- |
| Cloudy/translucent **gelatinous beads** hugging single seeds on days 1–3 | Normal pericarp **polysaccharide mucilage** | Keep calm — **do not treat as mold**. Hold warm (`74 °F`) and refrain from over-misting [^vt_basil_mucilage][^usu_microgreens]. |
| Cottony white/gray spiderweb mycelium bridging seedlings & wet stems | Canopy mold or cold-wet damping-off (*Pythium*/*Rhizoctonia*) | Discard entire affected tray (`PSU`), sanitize flats, raise media temperature to `70–75 °F+`, lower seed rate, and add fan movement [^psu_food_safety][^psu_growing_microgreens]. |
| Vein-bounded upper leaf yellowing **+ dirty gray-purple fuzz underneath** | **Basil downy mildew** (*Peronospora belbahrii*) | Easily confused with nitrogen deficiency — flip leaves to check undersides! Bag gently (`fans off`) and remove whole flat; cut canopy RH `<85%` and verify steam-treated seed [^cornell_downy_mildew][^uconn_downy_mildew]. |
| Brown stem streaks, asymmetric stunted cotyledons, sudden wilt | Seed-borne ***Fusarium* wilt** (*F. oxysporum* f. sp. *basilici*) | Remove and discard lot; disinfect benches; switch seed lot (purple lines show partial resistance) [^ncsu_fusarium_basil]. |
| Dark brown/black sunken interveinal leaf patches **after refrigeration** | **Chilling injury (`<50–54 °F`)** | Not a sprayable disease — immediately raise storage/holding temperature to `54–55 °F` (`12–13 °C`) [^egro_chilling_e306][^rutgers_fs1283]. |

<a id="harvest-at-first-true-leaf"></a>
## 2. True-Leaf Harvest Timing & Clean Cut

- **Wait for first true-leaf expansion:** Unlike rapid mustard or radish cotyledon cuts, basil microgreens develop quintessential clove-sweet essential oil aroma as the **first pair of true leaves** expands cleanly above smooth oval cotyledons (`~12–16 d` in dense USU shelves; `avg. 19 d` and `7.5 oz` at `6.5 g/tray` in Johnny's `'Italian Large Leaf'` trials; `avg. 25.5 d` and `5.5–6 oz` in purple `'Red Rubin'` / `'Dark Opal'`) [^usu_microgreens][^johnny_yield_trial].
- **Prefer late-afternoon harvest when cutting for storage:** Research reported by e-GRO shows basil harvested late afternoon (`~4 PM`) maintains higher tissue starch/sugar reserves and resists chilling injury significantly better than early-morning (`8 AM`) harvests [^egro_chilling_e306].
- **One-cut clean scissor technique:** Cut dry canopies strictly above media height with sanitized sharp scissors or razor-sharp blades (keeping perlite and media particles out and avoiding bruising delicate stems) [^psu_growing_microgreens].

<a id="chilling-safe-storage-54-55f"></a>
## 3. Critical Chilling-Safe Storage (`54–55 °F`) & Serving Hygiene

- **NEVER store cut basil at `38–41 °F`:** Unlike chill-tolerant beet, chard, and brassica microgreens stored at `41 °F` [^psu_growing_microgreens], tropical *Ocimum basilicum* blackens, drops leaves, and loses fragrance rapidly below **`50–54 °F` (`10–12 °C`)** [^egro_chilling_e306][^rutgers_fs1283]. Never pack cut basil against ice packs in coolers!
- **Commercial holding (`54–55 °F` / `12–13 °C`, `90–95% RH`) OR Live-Tray Sales:** Keep unwashed, surface-dry harvested basil in ventilated food-grade clamshells at `54–55 °F` (`Rutgers FS1283`), inspecting closely against *Botrytis* if humidity condenses inside lids [^rutgers_fs1283]. For longest kitchen or restaurant shelf life, sell rooted **live trays** or vented live clamshells (`PSU`, `Johnny's`) held warm in daylight until snip-to-order [^psu_growing_microgreens].
- **Consumer raw-service rinse:** Advise home users and chefs to keep unwashed microgreens separated from raw meat/poultry and rinse gently under clean running potable water **only immediately before raw plating** so residual moisture never triggers blackening in storage [^purdue_foodlink][^psu_food_safety].

[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^cornell_downy_mildew]: [Cornell Vegetables: Managing Basil Downy Mildew in the Greenhouse](https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/)
[^uconn_downy_mildew]: [UConn Extension: Downy Mildew on Basil in the Greenhouse (EXT034)](https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/)
[^ncsu_fusarium_basil]: [NC State Extension: Fusarium Wilt of Basil](https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^egro_chilling_e306]: [e-GRO Edible Alert E306: Preventing Chilling Injury on Sweet Basil](https://e-gro.org/pdf/E306.pdf)
[^rutgers_fs1283]: [Rutgers Cooperative Extension FS1283: Basil Postharvest Handling and Food Safety](https://extension.rutgers.edu/fs1283)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
