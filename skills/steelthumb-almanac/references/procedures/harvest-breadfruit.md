---
type: Procedure
title: Harvest, Drain Latex, and Store Breadfruit
description: Picking firm Stage 3–4 mature green starchy breadfruit versus soft Stage 5 sweet ripe fruit ~15–19 weeks from bloom using pole-net catchers, draining white latex stem-down before washing, preventing sub-12 °C chilling scald, and fermenting traditional mā.
status: draft
sources:
- id: ntbg-guide-2014
  title: "Breadfruit Production Guide (2nd ed.) — Elevitch, Ragone, & Cole (2014)"
  resource: https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf
- id: ctahr-fn37
  title: "Breadfruit: Postharvest Quality-Maintenance Guidelines (F_N-37) — Paull & Chen (2014), UH-CTAHR"
  resource: https://www.growables.org/information/TropicalFruit/documents/BreadfruitCTAHR3.pdf
- id: ctahr-fn36
  title: "Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life (F_N-36) — Love, Chen, & Paull (2014), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: ctahr-fn68
  title: "Making Mā: Fermented Breadfruit (FN-68) — Lincoln et al. (2026), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/FN-68.pdf
- id: ntbg-cooking
  title: Breadfruit Cooking & Preparation Guide — NTBG Breadfruit Institute
  resource: https://ntbg.org/breadfruit/food/cooking/
- id: usda-sr28-breadfruit
  title: USDA SR28 Nutrient Profile (#09059, Raw Breadfruit)
  resource: https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/breadfruit.md
  claims:
  - id: starchy-green-vs-sweet-soft-stages
    kind: descriptive
    statement: "Breadfruit reaches full starchy maturity in ~15–19 weeks from bloom: pick firm Stage 3–4 mature green fruit (flattened/smooth broad polygons, dark withered stigmas, light yellow-green skin brightening, dried oxidized brown sap beads on rind) as a gluten-free starch staple (~27.1 g carbohydrate/100 g), or allow Stage 5 softening and yellow-brown ripening for sweet raw desserts and acidic lactic mā fermentation (pH 3.5–4.0)."
    quantity:
      property: weeks_from_bloom_to_maturity
      unit: weeks
      min: 15
      max: 19
      basis: typical bloom-to-harvest development span across mature breadfruit cultivars
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Five-stage visual maturity guide (pp. 16–18) and 15–19 week fruiting timing
    - source_id: ctahr-fn36
      relation: supports
      locator: Breadfruit mature green vs ripening cues (p. 3)
    - source_id: ctahr-fn68
      relation: supports
      locator: Mature-stage lactic fermentation into mā (pH 3.5–4.0)
    - source_id: usda-sr28-breadfruit
      relation: supports
      locator: Raw carbohydrate (~27.1 g/100 g) and fiber (4.9 g/100 g) nutrient table
  - id: pole-harvest-and-impact-safety
    kind: recommendation
    statement: "Never allow commercial fruit to drop to the ground (impacts bruise pulp internally and hasten softening in 1–3 days) or climb untamed brittle trunks; pick pruned 4.5–5.5 m canopies using pole cutters fitted with catching nets while wearing hard hats and eye protection."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Pole/net harvest tools, no-drop food safety, hard hat/eye gear, and climb warning (pp. 20–21)
  - id: latex-draining-before-wash
    kind: recommendation
    statement: "Before washing harvested breadfruit with water, twist/snap or cut the stem flush close to the fruit shoulder without cutting into the rind, and stand fruit inverted (stem-down) on a clean rack for ~1 hour to overnight so sticky milky latex drains free instead of staining the skin."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Draining sap stem-down for ~1 hour without nicking skin (p. 19)
    - source_id: ctahr-fn36
      relation: supports
      locator: Allow latex to drain before water washing to avoid latex stain (p. 3)
    - source_id: ntbg-cooking
      relation: supports
      locator: Twist/snap stem and drain upside down hours before cooking
  - id: cooling-routes-and-chilling-limit
    kind: recommendation
    statement: "Maintain commercial mature-green fruit at 12–14 °C (90–95% RH, ~20 days life) and keep storage strictly >=12 °C to avoid brown chilling scald; weigh on-farm 10–15 minute ice-water cooling for rapid field-heat removal against commercial room/forced-air cooling (dry packhouses) to prevent surface water rot or skin browning."
    quantity:
      property: postharvest_storage_temp
      unit: degC
      min: 12
      max: 14
      basis: recommended chilling-safe mature green breadfruit holding range
    evidence:
    - source_id: ctahr-fn37
      relation: supports
      locator: 12–14 °C / 90–95% RH 20-day limit, sub-12 °C chilling injury, and commercial dry room cooling
    - source_id: ntbg-guide-2014
      relation: supports
      locator: On-farm 10–15 min ice-water hydrocooling and home-refrigeration trade-off (pp. 19, 22)
  - id: utensil-cleanup-and-fermentation
    kind: recommendation
    statement: "Wash cutting knives repeatedly during prep before resinous latex dries into sticky residue (or cook whole before peeling skin with a wide horizontal peeler); for multi-month ambient preservation, pack peeled, cored mature quarters in sealed sterile water/brine containers for lactic fermentation into acidic mā (pH 3.5–4.0)."
    evidence:
    - source_id: ntbg-cooking
      relation: supports
      locator: Repeated knife washing, post-cooking peeling, and horizontal-blade peelers
    - source_id: ctahr-fn68
      relation: supports
      locator: Clean anaerobic bucket/vessel mā fermentation workflow (pH 3.5–4.0)
---

# Harvest, Drain Latex, and Store Breadfruit

Maturity staging (`Stage 3–4` starchy green vs `Stage 5` soft sweet), impact-safe pole picking, inverted latex draining, cooling trade-offs, and preparation for [breadfruit](../crops/breadfruit.md).

## Firm mature green vs soft sweet stages

<a id="starchy-green-vs-sweet-soft-stages"></a>
Breadfruit matures in roughly **`15–19 weeks`** from flowering, with harvest timing strictly dictated by end culinary use:[^ntbg-guide-2014]
- **Small immature green:** Occasionally boiled or pickled for an artichoke-heart texture.[^ntbg-cooking]
- **Firm mature green (`Stage 3–4` savory staple):** Ideal starchy stage for roasting, steaming, frying, chips, and flour (`~27.1 g` carbohydrate and `4.9 g` dietary fiber per `100 g`, gluten-free). Look for full size, swollen flattened polygonal skin segments whose central points flatten smooth, dark brown/black withered stigmas, light brightening toward yellow-green, and sticky/dried oxidized brown sap beads speckling the skin.[^ntbg-guide-2014][^ctahr-fn36][^usda-sr28-breadfruit]
- **Soft ripe (`Stage 5` yellow-brown):** Softening flesh converts starch into free sugars—too soft for crisp chips or frying, best eaten raw as sweet pudding/dessert, pureed, or packed into traditional fermented **`mā`** paste (`pH 3.5–4.0`).[^ntbg-guide-2014][^ctahr-fn68][^ntbg-cooking]

## Impact-free pole harvesting and worker safety

<a id="pole-harvest-and-impact-safety"></a>
<a id="handling-cautions"></a>
Never allow fresh market breadfruit to drop onto dirt (soil contact creates food-safety rejects, and falling bruises soften flesh in `1–3 days`), and never climb tall untamed brittle branches without harness certification or catch falling `1–5.5 kg` fruit bare-handed.[^ntbg-guide-2014] On canopies maintained at `4.5–5.5 m`, twist stems off by hand from ground/platform or slice peduncles cleanly with a **pole pruner + padded catching net/basket** while wearing a **hard hat and eye protection**.[^ntbg-guide-2014]

## Draining latex before water contact

<a id="latex-draining-before-wash"></a>
Sticky white latex concentrates in the core, peduncle, and outer skin and turns tacky upon wetting.[^ntbg-guide-2014][^ctahr-fn36] Immediately after picking (or hours to a full day before kitchen prep):
1. Twist/snap or trim the stem flush near the fruit shoulder **without nicking the skin**.[^ntbg-guide-2014][^ntbg-cooking]
2. Invert the fruit **stem-end down on a clean rack for `~1 hour` to overnight** so resinous sap drips free rather than running down and staining the fruit.[^ntbg-guide-2014][^ctahr-fn36][^ntbg-cooking]
3. Wash whole fruit cleanly only after sap flow stops.[^ctahr-fn36]

## Cooling trade-offs and chilling injury

<a id="cooling-routes-and-chilling-limit"></a>
Hold commercial mature green breadfruit around **`12–14 °C` and `90–95% RH`** (up to **`~20 days`** storage).[^ctahr-fn37] Dropping below **`12 °C`** triggers chilling injury (skin brown scald and uneven core breakdown):[^ctahr-fn37]
- **Commercial shipping (`F_N-37`):** Favor dry room or forced-air cooling over water submersion to avoid trapping moisture and chilling-scald browning on unpeeled retail skins.[^ctahr-fn37]
- **On-farm direct/home prep (`Production Guide`):** Rapid `10–15 min` ice-water immersion quickly strips field heat if moving fruit swiftly to kitchen processing, and home refrigeration slows remaining latex flow cleanly even though the outer peel browns cosmetically.[^ntbg-guide-2014]

## Utensil care and lactic fermentation (`mā`)

<a id="utensil-cleanup-and-fermentation"></a>
During cutting and coring, **wash knife blades repeatedly** so resinous sap never dries onto steel or handles; peeling is much faster with wide horizontal peelers or after whole fruit have been roasted or steamed tender.[^ntbg-cooking] For long-term ambient preservation without refrigeration, submerge peeled cored mature quarters in clean potable water/brine inside sealed food-safe containers (or leaf-lined pits), where anaerobic lactic bacteria drop acidity to **`pH 3.5–4.0`** cleanly preserving starch for months (`mā`).[^ctahr-fn68]

[^ntbg-guide-2014]: [Elevitch, Ragone, & Cole (2014) — Breadfruit Production Guide, 2nd ed., NTBG & Hawaiʻi Homegrown Food Network](https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf)
[^ctahr-fn37]: [Paull & Chen (2014) — Breadfruit Postharvest Guidelines, UH-CTAHR F_N-37](https://www.growables.org/information/TropicalFruit/documents/BreadfruitCTAHR3.pdf)
[^ctahr-fn36]: [Love, Chen, & Paull (2014) — Harvest and Postharvest Tips, UH-CTAHR F_N-36](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^ctahr-fn68]: [Lincoln et al. (2026) — Making Mā: Fermented Breadfruit, UH-CTAHR FN-68](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/FN-68.pdf)
[^ntbg-cooking]: [NTBG Breadfruit Institute — Cooking & Preparation Guide](https://ntbg.org/breadfruit/food/cooking/)
[^usda-sr28-breadfruit]: [USDA SR28 Nutrient Profile (#09059) — Raw Breadfruit](https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf)
