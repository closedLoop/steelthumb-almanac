---
type: Guide
title: 'Plan young shiso shoots: Osaka context and tray guidance'
description: Regional mejiso identity and illustrated sowing sequence, retaining missing medium and operating
  inputs.
status: draft
sources:
- id: ja-sakai-shiso
  title: JA Sakai — シソ, 家庭菜園; revision unspecified
  resource: https://www.ja-sakai.or.jp/katei-post/siso/
- id: osaka-mejiso2026
  title: Osaka Prefecture — なにわの伝統野菜, 芽紫蘇 entry; updated 26 June 2026
  resource: https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: osaka-history
    kind: descriptive
    statement: Osaka Prefecture links the name Genpachi-mono for mejiso and other young-shoot crops to
      cultivation near Genpachi in Osaka’s Kita ward in the early Meiji period.
    applicability:
      conditions: Osaka Prefecture description of 芽紫蘇; cultural context, not seed-lot certification or
        a cultivation protocol.
    evidence:
    - source_id: osaka-mejiso2026
      relation: supports
      locator: 芽紫蘇 entry, historical paragraph
  - id: colors
    kind: descriptive
    statement: The prefectural mejiso entry distinguishes green and red shoots.
    applicability:
      conditions: Osaka Prefecture description of 芽紫蘇; cultural context, not seed-lot certification or
        a cultivation protocol.
    evidence:
    - source_id: osaka-mejiso2026
      relation: supports
      locator: 芽紫蘇 entry, final sentence
  - id: spacing
    kind: recommendation
    statement: Scatter seeds about 5–6 mm apart.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: つま物や汁の実に簡単な芽ジソ作り, illustration step 1
    quantity:
      property: tray_seed_spacing
      min: 5
      max: 6
      unit: mm
      basis: Approximate seed separation in the JA Sakai tray illustration; not mature plant spacing or
        seed mass per tray.
  - id: cover
    kind: recommendation
    statement: Cover the seeds very lightly with growing medium, then cover the tray with newspaper.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: Same illustration, step 1
  - id: uncover
    kind: recommendation
    statement: When emergence is even, remove the newspaper and expose the seedlings to sunlight.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: Same illustration, step 2
  - id: feed
    kind: descriptive
    statement: The illustration calls for one application of liquid fertilizer.
    applicability:
      conditions: JA Sakai household mejiso tray illustration; green and red shiso seedling purposes,
        unspecified cultivar and seed lot. Not mature-leaf or perilla-oilseed production.
    evidence:
    - source_id: ja-sakai-shiso
      relation: supports
      locator: Same illustration, step 3
    quantity:
      property: reported_liquid_feed_applications
      value: 1
      unit: application
      basis: Count in illustration step 3; product, dilution, volume and precise timing remain unspecified.
        Not a complete fertilizer recommendation.
---

# Plan mejiso: young shiso shoots in an Osaka context

[Shiso](../crops/shiso.md) can be grown for a young-shoot harvest distinct from mature leaves and [perilla seed/oil](../crops/perilla-seed.md). Retain the green/red purpose and actual seed label. The regional cultural entry and the household tray illustration below are different sources; their combination is not a certified traditional production method or a tested complete system.

## Regional identity and reader decisions

<a id="osaka-history"></a>
Osaka Prefecture links the name Genpachi-mono for mejiso and other young-shoot crops to cultivation near Genpachi in Osaka’s Kita ward in the early Meiji period.[^osaka-mejiso2026]

<a id="colors"></a>
The prefectural mejiso entry distinguishes green and red shoots.[^osaka-mejiso2026]

These names do not identify a unique cultivar or authenticate an arbitrary packet as Osaka heritage stock. Obtain seed appropriate for the intended food-shoot use and retain its lot and treatment information. The prefectural listing is cultural context, not proof that every household can produce this crop throughout the year.

| Decision | Supported scope or required input |
| --- | --- |
| Purpose | Green versus red young shoots; keep separate from leaf, flower and seed harvest |
| Sowing | Seed separation and cover sequence below; tray geometry and operating conditions still needed |
| Emergence | Observe the actual tray before removing its cover; no calendar or temperature optimum supplied here |
| Feeding | One source-listed application; product, dilution and dose unresolved |
| Harvest | [Different green/red stages and scissor collection](../procedures/harvest-mejiso.md) |
| Food handoff | [General microgreen water and handling decisions](microgreen-water-and-handling.md); no shiso-specific shelf life established |

## Read the tray sequence without filling its gaps

<a id="spacing"></a>
Scatter seeds about 5–6 mm apart.[^ja-sakai-shiso]

<a id="cover"></a>
Cover the seeds very lightly with growing medium, then cover the tray with newspaper.[^ja-sakai-shiso]

<a id="uncover"></a>
When emergence is even, remove the newspaper and expose the seedlings to sunlight.[^ja-sakai-shiso]

<a id="feed"></a>
The illustration calls for one application of liquid fertilizer.[^ja-sakai-shiso]

The illustration names river sand and peat moss in a ratio, but does not identify its mass/volume basis or material preparation. A recipe is therefore not adopted here. Obtain suitable growing medium, tray depth/drainage, seed-cover specification and irrigation management before sowing. Newspaper is the source's cover material, not a sanitation standard or a validated food-contact recommendation for every printed sheet. Resolve appropriate clean materials with the grower.

Confirm an appropriate nutrient product and its dilution, application volume and stage before feeding; the instruction to apply once is not a fertilizer dose. Do not borrow mature-leaf topdressing or a different species' microgreen nutrient recipe. Likewise, exposure to sunlight does not supply an indoor lamp intensity, photoperiod or room-temperature setting. Existing [shiso germination disagreements](../sources/shiso-research.md) are not resolved by this illustration.

Editorial investigation: for patchy emergence, compare seed-lot information, actual sowing separation, coverage and wet/dry areas before changing temperature or adding fertilizer. Distinguish a dry surface from persistent saturation and visible collapse; obtain diagnosis for continuing lesions rather than assuming a nutrient shortage. Record changes and later emergence separately. No rescue treatment or causal result is asserted.

Proceed to [harvest](../procedures/harvest-mejiso.md) only with identified, suitable food seedlings at the relevant stage. Hydroponic, aquaponic, aeroponic and controlled-light settings remain separate research needs. [Direct illustration inspection and next evidence](../sources/mejiso-osaka-research.md).


[^ja-sakai-shiso]: [JA Sakai — シソ, 家庭菜園; revision unspecified](https://www.ja-sakai.or.jp/katei-post/siso/).
[^osaka-mejiso2026]: [Osaka Prefecture — なにわの伝統野菜, 芽紫蘇 entry; updated 26 June 2026](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html).
