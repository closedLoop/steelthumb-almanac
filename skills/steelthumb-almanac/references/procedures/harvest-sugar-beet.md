---
type: Procedure
title: 'Lift, Defoliate, and Store Sugar Beet at Peak Autumn Sucrose'
description: 'Timing autumn sucrose peak in cool sunny weather, clean crown defoliation, fungal vs nutritional inspection before lifting, and clean root-sugar handling.'
status: draft
sources:
  - id: uw_sugarbeet
    title: 'UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)'
    resource: 'https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx'
  - id: umn_boron
    title: 'UMN Extension: Boron in Minnesota Soils'
    resource: 'https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils'
  - id: umn_nitrogen
    title: 'UMN Extension: Sugarbeet Fertilizer Guidelines'
    resource: 'https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines'
  - id: smbsc_2024
    title: 'Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide'
    resource: 'https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugar-beet.md
  claims:
    - id: harvest-sugar-beet-cool-ripening
      kind: recommendation
      statement: 'Allow full autumn maturation—starting roughly 90 days after emergence—through bright 18-27 C (65-80 F) days and 4-10 C (40-50 F) nights before lifting late September through October when root sucrose peaks near 13-22%.'
      quantity:
        property: maturity_minimum_dae
        unit: day
        value: 90
        basis: 'Minimum days after emergence before cool-night sucrose translocation peaks in autumn'
      applicability:
        conditions: 'Cool temperate autumn prior to deep soil freezing; heavy late N blunts sugar concentration.'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Autumn temperature physiology (65-80 F / 40-50 F) and late Sept-Oct lifting'
        - source_id: umn_nitrogen
          relation: supports
          locator: 'Nitrate depletion required for high root sucrose purity'
    - id: harvest-sugar-beet-defoliate-and-sort
      kind: recommendation
      statement: 'Lift roots without bruising or snapping deep tips prior to deep ground freeze, trim off all green foliage and woody crown buds cleanly before storage, and cull any beets with blackened heart rot or dark Rhizoctonia crown decay.'
      applicability:
        conditions: 'Fresh slicing/diffusion or cold humid cellar/clamp holding; decaying roots rapidly spoil piles.'
      evidence:
        - source_id: uw_sugarbeet
          relation: supports
          locator: 'Complete defoliation before storage and pre-freeze harvest timing'
        - source_id: umn_boron
          relation: supports
          locator: 'Internal blackened dry heart-rot culling check'
        - source_id: smbsc_2024
          relation: supports
          locator: 'Rhizoctonia crown rot identification at lifting'
---

# Lift, Defoliate, and Store Sugar Beet at Peak Autumn Sucrose

Applies to: [Sugar Beet](../crops/sugar-beet.md).

## Autumn Maturation Assessment

1. <a id="harvest-sugar-beet-cool-ripening"></a>Allow plants at least **90 days after emergence** to establish a full photosynthetic canopy, then keep foliage intact through crisp, sunny autumn days (**18-27 C / 65-80 F**) followed by cool nights (**4-10 C / 40-50 F**), which halt excess top expansion and drive high **13-22% sucrose** accumulation down into the conical taproot[^uw_sugarbeet].
2. Resist late-summer topdressing with nitrogen or heavy irrigation late in the cycle: mild autumn soil moisture depletion alongside depleted soil nitrate yields higher sucrose purity and lower mineral/amino impurities during syrup boiling[^umn_nitrogen][^uw_sugarbeet].

## Lifting, Crown Defoliation, and Quality Triage

1. **Harvest window:** Lift in **late September through October** before subfreezing weather locks topsoil solid around roots[^uw_sugarbeet]. Loosen soil along the bed side with a broadfork or digging spade rather than yanking foliage, which snaps deep taproot points or cracks shoulders.
2. <a id="harvest-sugar-beet-defoliate-and-sort"></a>**Complete defoliation & trimming:** Immediately cut away every leaf petiole and slice thinly across the top green-necked crown bud ("topping") so roots cannot sprout leaves in storage and bitter crown salts do not enter kitchen extraction[^uw_sugarbeet].
3. **Disease & heart-rot cull:** Inspect trimmed cross-sections on the crown right away: discard any root showing hollow, dry blackened terminal cavity typical of **boron heart rot**[^umn_boron] or dark sunken lesions at the crown collar typical of *Rhizoctonia solani* crown rot[^smbsc_2024], keeping only firm white sound taproots for holding or syrup making.

## Cleaning and Kitchen Sugar Extraction Hygiene

Brush off loose soil cleanly—if storing briefly in cold humid root-cellar bins, keep unwashed damp soil light and inspect often for storage rot; when ready to process immediately, scrub roots spotless in cool potable water, peel away the thin earthy outer skin completely, slice roots thinly, and extract sucrose in clean hot water (discarding high-oxalate leafy crowns rather than cooking them into sweet syrup).

## References

[^uw_sugarbeet]: [UW/NDSU/UMN Extension: Sugarbeet (Alternative Field Crops Manual)](https://corn.agronomy.wisc.edu/Crops/Sugarbeet.aspx)
[^umn_boron]: [University of Minnesota Extension: Boron in Minnesota Soils](https://extension.umn.edu/micro-and-secondary-macronutrients/boron-minnesota-soils)
[^umn_nitrogen]: [University of Minnesota Extension: Sugarbeet Fertilizer Guidelines](https://extension.umn.edu/crop-specific-needs/sugarbeet-fertilizer-guidelines)
[^smbsc_2024]: [Southern Minnesota Beet Sugar Cooperative: 2024 Sugar Beet Production Guide](https://www.smbsc.com/agronomy/Quicksheets/2024%20SMBSC%20Sugar%20Beet%20Production%20Guide.pdf)
