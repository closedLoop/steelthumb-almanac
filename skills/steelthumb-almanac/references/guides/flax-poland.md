---
type: Guide
title: 'Polish oilseed flax: separate establishment routes'
description: Organic institute and breeder methods with explicit seed-count and stand distinctions.
status: draft
sources:
- id: poland-organic-flax
  title: Institute of Natural Fibres and Medicinal Plants — Instrukcja uprawy lnu oleistego w systemie
    ekologicznym, w warunkach niedoboru wody (Poznań, 2022)
  resource: https://iwnirz.pl/storage/files/projekty/krajowe/20221115-len_oleisty_w_warunkach_suszy_instrukcja_dla_rolnik%C3%B3w_2022-sig.pdf
- id: strzelce-flax
  title: Hodowla Roślin Strzelce, IHAR Group — Uprawa lnu oleistego w Polsce (16 February 2022)
  resource: https://hr-strzelce.pl/len-oleisty-uprawa/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: organic-season
    kind: descriptive
    statement: The institute places sowing in the first or second ten-day period of April, alongside early
      spring cereals.
    applicability:
      conditions: Polish 2022 organic oilseed-flax guidance under water shortage; not a global or container
        recipe.
    evidence:
    - source_id: poland-organic-flax
      relation: supports
      locator: PDF page 4, Siew
  - id: organic-rate
    kind: descriptive
    statement: The organic guide gives about 1,000 seeds/m² to obtain 500–600 plants/m² at harvest, with
      rows 25–30 cm apart.
    applicability:
      conditions: Polish 2022 organic oilseed-flax guidance under water shortage; not a global or container
        recipe.
    evidence:
    - source_id: poland-organic-flax
      relation: supports
      locator: PDF page 4, Siew
    quantity:
      property: seeds_sown_per_area
      unit: seed/m2
      value: 1000
      basis: Approximate sown seed count; 500–600 is the distinct harvest stand.
  - id: breeder-depth
    kind: descriptive
    statement: Strzelce gives 1–2 cm sowing depth and 20–25 cm row spacing for oilseed flax.
    applicability:
      conditions: Polish breeder guidance, February 2022; separate from the organic method.
    evidence:
    - source_id: strzelce-flax
      relation: supports
      locator: Sowing paragraph beginning Len siejemy
    quantity:
      property: sowing_depth
      unit: cm
      min: 1
      max: 2
      basis: Ordinary sowing depth; source separately allows deeper sowing in a dried surface layer.
  - id: breeder-rate
    kind: descriptive
    statement: Strzelce gives approximately 700 seeds/m² for oilseed flax.
    applicability:
      conditions: Polish breeder route, February 2022; this is seed count, not final stand.
    evidence:
    - source_id: strzelce-flax
      relation: supports
      locator: Sowing paragraph, Norma wysiewu
    quantity:
      property: seeds_sown_per_area
      unit: seed/m2
      value: 700
      basis: Approximate number of seeds sown.
---

# Polish oilseed flax: separate establishment routes

Choose the production method before selecting settings. The institute's instruction concerns organic cultivation under water shortage; the breeder article describes a separate production route. Both are dated 2022.

<a id="organic-season"></a>
The institute places sowing in the first or second ten-day period of April, alongside early spring cereals.[^poland-organic-flax]

<a id="organic-rate"></a>
The organic guide gives about 1,000 seeds/m² to obtain 500–600 plants/m² at harvest, with rows 25–30 cm apart.[^poland-organic-flax]

<a id="breeder-depth"></a>
Strzelce gives 1–2 cm sowing depth and 20–25 cm row spacing for oilseed flax.[^strzelce-flax]

<a id="breeder-rate"></a>
Strzelce gives approximately 700 seeds/m² for oilseed flax.[^strzelce-flax]

## Keep the packages distinct

Do not average seed rates or replace the organic guide's row spacing with the breeder layout. The organic guide does not state a numerical seed depth in the inspected sowing section. The breeder's seed count cannot be treated as an established plant count. Actual germination, seed size and anticipated field losses remain inputs for seed-lot and equipment planning. No mass conversion or home pot count is inferred.

The institute recommends a named selection, Jantarol, but its underlying comparative study was not inspected here; this guide does not claim its superiority or current availability. Confirm a current regional cultivar/season package before planting. April guidance is not a guarantee of workable soil or adequate moisture at every site.

See [organic rotation and seed-health precautions](../procedures/care-for-flax.md#poland-rotation). Local irrigation quantity, nutrient inputs and a crop-specific diagnostic response still need evidence. The existing [hand-harvest method](../procedures/harvest-flax.md) is Pacific Northwest guidance, not a demonstrated Polish home method.

[Crop hub](../crops/flax.md) · [Sowing](../procedures/sow-flax.md) · [Sources](../sources/flax-research.md).


[^poland-organic-flax]: [Institute of Natural Fibres and Medicinal Plants — Instrukcja uprawy lnu oleistego w systemie ekologicznym, w warunkach niedoboru wody (Poznań, 2022)](https://iwnirz.pl/storage/files/projekty/krajowe/20221115-len_oleisty_w_warunkach_suszy_instrukcja_dla_rolnik%C3%B3w_2022-sig.pdf).
[^strzelce-flax]: [Hodowla Roślin Strzelce, IHAR Group — Uprawa lnu oleistego w Polsce (16 February 2022)](https://hr-strzelce.pl/len-oleisty-uprawa/).
