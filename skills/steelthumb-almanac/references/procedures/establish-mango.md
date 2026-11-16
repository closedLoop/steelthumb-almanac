---
type: Procedure
title: "Establish, prune, stress-manage pre-bloom, fertilize, and diagnose mango"
description: "Site selection, rootstock choice, compact vs standard tree spacing, controlled dry pre-bloom stress, low-nitrogen/high-potash fertility, post-harvest nodal pruning, and bloom/fruit disease diagnostics for Mangifera indica."
status: draft
sources:
  - id: uf-mg216
    title: "UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG216/pdf
  - id: ctahr-hc2
    title: "University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf
  - id: qld-bally-stress
    title: "Bally et al. (2000), Qld DPI / Acta Horticulturae — Pre-flowering water stress on mango"
    resource: https://era.dpi.qld.gov.au/id/eprint/9022/
  - id: amia-water-stress
    title: "Australian Mango Industry Association — Mango Water Stress and Irrigation"
    resource: https://www.industry.mangoes.net.au/resources/resources-library/water-stress/
  - id: amia-pruning
    title: "Australian Mango Industry Association — Best Practice Resource: Pruning Mature Mango Trees"
    resource: https://www.industry.mangoes.net.au/cmsb/media/2-bpr-final_pruning-mature-trees_upload.pdf
  - id: ramirez-davenport-2010
    title: "Ramírez & Davenport (2010) — Mango flowering physiology (FAO AGRIS)"
    resource: https://agris.fao.org/search/en/providers/122535/records/65de3ac40f3e94b9e5cc22d3
  - id: uf-stlucie-disease
    title: "UF/IFAS St. Lucie Extension — Managing Anthracnose and Powdery Mildew on Mango Tree"
    resource: https://blogs.ifas.ufl.edu/stlucieco/2024/03/13/managing-anthracnose-and-powdery-mildew-on-mango-tree/
  - id: ctahr-pd48
    title: "University of Hawaii CTAHR (PD-48) — Mango Anthracnose"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-48.pdf
  - id: morton-mango
    title: "Julia F. Morton, Fruits of Warm Climates — Mango"
    resource: https://hort.purdue.edu/newcrop/morton/mango_ars.html
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: cultivars-and-rootstocks
      kind: recommendation
      statement: "Select grafted trees on rootstocks adapted to local soil (polyembryonic 'Turpentine' on alkaline calcareous limestone) and favor damp-tolerant selections such as 'Fairchild' or 'Carrie' where flowering coincides with humid weather."
      evidence:
        - source_id: uf-mg216
          relation: supports
          locator: "Cultivars and Rootstocks"
        - source_id: ctahr-hc2
          relation: supports
          locator: "Varieties"
    - id: site-mound-and-spacing
      kind: recommendation
      statement: "Plant in full sun away from structures and frost pockets at 25–30+ ft for uncontained yard trees or maintain compact 12–15 ft pruned canopies; raise 2–3 ft by 4–10 ft mounds in periodically flooded soils."
      quantity:
        property: standard_yard_spacing
        min: 25
        max: 30
        unit: ft
      evidence:
        - source_id: uf-mg216
          relation: supports
          locator: "Spacing and Planting"
        - source_id: ctahr-hc2
          relation: supports
          locator: "Spacing"
    - id: prebloom-stress-nutrition-pruning
      kind: recommendation
      statement: "Withhold irrigation from final post-harvest flush maturation until panicle emergence (2+ months) to reduce late flushing and boost flowering (+20.5% flowering terminals and +17% yield reported in 'Kensington Pride' trials), resume watering once blooms open, prune immediately post-harvest just behind a growth node keeping 2–3 shoots and open-center light while whitewashing sun-exposed limbs, and transition bearing trees to zero/low nitrogen (leaf N 1.1–1.4%) with potassium, calcium, and chelated FeEDDHA on alkaline sites."
      quantity:
        property: prebloom_dry_rest_minimum
        value: 2
        unit: mo
      evidence:
        - source_id: qld-bally-stress
          relation: supports
          locator: "Abstract — pre-flowering stress trial"
        - source_id: amia-water-stress
          relation: supports
          locator: "Pre-flowering water stress vs bloom irrigation"
        - source_id: amia-pruning
          relation: supports
          locator: "Nodal cuts, height control, and leaf N balance"
        - source_id: ramirez-davenport-2010
          relation: supports
          locator: "Flush rest age and floral promoter"
        - source_id: uf-mg216
          relation: supports
          locator: "Fertilizer and Foliar Micronutrients"
    - id: bloom-disease-and-diagnostics
      kind: recommendation
      statement: "Separate wet-weather anthracnose (Colletotrichum gloeosporioides; black necrotic panicle lesions and tear-stain fruit rot) from cool dry-spring powdery mildew (Oidium mangiferae; powdery white dust on blossoms); initiate protective copper or sulfur sprays at 1/4 panicle elongation before flowers open cleanly while removing any stunted Fusarium mangiferae malformed panicles and avoiding excess nitrogen on low-calcium acid sands that provokes soft-nose / jelly-seed."
      evidence:
        - source_id: uf-stlucie-disease
          relation: supports
          locator: "Differentiating anthracnose and powdery mildew"
        - source_id: ctahr-pd48
          relation: supports
          locator: "Symptoms and pre-bloom control"
        - source_id: uf-mg216
          relation: supports
          locator: "Disease Control and Soft-Nose"
        - source_id: morton-mango
          relation: supports
          locator: "Pests, Diseases, and Malformation"
  relations:
    - predicate: applies_to
      target: /crops/mango.md
---

# Establish, prune, stress-manage pre-bloom, fertilize, and diagnose mango

Follow this establishment, canopy-management, and bloom-protection workflow for [mango](../crops/mango.md).

## Cultivar, rootstock, and site preparation

<a id="cultivars-and-rootstocks"></a>
1. **Match rootstock and race to soil & humidity:** Buy grafted nursery stock rather than planting unknown seeds from monoembryonic varieties.[^uf-mg216][^ctahr-hc2] On calcareous limestone rock or high-pH coastal sands, choose trees budded onto vigorous polyembryonic **`'Turpentine'`** rootstock; in persistently humid bloom regions, prioritize less anthracnose-sensitive cultivars (such as `'Fairchild'`, `'Carrie'`, or selected polyembryonic lines) over highly disease-prone floras.[^uf-mg216][^ctahr-hc2]

<a id="site-mound-and-spacing"></a>
2. **Select sun, airflow, and mound drainage:** Place trees in unobstructed full sun (`>=8 h/day`) with generous clearance from buildings and electrical lines (`25–30+ ft` apart if letting standard grafted trees reach full stature, up to `35–40 ft` in deep rich soils).[^uf-mg216][^ctahr-hc2] On tight lots or managed home orchards, commit to annual post-harvest heading to hold trees permanently at **`12–15 ft`** tall and wide (`~10–15 ft` spacing).[^uf-mg216] Where rainwater ponds or water tables sit shallow, heap up a sloping mound **`2–3 ft` high and `4–10 ft` wide** before planting; set the rootball slightly proud of surrounding grade, water thoroughly, and ring-mulch `2–6 in` deep without touching the trunk bark.[^uf-mg216][^ctahr-hc2]

## Flowering synchronization, nutrition, and post-harvest pruning

<a id="prebloom-stress-nutrition-pruning"></a>
Because mango fruit forms strictly on terminal stems, orchard management revolves around **resting mature vegetative shoots** instead of stimulating continuous leaf flushes:[^ramirez-davenport-2010][^amia-pruning]

1. **Pre-bloom dry rest & flush synchronization:** Withhold supplemental irrigation once post-harvest vegetative flushes harden (`2+ months` before typical bloom) until panicles emerge; controlled pre-flowering drought reduces competing late leaf flushes and raised flowering terminals by `20.5%` and fruit yield by `17%` in two of three trial years on `'Kensington Pride'`.[^ctahr-hc2][^qld-bally-stress][^amia-water-stress] As soon as panicles open, **resume irrigation cleanly** because severe drought during bloom and early fruit set drops flowers and reduces fruit retention.[^amia-water-stress] (Where commercial synchronized foliar sprays are used, resting shoot age and post-harvest tip pruning determine whether `KNO3` releases floral vs vegetative buds.[^ramirez-davenport-2010])
2. **Annual post-harvest nodal pruning:** Within **`2–4 weeks` after harvest** (never late in fall/winter when it deletes next season's flower wood), prune to remove tall uprights (`30–50 cm` below the target canopy height) and open interior sunlit fruit corridors while avoiding heavy cuts into limbs thicker than `1 cm` unless restructuring an overgrown tree.[^uf-mg216][^amia-pruning] Cut cleanly behind a **growth node** so **`2–3` uniform fruiting terminals** develop together, coat newly exposed bare bark with white water-based paint against sunscald, and keep home trees at `12–15 ft` for reachability and spray penetration.[^amia-pruning][^uf-mg216]
3. **Transition nutrition away from nitrogen:** During years `1–3` apply small light N-P-K feedings every `1–2 months` to build framework (`FeEDDHA` soil drench + Zn/Mn/B foliage sprays on high-pH rock).[^uf-mg216] Once trees begin bearing (`year 4+`), eliminate or sharply reduce nitrogen (`1.1–1.4%` optimum leaf N—excess N above `1.4%` drives vegetative flushes at the expense of flowers and worsens soft-nose breakdown), relying instead on potassium-rich formulas such as **`6-3-16`** or **`0-0-22`**, calcium on acid sands, and seasonal micronutrients.[^uf-mg216][^amia-pruning]

## Diagnostics & field investigation: separating bloom blights and decline

<a id="bloom-disease-and-diagnostics"></a>
Inspect unopened panicles, mature leaves, and internal fruit flesh to choose the right intervention:

- **Wet-weather dark panicle blight & fruit tear-stains (*Colletotrichum gloeosporioides*, anthracnose):** Rain, dew, or overhead sprinklers during flowering produce black necrotic flecks on floral stalks, flower drop, tiny black "pin-spot" latent fruit infections, and sunken black streaks down ripe fruit shoulders (`tear-stain`).[^uf-stlucie-disease][^ctahr-pd48] Maintain open-center sunlight, never overhead-irrigate blooming trees, and initiate protectant fungicides (e.g., approved copper sprays) starting when panicles reach **`1/4` length before blossoms open**, continuing every `10–21 days` during wet fruit set.[^uf-mg216][^ctahr-pd48]
- **Cool dry-spring powdery white bloom coating (*Oidium mangiferae*, powdery mildew):** Unlike anthracnose, powdery mildew thrives in **cool, dry breezy weather** (`~68–80 °F` with morning dew but little rain), dusting panicles, sepals, and tiny fruitlets with white powdery growth that turns brown and sheds fruit prematurely.[^uf-stlucie-disease][^uf-mg216] Scout closely from panicle emergence and apply wettable **sulfur** at early panicle development (`1/4` length) rather than waiting for powdery white mats; never spray sulfur when daytime temperatures exceed label limits (`>90 °F`) or mix incompatibly with oil.[^uf-stlucie-disease][^uf-mg216]
- **Crowded deformed "witches'-broom" panicles (*Fusarium mangiferae*, mango malformation):** Thickened, compact, stunted floral axes crowded with sterile buds carry persistent fungal inoculum—prune back infected shoots with sanitized blades and bag/dispose cleanly.[^uf-mg216][^morton-mango]
- **Soft-nose / jelly-seed flesh breakdown vs micronutrient decline:** Fruit ripening prematurely at the stem nose or breaking down into watery translucent jelly around the seed correlates with **over-maturity on the tree**, excess nitrogen, and **calcium deficiency on low-pH sandy soils**; pale interveinal leaf scorch ("mango decline") points to Mn/Fe lockup on calcareous soils needing foliar Mn + soil `FeEDDHA`.[^uf-mg216]

[^uf-mg216]: [UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG216/pdf).
[^ctahr-hc2]: [University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf).
[^qld-bally-stress]: [Bally et al. (2000), Qld DPI / Acta Horticulturae — Pre-flowering water stress on `'Kensington Pride'` mango](https://era.dpi.qld.gov.au/id/eprint/9022/).
[^amia-water-stress]: [Australian Mango Industry Association — Mango Water Stress and Irrigation](https://www.industry.mangoes.net.au/resources/resources-library/water-stress/).
[^amia-pruning]: [Australian Mango Industry Association — Best Practice Resource: Pruning Mature Mango Trees](https://www.industry.mangoes.net.au/cmsb/media/2-bpr-final_pruning-mature-trees_upload.pdf).
[^ramirez-davenport-2010]: [Ramírez & Davenport (2010) — Mango flowering physiology (FAO AGRIS)](https://agris.fao.org/search/en/providers/122535/records/65de3ac40f3e94b9e5cc22d3).
[^uf-stlucie-disease]: [UF/IFAS St. Lucie Extension — Managing Anthracnose and Powdery Mildew on Mango Tree](https://blogs.ifas.ufl.edu/stlucieco/2024/03/13/managing-anthracnose-and-powdery-mildew-on-mango-tree/).
[^ctahr-pd48]: [University of Hawaii CTAHR (PD-48) — Mango Anthracnose](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-48.pdf).
[^morton-mango]: [Julia F. Morton, Fruits of Warm Climates — Mango](https://hort.purdue.edu/newcrop/morton/mango_ars.html).
