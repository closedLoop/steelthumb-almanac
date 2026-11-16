---
type: Procedure
title: 'Establish Sugar Apple: Cultivar Selection, Drainage Mounds, and Juvenile Care'
description: Practical establishment procedure for Annona squamosa L. covering grafted vs. seedling stock, cultivar choices, flood-safe mound planting, spacing for humidity, and 3-year juvenile fertilizer schedules.
status: draft
sources:
  - id: ifas-hs38
    title: 'UF/IFAS Extension EDIS HS38: Sugar Apple Growing in the Florida Home Landscape (2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116065/114248
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: morton-sugar
    title: 'Purdue NewCROP: Sugar Apple (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/sugar_apple.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugar-apple.md
  claims:
    - id: establish-sugar-apple-cultivars
      kind: recommendation
      statement: Select grafted or true-breeding seed lines such as green 'Lessard Thai' or purplish-red 'Kampong Mauve' (and 'LeahReese' where hand-pollination is practiced), while rejecting low-yielding splitting 'Cuban Seedless' and 'Brazilian Seedless' types; avoid rootstock trees in small containers with circling taproots.
      applicability:
        conditions: Nursery selection and propagation planning.
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 2-3 and Table 1 rating Lessard Thai EX, Kampong Mauve G-VG, Seedless F-P (not recommended), rootbound stock check
        - source_id: ifas-garden-annona
          relation: supports
          locator: Recommends Lessard Thai, Kampong Mauve, and hand-pollinated LeahReese
        - source_id: morton-sugar
          relation: supports
          locator: Seed storage up to 3-4 years, 30-day germination, veneer/shield grafting superior selections
    - id: establish-sugar-apple-drainage-mound
      kind: recommendation
      statement: Plant sugar apple strictly in unshaded, wind-sheltered ground with rapid drainage—using a 0.6 to 0.9 m high native-soil mound where seasonal water tables come within 2.1 m—because 7 to 10 days of soil flooding kills trees and saline water burns foliage.
      applicability:
        conditions: Planting on flatwoods, sands, or calcareous rockland soils.
      quantity:
        property: planting-mound-height
        unit: m
        min: 0.6
        max: 0.9
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 2-4 flood lethality at 7-10 days, salinity intolerance, rockland augering, 2-3 ft high x 4-10 ft mound
        - source_id: ifas-hs1499
          relation: supports
          locator: Table 1 confirms flood and salinity intolerance plus constant-wind sensitivity
    - id: establish-sugar-apple-spacing
      kind: recommendation
      statement: Space standard home or orchard trees 4.6 to 6.1 m (15 to 20 ft) apart in full sun, or tighten arid-climate blocks to 3.0 × 3.0 m (10 × 10 ft) to build ambient canopy humidity for flowering while reserving wide rows on rich sites.
      applicability:
        conditions: Humid coastal tropics vs. arid low-RH production districts.
      quantity:
        property: standard-tree-spacing
        unit: m
        min: 4.6
        max: 6.1
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 3 space 15-20 ft (4.6-6.1 m) from adjacent trees and structures
        - source_id: morton-sugar
          relation: supports
          locator: Culture section notes 10x10 ft spacing in dry Egypt to increase pollination humidity vs 15x15 or 16x10 ft elsewhere
    - id: establish-sugar-apple-juvenile-care
      kind: recommendation
      statement: Keep a 0.6 to 1.5 m grass-free ring around the trunk to stop mower injury, strip first-year flowers/fruits for canopy vigor, feed 5 to 6 light complete-NPK applications per growing season (0.11 to 0.23 kg per application in year 1) alongside June-September chelated iron soil drenches on high-pH calcareous soils, and cut irrigation completely once winter leaves abscise.
      applicability:
        conditions: Years 1 to 3 juvenile establishment and sandy or alkaline calcareous beds.
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 4-6 and Tables 2-3 cover mower clearance, first-year fruit removal, NPK schedule, chelated iron drench vs foliar micronutrients, and dormant water cessation
---

# Establish Sugar Apple (*Annona squamosa*)

Return to crop overview: [Sugar Apple crop profile](../crops/sugar-apple.md).

## 1. Choosing Propagation Material & Cultivars

<a id="establish-sugar-apple-cultivars"></a>
1. **Pick proven green or purplish-red selections:** UF/IFAS Extension recommends `'Lessard Thai'` (green, `227–454 g`, rated Excellent) and `'Kampong Mauve'` or `'Purple'/'Red'` (purplish-red, `136–398 g`, Good–Very Good), plus `'LeahReese'` if hand pollination is planned[^ifas-hs38][^ifas-garden-annona]. Do **not** plant `'Cuban Seedless'` or `'Brazilian Seedless'`—both split badly near maturity with low yields and inferior flesh[^ifas-hs38].
2. **Seed vs. graft:** Clean dry seeds keep viability 3–4 years and germinate in ~30 days (with lower seedling drift than most fruit trees inside uniform lines), yet veneer/cleft grafting or shield budding onto sugar apple or custard-apple seedling stock locks top selections like Egypt's `'Abd El Razik'`[^ifas-hs38][^morton-sugar].
3. **Inspect nursery stock:** Buy healthy 2–4 ft (`0.6–1.2 m`) plants in 3-gallon pots; reject large trees jammed into undersized pots where circling taproots will girdle after transplanting[^ifas-hs38].

## 2. Site, Microclimate & Mound Drainage

<a id="establish-sugar-apple-drainage-mound"></a>
- **Thermal & wind zone:** Sugar apple prefers warm summers (23–34 °C optimum; UF/IFAS Table 1 lists 75–86 °F core optimum), handles seasonal dry winter quiescence well, yet suffers severe damage or death at 30–32 °F (`-1 to 0 °C`) on young trees or 28–29 °F (`-2 °C`) on mature trees[^ifas-hs38][^ifas-hs1499]. Shelter from constant winds with a windbreak hedge[^ifas-hs38][^ifas-hs1499].
- **Soil & flood exclusion:** Unlike bog-tolerant *A. glabra*, sugar apple on seedling roots dies after just **7 to 10 days of waterlogged soil** and fails in saline water[^ifas-hs38][^ifas-hs1499]. On flat ground where the water table rises within 2.1 m (7 ft), build a **0.6–0.9 m (2–3 ft) high by 1.2–3.1 m (4–10 ft) wide mound** of native soil before digging[^ifas-hs38]. Avoid rich muck soils that force excess foliage at the expense of fruiting[^ifas-hs38].

## 3. Spacing, Hole Prep & Early Training

<a id="establish-sugar-apple-spacing"></a>
- **Spacing:** Place standard backyard or humid-region trees **4.6–6.1 m (15–20 ft)** from competing trees and walls in full sun[^ifas-hs38]. In hot dry interiors, tightening blocks to **3.0 × 3.0 m (10 × 10 ft)** raises intra-canopy humidity to protect flowers during stigma receptivity[^morton-sugar].
- **Hole & backfill:** Strip a 0.9–3.1 m grass circle, dig 3–4× container width and 3× depth (breaking oolitic rockland cap with an auger/bar where shallow), and backfill with native soil alone or at most 50% finished compost—never bury raw wood-chip mulch in the hole where decay starves/burns tender roots[^ifas-hs38]. Plant level with or slightly above surrounding grade, settle with water, and tie any temporary stake loosely with natural cotton twine rather than wire or nylon[^ifas-hs38].

## 4. Years 1–3 Canopy Feeding, Mulch & Dormant Dry-Down

<a id="establish-sugar-apple-juvenile-care"></a>
- **Weed-whacker shield & lawn separation:** Maintain a 0.6–1.5 m (2–5 ft) grass-free mulched zone (5–10 cm thick, kept 15 cm off the trunk bark) and turn off automatic lawn sprinklers hitting the rootzone[^ifas-hs38].
- **Stripping year-1 fruit & balanced feeding:** Pinch off incidental year-1 fruit so energy builds sturdy scaffold branches[^ifas-hs38]. Apply light complete NPK (`6-6-6`, `8-3-9`, or slow-release) **5–6 times/year during the growing season** (`0.25–0.5 lb` / `0.11–0.23 kg` per application in year 1, scaling to `1.0–1.5 lb` by year 3; then drop frequency to `2–4×/year` after fruiting starts)[^ifas-hs38]. Pair with April–September foliar zinc/manganese/boron sprays and June–September **chelated iron soil drenches** (critical on alkaline pH 7–8.5 calcareous ground where iron sprays alone fail)[^ifas-hs38].
- **Dormant water shutoff:** Water periodically during dry periods from spring bloom through fruit sizing, then **reduce in autumn and stop completely once winter leaves fall**, because wet cool winter soil triggers lethal root rot[^ifas-hs38].

## Footnotes

[^ifas-hs38]: Crane, J. H., Balerdi, C. F., & Maguire, I. (2005), *Sugar Apple Growing in the Florida Home Landscape (HS38)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116065/114248).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^morton-sugar]: Morton, J. F. (1987), *Sugar Apple — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/sugar_apple.html).
