---
type: Procedure
title: 'Establish Agave Food Cultivars from Cured Offset Pups'
description: 'Frost-safe site drainage, PPE for spines and caustic oxalate-saponin sap, 10-30 day pup wound callusing, and multi-year quiote flower-stalk suppression.'
status: draft
sources:
  - id: ucdavis_agave
    title: 'UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (Aug 2023)'
    resource: 'https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf'
  - id: rhs_agave
    title: 'Royal Horticultural Society (RHS): How to Grow Agave'
    resource: 'https://www.rhs.org.uk/plants/agave'
  - id: pmc_agave_burn
    title: 'Ontiveros & Minns (2021): Agave Sap Dermatitis and Puncture Arthrotomy (PMC8143809)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/agave-food-cultivars.md
  claims:
    - id: establish-agave-site-drainage-and-frost
      kind: recommendation
      statement: 'Select sunlit sloped beds with loose gravelly or sandy mineral texture free of winter ponding and low frost pockets, planting frost-sensitive A. tequilana only where temperatures stay above ~0 C (32-36 F) and reserving A. salmiana or A. americana for sites dropping near -4 C (23-24 F).'
      quantity:
        property: frost_free_threshold_tequilana
        unit: F
        min: 32
        max: 36
        basis: 'Lower safe ambient boundary before leaf/meristem frost injury in Agave tequilana'
      applicability:
        conditions: 'Excess winter clay wetness kills established rosettes faster than summer drought.'
      evidence:
        - source_id: ucdavis_agave
          relation: supports
          locator: 'California frost risk zones and cold-air drainage site selection'
        - source_id: rhs_agave
          relation: supports
          locator: 'Sharp drainage, raised beds, and gravel collar mulching'
    - id: establish-agave-pup-harvest-and-cure
      kind: recommendation
      statement: 'Equip workers with waterproof gloves, sleeves, and eye protection before severing healthy offset pups (hijuelos), then leave dug offsets exposed in dry air and sun for 10-30 days (20-30 days on thicker A. salmiana stems) until basal cuts dry and callus completely before planting.'
      quantity:
        property: pup_callus_cure_days
        unit: day
        min: 10
        max: 30
        basis: 'Required open-air/sunlight drying period before transplanting detached pups'
      applicability:
        conditions: 'Always delay first irrigation briefly after setting bare-root pups into warm coarse soil.'
      evidence:
        - source_id: pmc_agave_burn
          relation: supports
          locator: 'Protective barrier PPE against caustic calcium oxalate/saponin sap and spine puncture'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Offset excavation, 10-30 d / 20-30 d curing, and nursery size progression'
    - id: establish-agave-quiote-removal
      kind: recommendation
      statement: 'Inspect mature rosettes at years 6-8 for sudden central flower-stalk (quiote) elongation and sever emerging shoots early (4-7 months prior to jima harvest) so carbohydrate reserves remain concentrated in the stem core rather than bolting into woody bloom.'
      quantity:
        property: pre_harvest_quiote_cutoff
        unit: month
        min: 4
        max: 7
        basis: 'Holding interval after quiote removal before jima harvest in mature tequilana/pina plots'
      applicability:
        conditions: 'Skip quiote truncation only when intentionally harvesting wild seed; aguamiel plants undergo central bud carving instead.'
      evidence:
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Quiote truncation 4-7 months ahead of year 6-8 jimado'
---

# Establish Agave Food Cultivars from Cured Offset Pups

Applies to: [Agave Food Cultivars](../crops/agave-food-cultivars.md).

## Site Selection, Drainage, and Frost Triage

1. <a id="establish-agave-site-drainage-and-frost"></a>**Microclimate match:** Survey winter night lows before selecting clones. *Agave tequilana* tolerates little frost—experiencing foliar and crown injury when temperatures dip into 0-2 C (32-36 F) or destructive freeze loss below 25-32 F—whereas *A. salmiana* and *A. americana* endure freezes down near -4 C (23-24 F) once dry[^ucdavis_agave].
2. **Soil engineering:** Choose sunlit gentle slopes or raised gravel mounds with free cold-air drainage and coarse, sharp-draining sandy/rocky soil; amend heavy garden loams generously with crushed grit or plant on berms topped with inorganic gravel around the crown so winter moisture drains away rapidly[^rhs_agave][^ucdavis_agave].

## Offset Removal, PPE, and Wound Callusing

1. **Pre-work hazard control:** Raw agave sap splashes loaded with steroidal saponins and sharp calcium oxalate raphides burn bare skin ("agave burn"), and rigid spine tips can penetrate joint capsules[^pmc_agave_burn]. Before digging mother clumps, snip offending terminal spines cleanly, suit up in thick waterproof gloves, long sleeves, long pants, boots, and sealed eye goggles, and keep soap and clean wash water nearby[^pmc_agave_burn].
2. <a id="establish-agave-pup-harvest-and-cure"></a>**Digging & 10-30 day callusing:** Select vigorous daughter offsets (*hijuelos* typically 12-40 cm / 5-16 in nursery grade up to larger *salmiana* transplants) growing from healthy, rot-free mother plants[^ucdavis_agave]. Sever cleanly from the mother rhizome with a sharp shovel or knife, brush away soil, and lay detached pups out in dry air/sunlight for **10-30 days** (**20-30 days** for thick *salmiana* bases) until every cut edge dries hard and callused[^ucdavis_agave].

## Transplanting and Multi-Year Canopy Care

1. Set callused pups upright in dry, warm planting holes just deep enough to steady the root plate without burying green leaf axils, spacing wide enough to walk around armored leaf tips once rosettes span 1-3+ m at maturity[^rhs_agave].
2. Allow roots to anchor in warm dry soil before sparing drip irrigation, keeping irrigation cycles well spaced so roots breathe between wettings[^ucdavis_agave][^rhs_agave].
3. <a id="establish-agave-quiote-removal"></a>From year 6 onward, watch rosette centers closely during spring warmth: for *piña*-harvested varieties, cut emerging central flower stalks (*quiotes*) early—**4 to 7 months** before planned *jima* harvest—to channel carbohydrate accumulation back into the stem core rather than tall bloom[^ucdavis_agave].

## References

[^ucdavis_agave]: [UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (August 2023)](https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf)
[^rhs_agave]: [Royal Horticultural Society (RHS): How to Grow Agave](https://www.rhs.org.uk/plants/agave)
[^pmc_agave_burn]: [Ontiveros & Minns (2021): Agave Sap Dermatitis and Arthrotomy (PMC8143809)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/)
