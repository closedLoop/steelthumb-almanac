---
type: Procedure
title: Sow mungbean for grain
description: Choose a regional field route before setting depth and density.
status: draft
sources:
- id: aciar-mungbean
  title: Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR
    MN214 (2020; released 2021)
  resource: https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf
- id: afcm-mungbean
  title: Oplinger, Hardman, Kaminski, Combs and Doll — Mungbean, Alternative Field Crops Manual (May 1990;
    webpage updated November 1997)
  resource: https://www.hort.purdue.edu/newcrop/afcm/mungbean.html
- id: tnau-mungbean
  title: TNAU — Greengram crop production (4 June 2013)
  resource: https://agritech.tnau.ac.in/agriculture/pulses_greengram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: The Cambodian guide specifies a sowing depth of 3–5 cm.
    applicability:
      conditions: ACIAR Cambodian field production; rice-residue and soil-water context, not containers
        or sprouts.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 13, Plant population and sowing depth
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 5
      basis: Field seed placement, not tray cover.
  - id: density
    kind: recommendation
    statement: Target 20–30 established plants/m² in non-irrigated dry-season fields, or 30–40 in wet-season
      or irrigated fields.
    applicability:
      conditions: ACIAR Cambodian field production; rice-residue and soil-water context, not containers
        or sprouts.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 13, Plant population and sowing depth
    quantity:
      property: dry_season_plant_density
      unit: plant/m2
      min: 20
      max: 30
      basis: Established plants, not seed count; wet/irrigated alternative in statement.
  - id: us-layout
    kind: recommendation
    statement: The historical US route uses 1½-inch depth and nine seeds per foot in 30-inch rows.
    applicability:
      conditions: Historical Wisconsin/Minnesota field guidance; local cultivar and season suitability
        require confirmation.
    evidence:
    - source_id: afcm-mungbean
      relation: supports
      locator: V.C Method and rate of seeding
    quantity:
      property: sowing_depth
      unit: inch
      value: 1.5
      basis: Historical US route; nine seeds per linear foot, not plants per square foot.
  - id: tn-layout
    kind: recommendation
    statement: TNAU dibbles field seed at 30 × 10 cm spacing.
    applicability:
      conditions: TNAU Tamil Nadu field guidance dated 2013; not a universal calendar or current product
        label.
    evidence:
    - source_id: tnau-mungbean
      relation: supports
      locator: 5. Sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Field layout with 10 cm within-row spacing; source gives no depth here.
  relations:
  - predicate: applies_to
    target: /crops/mungbean.md
---

# Sow mungbean for grain

Have labeled viable planting seed, prepared soil, a means of measuring spacing, and access to water if using an irrigated route. Resolve local season and cultivar before sowing. The following alternatives are not one combined recipe.

<a id="depth"></a>
The Cambodian guide specifies a sowing depth of 3–5 cm.[^aciar-mungbean]

<a id="density"></a>
Target 20–30 established plants/m² in non-irrigated dry-season fields, or 30–40 in wet-season or irrigated fields.[^aciar-mungbean]

<a id="us-layout"></a>
The historical US route uses 1½-inch depth and nine seeds per foot in 30-inch rows.[^afcm-mungbean]

<a id="tn-layout"></a>
TNAU dibbles field seed at 30 × 10 cm spacing.[^tnau-mungbean]

For the Cambodian route, seed count must allow for tested germination and expected field establishment; target plant density is not the number of seeds to sow. Row layout and moisture suitability need local guidance. Do not supply the TNAU depth gap by silently borrowing the US value. The older US geometry can be laid out by hand as an editorial adaptation of field planting, without claiming a tested home-garden optimum.

Confirm a mungbean-compatible inoculant and its current application/storage directions. Product-specific nutrient and inoculant doses are not supplied here. Poor emergence requires distinguishing unsprouted seed, crust-trapped shoots and missing seedlings; record moisture and visible damage before resowing. Continue to [care](care-for-mungbean.md). [Crop hub](../crops/mungbean.md).


[^aciar-mungbean]: [Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR MN214 (2020; released 2021)](https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf).
[^afcm-mungbean]: [Oplinger, Hardman, Kaminski, Combs and Doll — Mungbean, Alternative Field Crops Manual (May 1990; webpage updated November 1997)](https://www.hort.purdue.edu/newcrop/afcm/mungbean.html).
[^tnau-mungbean]: [TNAU — Greengram crop production (4 June 2013)](https://agritech.tnau.ac.in/agriculture/pulses_greengram.html).
