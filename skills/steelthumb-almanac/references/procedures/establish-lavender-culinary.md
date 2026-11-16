---
type: Procedure
title: 'Establish and Prune Culinary Lavender (Lavandula angustifolia)'
description: 'Step-by-step establishment, sharp alkaline drainage siting, bare-wood pruning protection, cutting propagation, and zero-pesticide culinary quarantine for Lavandula angustifolia.'
status: draft
sources:
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: rhs_lavender_guide
    title: 'Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)'
    resource: 'https://www.rhs.org.uk/plants/lavender/growing-guide'
  - id: pmc_9000678
    title: 'Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/'
  - id: pmc_10096058
    title: 'Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/'
  - id: ncsu_lavender_prod
    title: 'NC State Extension — Lavender History, Taxonomy, and Production'
    resource: 'https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/'
  - id: csu_lavender
    title: 'Colorado State University Extension — Growing Lavender in Colorado'
    resource: 'https://extension.colostate.edu/resource/growing-lavender-in-colorado/'
  - id: umass_lavender
    title: 'UMass Extension — Lavender Production in Massachusetts'
    resource: 'https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: establish-clean-species-stock
      kind: recommendation
      statement: 'Verify true Lavandula angustifolia nursery stock (not high-camphor L. × intermedia) from clean biosecure sources, enforcing a zero non-food systemic pesticide boundary and at least a 90-day pesticide-free hold before culinary flower harvest.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero home-pesticide edible flower rule and 3-month hold on non-food nursery plants'
        - source_id: pmc_9000678
          relation: supports
          locator: 'GC-MS low-camphor L. angustifolia verification vs. high-camphor lavandin'
        - source_id: pmc_10096058
          relation: supports
          locator: 'Morphological separation of L. angustifolia and L. × intermedia'
        - source_id: rhs_lavender_guide
          relation: supports
          locator: 'High-risk Xylella fastidiosa sourcing check'
    - id: site-raised-alkaline-drainage
      kind: recommendation
      statement: 'Plant spring container stock into sharply drained, full-sun neutral-to-alkaline beds (pH 6.4–8.3) raised 20–30 cm above heavy clay, spacing plants 60–90 cm apart for airflow without heavy organic wood-chip crown mulch.'
      quantity:
        property: clay_bed_mound_height
        unit: cm
        min: 20
        max: 30
      evidence:
        - source_id: rhs_lavender_guide
          relation: supports
          locator: '20–30 cm raised beds/mounds on heavy clay and spring planting window'
        - source_id: ncsu_lavender_prod
          relation: supports
          locator: 'Target pH 6.4–8.3, 2–3 ft airflow spacing, and avoidance of wet sawdust/wood-chip mulch'
        - source_id: csu_lavender
          relation: qualifies
          locator: 'Warning against mixing sand/gravel directly into native clay; use raised beds or 1/4-inch bark'
        - source_id: umass_lavender
          relation: supports
          locator: 'Target pH 6.5–7.5 and crushed-stone mineral surface mulch kept clear of crown'
    - id: green-wood-annual-shear
      kind: recommendation
      statement: 'After flowering ends in late summer, shear off old stalks plus roughly 2.5 cm of leafy green growth to maintain compact structure without ever cutting into leafless bare wood.'
      quantity:
        property: leafy_shoot_trim_margin
        unit: cm
        value: 2.5
      evidence:
        - source_id: rhs_lavender_guide
          relation: supports
          locator: 'Late-summer removal of flower stalks plus 2.5 cm green shoot growth without bare-wood cuts'
        - source_id: csu_lavender
          relation: supports
          locator: 'Annual trim leaving leafy green growth intact'
        - source_id: umass_lavender
          relation: supports
          locator: 'Avoid pruning down into old bare woody stems'
    - id: softwood-cutting-propagation
      kind: recommendation
      statement: 'Renew aging woody plants by rooting 10 cm non-flowering stem cuttings in aerated 1:1 perlite mineral mix; tip cuttings root in roughly 14 days with 24–27 °C bottom heat.'
      quantity:
        property: tip_cutting_length
        unit: cm
        value: 10
      evidence:
        - source_id: ncsu_lavender_prod
          relation: supports
          locator: 'DeBaggio 4-inch (10 cm) tip-cutting method rooting in 14 days at 75–80 °F (24–27 °C)'
        - source_id: rhs_lavender_guide
          relation: supports
          locator: 'Softwood, semi-ripe, and hardwood lavender cutting schedule'
  relations:
    - predicate: applies_to
      target: /crops/lavender-culinary.md
---

# Procedure: Establish and Prune Culinary Lavender

This procedure establishes pesticide-free flower stands for [Culinary Lavender](../crops/lavender-culinary.md) (*Lavandula angustifolia*) with durable winter drainage and proper green-wood maintenance.

## Step 1: Verify species, clean stock & zero systemic pesticide boundary

<a id="establish-clean-species-stock"></a>Confirm botanical labels specify ***Lavandula angustifolia*** rather than *Lavandula × intermedia* (lavandin), avoiding high-camphor medicinal strains (`10.11–12.55%` camphor vs. `0.32–0.97%` in true English lavender) and inspecting stock for compact (`<= 50 cm`) unbranched floral habit.[^pmc_9000678][^pmc_10096058] Maintain a **zero non-food systemic ornamental pesticide boundary**: treat newly bought ornamental plants under a **`>= 90-day`** pesticide-free hold and discard any early buds formed before site establishment, harvesting only unsprayed new growth.[^rhs_edible_flowers] Source locally propagated or plant-passported shrubs to manage *Xylella fastidiosa* biosecurity risk.[^rhs_lavender_guide]

## Step 2: Build sharp alkaline drainage & plant in spring

<a id="site-raised-alkaline-drainage"></a>Choose an exposed, full-sun site with neutral-to-alkaline mineral drainage (`pH 6.4–8.3`; `6.5–7.5` in humid northeast production).[^ncsu_lavender_prod][^umass_lavender] On silt or clay soils:

- Build a **raised bed or ridge mound `20–30 cm` (`8–12 in`) high** rather than digging damp planting holes in flat clay, or grow in `30–40 cm` containers holding up to `25%` coarse grit.[^rhs_lavender_guide]
- Follow CSU's structural caution: **do not stir sand or gravel directly into native clay**, which packs into dense concrete; amend raised fill with weathered `1/4-inch` bark or imported sharp mineral loam instead.[^csu_lavender]
- Plant in spring (April–May) spaced **`60–90 cm` (`2–3 ft`)** apart (`30–45 cm` only for low hedges) for rapid leaf drying, omit high-nitrogen fertilizers, and top-dress with coarse gravel or crushed stone held clear of the woody crown rather than damp sawdust or wood chips.[^rhs_lavender_guide][^ncsu_lavender_prod][^umass_lavender]

## Step 3: Prune cleanly into green wood after bloom

<a id="green-wood-annual-shear"></a>Once main summer flowering ends in late summer, shear away spent flower stalks along with **`~2.5 cm` (`1 in`, roughly `1/3`) of leafy green foliage** to keep canopies dense and resistant to snow or wind splitting.[^rhs_lavender_guide][^csu_lavender] Stop strictly above visible green leaves — **never shear down into bare, leafless older wood**, as lavender stems rarely break buds from hardened basal wood and severe cuts often kill shrubs.[^rhs_lavender_guide][^umass_lavender] In cold zones, withhold judgment on sluggish spring plants until warm weather triggers delayed green-up.[^csu_lavender]

## Step 4: Replace woody crowns via cuttings

<a id="softwood-cutting-propagation"></a>When older clumps turn woody at `5+` years, propagate replacement culinary lines rather than deep-cutting the parent crown.[^rhs_lavender_guide] Strip leaves from the basal half of **`10 cm` (`4 in`) non-flowering tip cuttings**, stick into free-draining 1:1 perlite:peat (or 1:1 perlite:clay frit for fall semi-hardened wood), and hold gentle `24–27 °C` (`75–80 °F`) bottom heat without waterlogging; soft tip shoots normally root within `14 days`.[^ncsu_lavender_prod][^rhs_lavender_guide]

---

## References

[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)
[^rhs_lavender_guide]: [Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)](https://www.rhs.org.uk/plants/lavender/growing-guide)
[^pmc_9000678]: [Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/)
[^pmc_10096058]: [Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/)
[^ncsu_lavender_prod]: [NC State Extension — Lavender History, Taxonomy, and Production](https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/)
[^csu_lavender]: [Colorado State University Extension — Growing Lavender in Colorado](https://extension.colostate.edu/resource/growing-lavender-in-colorado/)
[^umass_lavender]: [UMass Extension — Lavender Production in Massachusetts](https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts)
