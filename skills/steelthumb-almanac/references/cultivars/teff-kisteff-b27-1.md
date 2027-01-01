---
type: Cultivar
title: KISTEFF B27-1 teff
description: Kenyan teff release TKB 27-1, with 2025 listed selection context and unresolved local production
  inputs.
status: draft
sources:
- id: kephis-teff2025
  title: KEPHIS — National Crop Variety List, Kenya, version 5-2-2025; section 59, National Teff Variety
    List, page 232
  resource: https://www.kephis.go.ke/sites/default/files/2025-02/NATIONAL%20CROP%20VARIETY%20LIST-%202025%20EDITION.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: The 2025 list records KISTEFF B27-1, code TKB 27-1, as a teff release from 2023.
    applicability:
      conditions: KISTEFF B27-1, Kenya National Crop Variety List version 5-2-2025; historical listed
        scope, not current seed availability, a household trial or worldwide suitability.
    evidence:
    - source_id: kephis-teff2025
      relation: supports
      locator: Page 232, section 59, row 1 (TKB 27-1); Variety name/Code, Release Name, Year of release
  - id: source
    kind: descriptive
    statement: The list names KALRO KATUMANI as owner and KALRO as maintainer and seed source.
    applicability:
      conditions: KISTEFF B27-1, Kenya National Crop Variety List version 5-2-2025; historical listed
        scope, not current seed availability, a household trial or worldwide suitability.
    evidence:
    - source_id: kephis-teff2025
      relation: supports
      locator: Page 232, section 59, row 1 (TKB 27-1); Owner(s); Maintainer and seed source
  - id: altitude
    kind: descriptive
    statement: The entry gives a production altitude range of 250–2,000 metres above sea level.
    applicability:
      conditions: KISTEFF B27-1, Kenya National Crop Variety List version 5-2-2025; historical listed
        scope, not current seed availability, a household trial or worldwide suitability.
    evidence:
    - source_id: kephis-teff2025
      relation: supports
      locator: Page 232, section 59, row 1 (TKB 27-1); Optimal production altitude range
    quantity:
      property: listed_production_altitude
      min: 250
      max: 2000
      unit: m
      basis: Metres above sea level in the 2025 Kenya list; altitude alone does not establish climate
        or soil fit.
  - id: zones
    kind: descriptive
    statement: The entry lists agro-ecological zones LM 4, LM 5 and LM 6.
    applicability:
      conditions: KISTEFF B27-1, Kenya National Crop Variety List version 5-2-2025; historical listed
        scope, not current seed availability, a household trial or worldwide suitability.
    evidence:
    - source_id: kephis-teff2025
      relation: supports
      locator: Page 232, section 59, row 1 (TKB 27-1); Optimal production altitude range, AEZ text
  relations:
  - predicate: cultivar_of
    target: /crops/teff.md
---

# KISTEFF B27-1 teff

Use this profile to identify a named [teff](../crops/teff.md) option when asking for locally appropriate planting material. The cited edition is dated 2025; it is not a live stock list.

## Identity and listed scope

<a id="identity"></a>The 2025 list records KISTEFF B27-1, code TKB 27-1, as a teff release from 2023.[^kephis-teff2025]

<a id="source"></a>The list names KALRO KATUMANI as owner and KALRO as maintainer and seed source.[^kephis-teff2025]

<a id="altitude"></a>The entry gives a production altitude range of 250–2,000 metres above sea level.[^kephis-teff2025]

<a id="zones"></a>The entry lists agro-ecological zones LM 4, LM 5 and LM 6.[^kephis-teff2025]

## Choose a lot and a production plan

Match both release name and code to the seed documentation, then ask the maintainer or local extension service for the applicable season, rainfall/irrigation needs, soil conditions, sowing depth and rate, nutrient plan and grain-harvest cue. The altitude range cannot replace that local assessment, and an agro-ecological code cannot be assigned to a garden from elevation alone.

The [existing sowing task](../procedures/sow-teff-grain.md) distinguishes an A. L. White supplier route from a Quncho field experiment. Neither is automatically the production protocol for this Kenyan release. Do not substitute a forage cutting schedule for grain maturity. The [harvest task](../procedures/harvest-and-clean-teff-grain.md) likewise keeps its own source and cultivar scopes.

The list’s maturity and yield columns are not converted into a household calendar or expected edible output: the inspected table does not establish the maturity start/end definition, grain-moisture basis or site-by-season results. Obtain the underlying local evaluation before planning from those figures. For a poor stand or lodging, retain lot identity, sowing conditions and recent water/nutrient/weather records and seek a cultivar-specific assessment before changing inputs; no cultivar-specific rescue treatment is established here.

No container, greenhouse, hydroponic, aquaponic or aeroponic method has been verified for this release. No garden outcome has been supplied. See [shared source inspection](../sources/teff-kenya-varieties-research.md).

[^kephis-teff2025]: [KEPHIS — National Crop Variety List, Kenya, version 5-2-2025; section 59, National Teff Variety List, page 232](https://www.kephis.go.ke/sites/default/files/2025-02/NATIONAL%20CROP%20VARIETY%20LIST-%202025%20EDITION.pdf).
