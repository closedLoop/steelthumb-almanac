---
type: Procedure
title: 'Harvest, Brix Test, and Manage Post-Freeze Deterioration in Sugarcane'
description: 'Maturity assessment from basal-to-top Brix gradients, clean low-stubble cutting before damaging freezes, and spoilage limits after 25 F (-4 C) freeze events.'
status: draft
sources:
  - id: uf_gardening_sugarcane
    title: 'UF/IFAS Gardening Solutions: Sugarcane'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sugarcane/'
  - id: lsu_pub2859
    title: 'LSU AgCenter Pub. 2859: Sugarcane Production Handbook'
    resource: 'https://www.lsuagcenter.com/~/media/system/9/b/7/f/9b7fa6b6eb4be243e989eec3ff004b8f/pub2859sugarcaneproduction514final.pdf'
  - id: lsu_brix_gravois
    title: 'LSU AgCenter Pub. 2888: Estimating Brix Values to Improve Sugarcane Quality'
    resource: 'https://www.lsuagcenter.com/articles/connected/estimating-brix-values-to-improve-sugarcane-quality'
  - id: lsu_disease_control
    title: 'LSU AgCenter: Controlling Sugarcane Disease'
    resource: 'https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugarcane.md
  claims:
    - id: harvest-sugarcane-brix-gradient
      kind: descriptive
      statement: 'Sucrose accumulates upward from mature basal internodes toward immature upper joints; field punch sampling middle and upper internodes with a hand refractometer verifies whether soluble solids (Brix) have climbed high enough for milling or fresh chewing.'
      applicability:
        conditions: 'Late-season ripening checks prior to cutting.'
      evidence:
        - source_id: lsu_brix_gravois
          relation: supports
          locator: 'Basal-to-top internode filling and field punch refractometer test'
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Lower-joint maturity before top growth finishes'
    - id: harvest-sugarcane-freeze-decay-window
      kind: descriptive
      statement: 'Stalks exposed to 25 F (-4 C) or lower for 6-10 hours suffer cell rupture and microbial sucrose inversion, leaving only ~2 weeks (susceptible cultivars) to ~4 weeks (tolerant cultivars) of usable juice before souring.'
      quantity:
        property: post_freeze_usable_window
        unit: week
        min: 2
        max: 4
        basis: 'Following 6-10 hours at or below 25 F (-4 C), depending on cultivar freeze tolerance'
      applicability:
        conditions: 'Late-autumn or winter freeze events prior to completed harvest.'
      evidence:
        - source_id: lsu_pub2859
          relation: supports
          locator: 'Freeze injury temperature/duration thresholds and cultivar deterioration windows'
    - id: harvest-sugarcane-topping-and-ratoon-hygiene
      kind: recommendation
      statement: 'Cut stalks cleanly at or near soil level with sanitized blades before lethal frost, remove green immature tops and trash leaves before juicing, and mulch or bank overwintered stools where light freezes occur.'
      applicability:
        conditions: 'Ratooning garden beds and small-scale syrup crushing.'
      evidence:
        - source_id: uf_gardening_sugarcane
          relation: supports
          locator: 'Harvest before frost, basal consumption, and stool banking/protection'
        - source_id: lsu_disease_control
          relation: supports
          locator: 'Blade sanitation to prevent mechanical spread of RSD and leaf scald between stools'
---

# Harvest, Brix Test, and Manage Post-Freeze Deterioration in Sugarcane

Applies to: [Sugarcane](../crops/sugarcane.md).

## Readiness Inspection and Brix Testing

1. **Visual senescence:** Wait until autumn cooler nights and earlier nitrogen cutoff slow apical growth and natural lower leaves dry off along mature basal joints[^uf_gardening_sugarcane][^lsu_brix_gravois].
2. **Stalk gradient check:** <a id="harvest-sugarcane-brix-gradient"></a>Because sugarcane accumulates sucrose progressively from bottom internodes upward, basal joints sweeten first while the top green joints remain dilute[^lsu_brix_gravois][^uf_gardening_sugarcane]. Use a stalk punch and calibrated handheld refractometer on representative middle and upper internodes to verify that dissolved solids (Brix) have leveled upward rather than chewing only a single lower joint[^lsu_brix_gravois].

## Pre-Freeze Cutting and Stool Protection

1. **Tool sanitation:** <a id="harvest-sugarcane-topping-and-ratoon-hygiene"></a>Clean and disinfect cutting knives or machetes between distinct clones or disease-suspect patches because sap transferred on blades transmits ratoon stunting disease and leaf scald mechanically to next year's ratoon crop[^lsu_disease_control].
2. **Ground-level cutting & topping:** Cut stalks cleanly near ground level (avoiding ragged split stubble that harbors rot), strip adherent leaves, and cut off the unripe green apex just above the topmost mature node before washing and milling or storing[^uf_gardening_sugarcane][^lsu_brix_gravois].
3. **Seedcane & ratoon survival:** Save uninjured healthy stalks covered in frost-free soil banks if replanting in spring, and protect cut stools with soil or dry mulch where winter freezes threaten crown buds[^uf_gardening_sugarcane][^lsu_pub2859].

## Freeze Triage and Rapid Processing

1. <a id="harvest-sugarcane-freeze-decay-window"></a>**Freeze threshold:** When air temperatures hold at or below 25 F (-4 C) for 6-10 hours, cell walls freeze and crack; microorganisms colonize thawed juice and convert sucrose into acidic, gummy degradation products[^lsu_pub2859]. Harvest and mill freeze-hit cane immediately—usable quality drops within approximately 2 weeks in freeze-sensitive cultivars and within roughly 4 weeks even in more tolerant commercial lines[^lsu_pub2859].
2. **Sensory rejection:** Discard stalks with vinegar-sour odor, dark red internal rot streaks, or frothy juice exudate at cracks; wash clean harvested stalks thoroughly and boil extracted juice promptly for syrup to avoid microbial souring[^uf_gardening_sugarcane][^lsu_pub2859].

## References

[^uf_gardening_sugarcane]: [UF/IFAS Gardening Solutions: Sugarcane](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sugarcane/)
[^lsu_pub2859]: [LSU AgCenter Pub. 2859: Sugarcane Production Handbook](https://www.lsuagcenter.com/~/media/system/9/b/7/f/9b7fa6b6eb4be243e989eec3ff004b8f/pub2859sugarcaneproduction514final.pdf)
[^lsu_brix_gravois]: [LSU AgCenter Pub. 2888: Estimating Brix Values to Improve Sugarcane Quality](https://www.lsuagcenter.com/articles/connected/estimating-brix-values-to-improve-sugarcane-quality)
[^lsu_disease_control]: [LSU AgCenter: Controlling Sugarcane Disease](https://www.lsuagcenter.com/topics/crops/sugarcane/diseases/controlling-disease)
