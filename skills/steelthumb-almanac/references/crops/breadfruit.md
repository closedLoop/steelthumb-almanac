---
type: Crop
title: Breadfruit
description: Clonal tropical staple tree crop (Artocarpus altilis) propagated via root suckers, subsurface root cuttings, grafting, or tissue culture for seedless Pacific cultivars, requiring shallow feeder-root mulch care, herbicide-free sucker management, latex draining, and 12–14 °C chilling-safe postharvest cooling.
status: draft
sources:
- id: grin-breadfruit
  title: Taxon Artocarpus altilis (Parkinson) Fosberg — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4319
- id: ragone-2006
  title: "Artocarpus altilis (breadfruit) — Ragone (2006), Species Profiles for Pacific Island Agroforestry"
  resource: https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf
- id: ntbg-guide-2014
  title: "Breadfruit Production Guide (2nd ed.) — Elevitch, Ragone, & Cole (2014), NTBG & Hawaiʻi Homegrown Food Network"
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
  title: Breadfruit Cooking & Preparation Guide — National Tropical Botanical Garden Breadfruit Institute
  resource: https://ntbg.org/breadfruit/food/cooking/
- id: ntbg-agroforestry
  title: Breadfruit Agroforestry — National Tropical Botanical Garden Breadfruit Institute
  resource: https://ntbg.org/work/breadfruit-agroforestry/
- id: usda-sr28-breadfruit
  title: USDA SR28 Nutrient Profile (#09059, Raw Breadfruit)
  resource: https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf
- id: morton-breadfruit
  title: "Breadfruit — Morton (1987), Fruits of Warm Climates"
  resource: https://hort.purdue.edu/newcrop/morton/breadfruit.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: botanical-and-sterility-taxonomy
    kind: descriptive
    statement: "Breadfruit (Artocarpus altilis (Parkinson) Fosberg, Moraceae) encompasses diploid fertile forms, hybrid A. altilis × A. mariannensis Micronesian selections, and the widely grown seedless sterile triploid Pacific cultivars (2n = 3x ≈ 84, e.g., Maopo, Maʻafala, Puou, ʻUlu), remaining botanically distinct from seeded breadnut (A. camansi)."
    evidence:
    - source_id: grin-breadfruit
      relation: supports
      locator: Taxonomy and nomenclature (GRIN #4319)
    - source_id: ragone-2006
      relation: supports
      locator: Botany, ploidy, and Pacific cultivars (pp. 1–3)
    - source_id: morton-breadfruit
      relation: supports
      locator: Description and seeded vs seedless distinction
  - id: tropical-climate-and-soils
    kind: descriptive
    statement: "Breadfruit grows best in frost-free humid tropical lowlands below 650 m elevation (tolerant up to ~1,550 m near the equator) at 21–32 °C and 1,500–3,000 mm annual rainfall on freely drained neutral-to-slightly-alkaline soils (pH 6.1–7.4); temperatures below 5–10 °C cause damage or leaf drop."
    quantity:
      property: optimum_elevation_max
      unit: m
      value: 650
      basis: peak tropical lowland production ceiling (higher near equator up to ~1,550 m)
    evidence:
    - source_id: ragone-2006
      relation: supports
      locator: Climate, temperature limits (5–10 °C), and soil pH 6.1–7.4 (pp. 4–5)
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Climatic and soil adaptation (pp. 3–5)
  - id: clonal-propagation-routes
    kind: recommendation
    statement: "Because sterile triploid breadfruit sets no viable seed, clone cultivars vegetatively via potted root suckers (3–6 month shade rooting rather than ~25%-survival direct transplants), subsurface root cuttings (optimal 3–4 cm diameter × 12–30 cm length in non-saline media yielding 75–85% rooting), splinted air-layers, grafting onto seedling Artocarpus stocks, or micropropagated tissue-culture plantlets."
    evidence:
    - source_id: ragone-2006
      relation: supports
      locator: Root sucker nursery conditioning, root cuttings 1.5–6 cm, air-layering splints, and grafting (pp. 7–9)
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Vegetative propagation and tissue-culture Maʻafala (pp. 5–7)
  - id: shallow-feeder-roots
    kind: recommendation
    statement: "Protect the extensive shallow surface feeder-root system under 16–20 cm of organic mulch, exclude tillage and mowers/string trimmers near roots, and never spray systemic herbicides onto root suckers because translocation through connected roots injures or kills the mother tree."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Mulch depth 16–20 cm, shallow root warning, and systemic herbicide ban (pp. 9–10)
    - source_id: ragone-2006
      relation: supports
      locator: Root protection and mulch agroforestry benefits (pp. 9–11)
    - source_id: ntbg-agroforestry
      relation: supports
      locator: Cyclical organic mulching and understory canopy management
  - id: dual-maturity-uses
    kind: descriptive
    statement: "Breadfruit is harvested across distinct physiological stages ~15–19 weeks from flowering: small immature green fruits for pickled vegetable cooking, firm Stage 3–4 mature green fruit (~28 g carbohydrate per 100 g fresh starchy flesh, gluten-free potato substitute for roasting, frying, chips, or flour), and Stage 5 soft yellow-brown sweet dessert fruit or acidified lactic mā paste (pH 3.5–4.0)."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Five maturity stages (pp. 16–18) and nutritional versatility (p. 1)
    - source_id: usda-sr28-breadfruit
      relation: supports
      locator: Raw nutrient profile (~27.1 g carbohydrate, 4.9 g dietary fiber per 100 g)
    - source_id: ctahr-fn68
      relation: supports
      locator: Fermented breadfruit mā pH 3.5–4.0
    - source_id: ntbg-cooking
      relation: supports
      locator: Culinary stages (immature artichoke-like, firm mature, soft ripe)
  - id: latex-and-falling-hazard
    kind: recommendation
    statement: "Cut or snap stems cleanly without nicking fruit rinds and invert fruit stem-down for ~1 hour to overnight so sticky white latex drains completely before water washing; cool mature-green fruit to 12–14 °C (never <12 °C, which causes brown chilling scald); and site or prune trees away from walkways because fallen 1–5.5 kg fruit create overhead impact hazards."
    evidence:
    - source_id: ntbg-guide-2014
      relation: supports
      locator: Latex draining (p. 19), harvesting head/eye protection (p. 20), chilling limits (p. 22)
    - source_id: ctahr-fn36
      relation: supports
      locator: Drain latex before washing in water to prevent rind stain (p. 3)
    - source_id: ctahr-fn37
      relation: supports
      locator: 12–14 °C storage window and <12 °C chilling injury (pp. 1–2)
    - source_id: ntbg-cooking
      relation: supports
      locator: Overnight/pre-cook draining and repeated knife washing
---

# Breadfruit

<a id="botanical-and-sterility-taxonomy"></a>
Breadfruit (*Artocarpus altilis* (Parkinson) Fosberg, Moraceae) is a classic Oceanic agroforestry staple tree whose broadly lobed glossy foliage and rounded prickly-to-smooth syncarps feed tropical regions worldwide.[^grin-breadfruit][^ntbg-agroforestry] Crucially for propagation, while diploid Melanesian types and hybrid Micronesian *A. altilis × A. mariannensis* selections can bear viable seeds—and the separate seeded breadnut (*A. camansi*) is grown for edible boiled seeds—major Polynesian food cultivars such as `'Maopo'`, `'Maʻafala'`, `'Puou'`, and Hawaiian `'ʻUlu'` are **sterile seedless triploids (`2n = 3x ≈ 84`)** that must be propagated clonally.[^ragone-2006][^morton-breadfruit][^ntbg-guide-2014]

<a id="tropical-climate-and-soils"></a>
Strictly frost-free and moisture-demanding, breadfruit peaks in humid tropical lowlands below `650 m` (rising to `~1,550 m` near the equator) under `21–32 °C` warmth and `1,500–3,000 mm` annual rain on freely drained neutral-to-slightly-alkaline soils (`pH 6.1–7.4`).[^ragone-2006] Cool snaps around `5–10 °C` damage foliage and stall growth, while prolonged waterlogging drops fruit and rots roots.[^ragone-2006][^ntbg-guide-2014]

<a id="clonal-propagation-routes"></a>
Sterile clones regenerate reliably through adventitious **root suckers** (conditioned in nursery pots for `3–6 months` because raw field-pulled transplants survive only `~25%`), excavated **subsurface root cuttings** (selecting `3–4 cm × 12–30 cm` sections in clean moist media for `75–85%` rooting), splinted **air-layers** on thick horizontal branches, **grafting** onto compatible *Artocarpus* seedlings, or **micropropagated tissue-culture plantlets** (expanding rapid `'Maʻafala'` clean stock distribution).[^ragone-2006][^ntbg-guide-2014]

<a id="shallow-feeder-roots"></a>
Unlike deep-taprooted jackfruit, clonal breadfruit anchors an extensive mat of **shallow surface feeder roots** and regenerates root shoots along shallow laterals.[^ntbg-guide-2014][^ragone-2006] Maintain **`16–20 cm` organic mulch** under canopies, ban deep cultivation and string-trimmers over surface roots, and **never apply systemic herbicides to attached root suckers**—chemicals travel rapidly through connected root vasculature and can injure or kill the mother tree.[^ntbg-guide-2014][^ragone-2006]

<a id="dual-maturity-uses"></a>
Vegetatively propagated trees fruit in `3–6 years`, taking `15–19 weeks` from bloom to maturity.[^ragone-2006][^ntbg-guide-2014] Growers harvest across distinct culinary windows: small immature heads for pickled vegetable textures, **Stage 3–4 firm mature-green starchy staples** (`~27.1 g` carbohydrate and `4.9 g` dietary fiber per `100 g`, gluten-free potato substitute roasted, fried, chipped, or milled into flour), and **Stage 5 soft yellow-brown sweet dessert fruit** or acidified traditional **`mā`** (`pH 3.5–4.0`).[^ntbg-guide-2014][^usda-sr28-breadfruit][^ctahr-fn68][^ntbg-cooking]

<a id="latex-and-falling-hazard"></a>
Handling demands two core precautions: first, cut or twist off peduncles flush against the shoulder without nicking the skin and drain fruit **stem-end down for `~1 hour` to overnight before water washing** so copious white latex does not blotch the skin or glue onto knives, holding intact green fruit at **`12–14 °C`** (`>=12 °C` stops brown chilling scald);[^ntbg-guide-2014][^ctahr-fn36][^ctahr-fn37][^ntbg-cooking] second, cap pruned canopies around `4.5–5.5 m` and avoid planting directly over walkways because falling `1–5.5 kg` fruit injure bystanders cleanly below.[^ntbg-guide-2014]

## Quick reference

| Field | Guidance |
| --- | --- |
| **Material** | Vegetatively propagated clone of seedless triploid (`'Maʻafala'`, `'Maopo'`, `'Puou'`, `'ʻUlu'`) via `3–6 mo` nursery-rooted root sucker, subsurface `3–4 cm × 12–30 cm` root cutting (`75–85%` rooting), grafted *Artocarpus* stock, or tissue-culture plantlet ([clonal propagation](../procedures/establish-breadfruit.md#root-sucker-and-cutting-propagation)). |
| **Site, Soil & pH** | Humid frost-free tropical lowlands `<650 m` (`21–32 °C`, `1,500–3,000 mm` rain), wind-protected full sun on well-drained light/medium loam or coralline soil at **`pH 6.1–7.4`**; clear decaying forest tree stumps before planting ([site & soils](../procedures/establish-breadfruit.md#site-soil-windbreak)). |
| **Planting & Spacing** | Outplant established root-ball stock cleanly without disturbing roots; space `8–14 m` (`~10–12 m` orchard) and selectively head back annually after Year `3` to **cap canopy height around `4.5–5.5 m` (`15–18 ft`)** for safe picking ([spacing & height cap](../procedures/establish-breadfruit.md#outplanting-spacing-and-cap)). |
| **Care & Root Protection** | Keep **`16–20 cm` organic mulch** across shallow surface feeder roots (`10–15 cm` clear of trunk bark); avoid mower/tillage root wounding; **NEVER spray systemic herbicides on root suckers** ([surface root care](../procedures/establish-breadfruit.md#surface-root-mulch-and-herbicide-ban)). |
| **Diagnostics / Investigate** | **Yellowing crown + basal crusty brown fungal stocking advancing up trunk** -> *Phellinus noxius* brown root rot (isolate/remove infected trees, avoid old stump contact). **Soft brown fungal fruit blotches & fruit flies** -> remove/dispose fallen fruit promptly under canopy sanitation ([disease sanitation](../procedures/establish-breadfruit.md#phellinus-phytophthora-sanitation)). |
| **Harvest & Postharvest** | `15–19 wk` post-bloom. **Stage 3–4 firm mature green** (broad flattened smooth polygons, dark withered stigmas, slight yellow-green brightening, oxidized brown sap droplets) for savory starch/flour vs **Stage 5 soft yellow-brown** for sweets/`mā` fermentation. Pick with pole catcher/net; invert `~1 h` to overnight to drain sap before washing; store `12–14 °C` / `90–95% RH` (`~20 d`, chilling scald `<12 °C`) ([maturity & latex draining](../procedures/harvest-breadfruit.md#starchy-green-vs-sweet-soft-stages)). |
| **Safety & Prep** | **Overhead falling hazard (`1–5.5 kg` fruit)** -> wear hard hat & eye protection, never catch dropped fruit by hand, keep clear of paths; **sticky white latex** -> drain stem-down before wetting and wash knives repeatedly ([latex & cooling](../procedures/harvest-breadfruit.md#latex-draining-before-wash)). |
| **Sources & Gaps** | Grounded in Elevitch, Ragone & Cole (2014), Ragone (2006), UH-CTAHR `F_N-37`/`F_N-36`/`FN-68`, NTBG Cooking & Agroforestry guides, USDA SR28, Morton (1987), GRIN. Open gaps remain on regional micronutrient deficiency critical leaf-tissue norms and hydrocooling cultivar-browning trials ([breadfruit research](../sources/breadfruit-research.md)). |

Full guides: [establish and maintain breadfruit](../procedures/establish-breadfruit.md), [harvest and handle breadfruit](../procedures/harvest-breadfruit.md), and [research summary](../sources/breadfruit-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Standardized foliar critical-nutrient thresholds (Ca, Fe, S, N, P, K) across volcanic vs coralline soils | Precision fertilization dosing after soil and leaf-tissue laboratory testing | Compile multi-site UH-CTAHR and Pacific Breadfruit Project tissue-diagnostic calibration datasets. |
| Cultivar-specific hydrocooling skin-browning sensitivity across Stage 3–4 harvest lots | Deciding between field ice-water baths vs dry forced-air cooling in commercial packhouses | Track paired hydrocooling vs room-cooling shelf-life trials comparing `'Maʻafala'`, `'Puou'`, and `'ʻUlu'`. |

[^grin-breadfruit]: [USDA-ARS GRIN-Global — Taxon Artocarpus altilis (Parkinson) Fosberg](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4319)
[^ragone-2006]: [Ragone (2006) — Artocarpus altilis (breadfruit), Species Profiles for Pacific Island Agroforestry](https://agroforestry.org/images/pdfs/A.altilis-breadfruit.pdf)
[^ntbg-guide-2014]: [Elevitch, Ragone, & Cole (2014) — Breadfruit Production Guide, 2nd ed., NTBG & Hawaiʻi Homegrown Food Network](https://ntbg.org/wp-content/uploads/2020/02/breadfruit_production_guide.pdf)
[^ctahr-fn37]: [Paull & Chen (2014) — Breadfruit Postharvest Guidelines, UH-CTAHR F_N-37](https://www.growables.org/information/TropicalFruit/documents/BreadfruitCTAHR3.pdf)
[^ctahr-fn36]: [Love, Chen, & Paull (2014) — Harvest and Postharvest Tips, UH-CTAHR F_N-36](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^ctahr-fn68]: [Lincoln et al. (2026) — Making Mā: Fermented Breadfruit, UH-CTAHR FN-68](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/FN-68.pdf)
[^ntbg-cooking]: [NTBG Breadfruit Institute — Cooking & Preparation Guide](https://ntbg.org/breadfruit/food/cooking/)
[^ntbg-agroforestry]: [NTBG Breadfruit Institute — Breadfruit Agroforestry](https://ntbg.org/work/breadfruit-agroforestry/)
[^usda-sr28-breadfruit]: [USDA SR28 Nutrient Profile (#09059) — Raw Breadfruit](https://www.growables.org/information/TropicalFruit/documents/Breadfruit.pdf)
[^morton-breadfruit]: [Morton (1987) — Breadfruit, Fruits of Warm Climates (Purdue NewCROP)](https://hort.purdue.edu/newcrop/morton/breadfruit.html)
