---
type: Procedure
title: "Harvest at physiological maturity, de-sap, ripen, and store mango"
description: "Shoulder, beak, internal-flesh, and dry-matter maturity tests, stem-attached picking and alkaline detergent de-sapping against sapburn, urushiol dermatitis and smoke cautions, warm ripening, and cold chilling thresholds for Mangifera indica."
status: draft
sources:
  - id: uf-mg216
    title: "UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG216/pdf
  - id: qld-mango-harvest
    title: "Business Queensland — Harvesting and Packing Mangoes"
    resource: https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/crops/fruit-veg/mango/harvest
  - id: ctahr-fn43
    title: "University of Hawaii CTAHR (F&N-43) — Postharvest Handling and Storage of Mango"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-43.pdf
  - id: ctahr-hc2
    title: "University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf
  - id: morton-mango
    title: "Julia F. Morton, Fruits of Warm Climates — Mango"
    resource: https://hort.purdue.edu/newcrop/morton/mango_ars.html
  - id: pmc-mangol-allergen
    title: "Berghea et al. (2021) — Mango allergy and 5-resorcinols / mangol (PMC8621529)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8621529/
  - id: pmc-mango-dermatitis
    title: "Yoo & Carius (2019) — Mango Dermatitis (PMC6861053)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6861053/
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: maturity-indicators
      kind: recommendation
      statement: "Mangoes reach harvest maturity roughly 100–150 days after bloom when shoulders rise above the stem insertion, the distal beak/nose fills, background green pales toward yellow (plus cultivar red blush), flesh right next to the stone turns pale yellow, and commercial dry matter meets cultivar minimums (commonly >=14%)."
      quantity:
        property: bloom_to_maturity_duration
        min: 100
        max: 150
        unit: days
      evidence:
        - source_id: uf-mg216
          relation: supports
          locator: "Harvest"
        - source_id: qld-mango-harvest
          relation: supports
          locator: "Maturity indicators and 14% dry matter"
        - source_id: ctahr-hc2
          relation: supports
          locator: "Harvesting"
    - id: desapping-and-urushiol-safety
      kind: recommendation
      statement: "Clip fruit leaving an initial 4 in (10 cm) stem stub or trim to 1/4 in (6 mm) stem-end-down over trays/absorbent liners and immediately wash in neutral/alkaline de-sapping solution (detergent or 10 g hydrated lime + 1 mL/L wetting agent) while wearing gloves and long sleeves; skin-contacted 5-resorcinol ('mangol') sap burns the mango rind ('sappy fingers'), triggers poison-ivy cross-reactive contact dermatitis within 8–72 hours if unwashed within 30 minutes, and never burn pruned mango wood because wood smoke carries volatile irritants."
      evidence:
        - source_id: qld-mango-harvest
          relation: supports
          locator: "De-sapping wash and sappy fingers"
        - source_id: morton-mango
          relation: supports
          locator: "Stem trimming and wood-smoke warning"
        - source_id: pmc-mangol-allergen
          relation: supports
          locator: "Mangol 5-resorcinol and urushiol rash kinetics"
        - source_id: pmc-mango-dermatitis
          relation: supports
          locator: "Wash within 30 min, peeling avoidance, smoke hazard"
    - id: ripening-and-chilling-threshold
      kind: recommendation
      statement: "Ripen mature unripe mangoes off the tree at 68–75 °F (20–23 °C) for 3–8 days, keep unripe green fruit above 50–55 °F (10–13 °C) to prevent chilling scald/graying and failure to ripen, and refrigerate only after full softness."
      quantity:
        property: unripe_storage_minimum_temp
        min: 50
        max: 55
        unit: degF
      evidence:
        - source_id: uf-mg216
          relation: supports
          locator: "Ripening and Storage"
        - source_id: ctahr-fn43
          relation: supports
          locator: "10–13 °C storage and 20–23 °C ripening"
        - source_id: morton-mango
          relation: supports
          locator: "Storage floor 55.4 °F (13 °C)"
  relations:
    - predicate: applies_to
      target: /crops/mango.md
---

# Harvest at physiological maturity, de-sap, ripen, and store mango

Use multiple physical indicators rather than skin blush alone, neutralize pressurized pedicel latex cleanly, and prevent cold damage on [mango](../crops/mango.md).

## Judging physiological maturity before picking

<a id="maturity-indicators"></a>
Because bloom arrives in multiple waves and sunlit red blush appears on sun-exposed fruit weeks before sugar accumulation finishes, test sample fruit from the earliest wave at **`100–150 days` (`~4–5 months`) post-bloom**:[^uf-mg216][^morton-mango]

- **Shoulders & beak/nose:** Check the stem end—immature shoulders slope downward from the stem, whereas mature shoulders plump outward and rise even with or **above the stem depression**, accompanied by a filled-out lower beak/nose.[^uf-mg216][^qld-mango-harvest]
- **Internal flesh & dry-matter check:** Sacrifice 1–2 test fruits before picking the canopy: white-to-pale-cream flesh beside the stone indicates immaturity (which shrivels instead of sweetening off-tree), while **light yellow color developing near the seed** and firm dry matter (**`>=14%`** commercial baseline) signal full physiological maturity; background green peel also dulls or lightens just before color break.[^uf-mg216][^qld-mango-harvest][^ctahr-hc2]
- **Over-mature soft-nose clue:** Do not wait for green-ripe fruit to go dead-soft on the tree if cultivars are prone to jelly-seed/soft-nose internal breakdown or fruit-fly sting.[^uf-mg216]

## Stem clipping, de-sapping, and urushiol-class dermatitis safety

<a id="desapping-and-urushiol-safety"></a>
Pressurized caustic latex (`5-resorcinols` / mangol) erupts cleanly from fresh mango stems during harvest:[^qld-mango-harvest][^pmc-mangol-allergen]

1. **Protect hands, arms, and fruit skins before cutting:** Wear nitrile/rubber-coated gloves, long sleeves, and eye protection during harvest, and keep buckets/liners lined so spurting sap does not puddle onto stacked mangoes (`"sappy fingers"` leave ugly black necrotic tracks across peel lenticels).[^qld-mango-harvest][^pmc-mango-dermatitis]
2. **Clip stem-on, drain upside-down, or wash immediately:** Pick fruit with **`~4 in` (`10 cm`)** of stem attached or snap clean and immediately submerge stem-end-down into a de-sapping bath of cool water + approved surfactant/alkaline detergent (such as commercial Mango Wash or `10 g` hydrated lime + `1 mL/L` non-ionic wetting agent per liter of water) within seconds of detaching, OR trim stems down to **`1/4 in` (`6 mm`)** and rest fruits stem-end-down on slanted racks for sap drainage while keeping latex off skin.[^morton-mango][^qld-mango-harvest][^ctahr-fn43]
3. **First aid & kitchen/cleanup warnings:**
   - Because mango `5-resorcinols` cross-react directly with **poison ivy / poison oak urushiol**, wash accidentally splashed skin thoroughly with **cold soapy water within `30 minutes`** to cut delayed hypersensitivity blister risk (`8–12 h` onset, peaking around `72 h`).[^pmc-mangol-allergen][^pmc-mango-dermatitis]
   - Sensitized individuals can enjoy mango slices safely if **peeled and cut by someone else** because allergenic alkylresorcinols concentrate heavily in peel, sap, and pedicel bark rather than interior pulp.[^pmc-mango-dermatitis]
   - **Never burn mango wood, prunings, or dry leaves** in backyard firepits, brush piles, or barbecue smokers—aerosolized smoke carries severe skin, eye, and airway irritants.[^morton-mango][^pmc-mango-dermatitis]

## Ripening temperatures and avoiding chilling injury

<a id="ripening-and-chilling-threshold"></a>
1. **Ripen warm off the tree:** Set clean, dry mature mangoes at **`68–75 °F` (`20–23 °C`)** for **`3–8 days`** until peel yields to gentle palm pressure and aroma peaks.[^uf-mg216][^ctahr-fn43]
2. **Protect unripe fruit from refrigeration:** Never store unripe green/hard mangoes below **`50–55 °F` (`10–13 °C`)**—chilling causes grayish-brown skin scald, uneven pitting, heightened decay susceptibility, and failure to soften cleanly even after warming back up.[^uf-mg216][^ctahr-fn43][^morton-mango] (Commercial quarantine hot-water treatments near `46–55 °C` suppress anthracnose and fruit flies but require precise bath temperature/time control to avoid peel scalding.[^ctahr-fn43]) Once fully ripe and aromatic, chill in the refrigerator briefly for eating quality.[^uf-mg216]

[^uf-mg216]: [UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG216/pdf).
[^qld-mango-harvest]: [Business Queensland — Harvesting and Packing Mangoes](https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/crops/fruit-veg/mango/harvest).
[^ctahr-fn43]: [University of Hawaii CTAHR (F&N-43) — Postharvest Handling and Storage of Mango](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-43.pdf).
[^ctahr-hc2]: [University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf).
[^morton-mango]: [Julia F. Morton, Fruits of Warm Climates — Mango](https://hort.purdue.edu/newcrop/morton/mango_ars.html).
[^pmc-mangol-allergen]: [Berghea et al. (2021) — Mango allergy and 5-resorcinols / mangol (PMC8621529)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8621529/).
[^pmc-mango-dermatitis]: [Yoo & Carius (2019), Clinical Practice and Cases in Emergency Medicine — Mango Dermatitis (PMC6861053)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6861053/).
