---
type: Crop
title: Water spinach (kangkong)
description: Identified leaf-and-shoot crop with initial Nepal moist-bed guidance and explicit system
  boundaries.
status: draft
sources:
- id: pacific-kangkong
  title: University of Hawai‘i at Mānoa, Pacific Food Guide — Kangkong; date unspecified
  resource: https://manoa.hawaii.edu/ctahr/pacificfoodguide/index.php/grown-from-the-ground/kangkong/
- id: ecfr-water-spinach
  title: eCFR — 7 CFR 360.200(a), Designation of noxious weeds; displayed current through September 24,
    2026, inspected September 28
  resource: https://www.ecfr.gov/current/title-7/subtitle-B/chapter-III/part-360/section-360.200
- id: aphis-fnw2026
  title: USDA APHIS — Federal Noxious Weeds; inspected September 28, 2026
  resource: https://www.aphis.usda.gov/organism-soil-imports/federal-noxious-weeds
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: The Pacific Food Guide identifies kangkong as Ipomoea aquatica.
    applicability:
      conditions: Cultivated water spinach; not true spinach, watercress or every plant called Chinese
        spinach.
    evidence:
    - source_id: pacific-kangkong
      relation: supports
      locator: Kangkong heading
  - id: us-listing
    kind: descriptive
    statement: U.S. regulation 7 CFR 360.200(a) lists Ipomoea aquatica as a federal noxious weed.
    applicability:
      conditions: United States; inspected September 28, 2026, page current through September 24, 2026.
        Not a determination of a particular state permit or activity.
    evidence:
    - source_id: ecfr-water-spinach
      relation: supports
      locator: Section 360.200(a), aquatic and wetland weeds
  - id: us-movement
    kind: descriptive
    statement: APHIS requires permits for importing or moving federal noxious weeds interstate and directs
      readers to states for their requirements.
    applicability:
      conditions: U.S. federal import/interstate movement guidance inspected September 28, 2026; specific
        eligibility must be checked before obtaining material.
    evidence:
    - source_id: aphis-fnw2026
      relation: supports
      locator: Opening permit guidance and state-contact instruction
---

# Water spinach (kangkong)

<a id="identity"></a>
The Pacific Food Guide identifies kangkong as Ipomoea aquatica.[^pacific-kangkong]

<a id="us-listing"></a>
U.S. regulation 7 CFR 360.200(a) lists Ipomoea aquatica as a federal noxious weed.[^ecfr-water-spinach]

<a id="us-movement"></a>
APHIS requires permits for importing or moving federal noxious weeds interstate and directs readers to states for their requirements.[^aphis-fnw2026]

Check local eligibility before acquiring planting material or selecting a growing site. This global reference does not authorize planting or movement in any jurisdiction. Use identified cultivated stock and a managed site; do not use waterways as a default growing bed.

## Quick reference

| Decision | Supported guidance |
| --- | --- |
| Climate | [Frost-free period](../procedures/establish-water-spinach-nepal.md#frost) |
| Singapore pots | [Soil depth and row/thinning layout](../guides/water-spinach-singapore-soil.md); feeding and seed-cover depth still needed |
| Bed route | [Moist soil near an irrigation source](../procedures/establish-water-spinach-nepal.md#moisture) |
| Named direct-sown route | [McGregor’s depth and thinning](../procedures/sow-water-spinach-mcgregor.md); [alternative field layout](../guides/water-spinach-sowing-branches.md) |
| Seed preparation | [Optional presoak](../procedures/establish-water-spinach-nepal.md#soak); actual seed-cover depth still needed |
| Harvest | [Cut with stem retained for regrowth](../procedures/harvest-water-spinach-shoots.md#cut) |
| Spread | [Harvest before flowering](../procedures/harvest-water-spinach-shoots.md#flowering); this alone is not a complete containment plan |
| Water-based systems | [Bangladesh media-bed experiment](../guides/water-spinach-aquaponic-bangladesh.md) documented; [NSW still-solution case study](../guides/water-spinach-still-solution-nsw.md) documented; full operating routes unresolved, aeroponics unassessed |

This initial collection covers a Nepal moist-soil reference. Pacific naming helps navigation; it is not evidence for every Pacific cultivation system. Named cultivar differences, Nepal-branch sowing depth, nutrient plan, full pest diagnosis, container volume, food preparation and storage remain open. [Inspected sources](../sources/water-spinach-research.md).


[^pacific-kangkong]: [University of Hawai‘i at Mānoa, Pacific Food Guide — Kangkong; date unspecified](https://manoa.hawaii.edu/ctahr/pacificfoodguide/index.php/grown-from-the-ground/kangkong/).
[^ecfr-water-spinach]: [eCFR — 7 CFR 360.200(a), Designation of noxious weeds; displayed current through September 24, 2026, inspected September 28](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-III/part-360/section-360.200).
[^aphis-fnw2026]: [USDA APHIS — Federal Noxious Weeds; inspected September 28, 2026](https://www.aphis.usda.gov/organism-soil-imports/federal-noxious-weeds).

For hydroponic monitoring, see [nitrate reporting basis](../guides/hydroponic-nitrate-reporting-basis.md) and the linked named screening task. This does not complete nutrient formulation or establish a food-safety test.
