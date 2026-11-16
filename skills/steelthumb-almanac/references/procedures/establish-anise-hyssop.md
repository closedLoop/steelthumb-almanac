---
type: Procedure
title: 'Establish Anise Hyssop: Drainage, Propagation, Spacing, and Stand Renewal'
description: 'How to site, sow or divide, space, protect from slugs and rabbits, and manage deadheading vs self-seeding for short-lived Agastache foeniculum clumps.'
status: draft
sources:
  - id: uw-anise-hyssop
    title: 'UW-Madison Horticulture Extension: Anise Hyssop, Agastache foeniculum'
    resource: https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/
  - id: ncsu-anise-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Agastache foeniculum'
    resource: https://plants.ces.ncsu.edu/plants/agastache-foeniculum/
  - id: pfaf-anise-hyssop
    title: 'Plants For A Future: Agastache foeniculum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/anise-hyssop.md
  claims:
    - id: light-required-seed-sowing
      kind: recommendation
      statement: 'Surface-sow or barely cover Agastache foeniculum seed because light improves germination, optionally after cold-moist stratification; seedlings typically emerge in 1-4 weeks and often bloom the first year.'
      quantity:
        property: germination_duration
        unit: wk
        min: 1
        max: 4
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Propagation section (light for germination, cold stratification, first-year bloom)
        - source_id: pfaf-anise-hyssop
          relation: supports
          locator: Propagation section (barely cover seed, germinates in 1-4 weeks)
    - id: vegetative-propagation-for-hybrids
      kind: recommendation
      statement: 'Propagate straight clumps by spring or fall division and propagate sterile hybrids such as Blue Fortune by spring basal or summer semi-ripe stem cuttings because hybrids do not come true from seed.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Propagation and Cultivars sections (division and Blue Fortune sterility)
        - source_id: pfaf-anise-hyssop
          relation: supports
          locator: Propagation section (spring basal and summer semi-ripe cuttings)
    - id: plant-spacing-for-airflow
      kind: recommendation
      statement: 'Space plants 12-36 in (1-3 ft) apart in full sun and sharp-draining sandy or loamy soil to prevent winter crown rot and humid foliar mildew or rust.'
      quantity:
        property: plant_spacing
        unit: in
        min: 12
        max: 36
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Culture section (sun, well-drained soil, rot/mildew notes)
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Cultural Conditions and spacing/width range
    - id: spring-shoot-and-volunteer-care
      kind: recommendation
      statement: 'Guard emerging spring shoots from slugs and rabbits, keep heavy moisture and mulch off crowns, and choose either deadheading to limit weeds or leaving late spikes to self-seed replacement crowns.'
      evidence:
        - source_id: pfaf-anise-hyssop
          relation: supports
          locator: Cultivation section (slug damage on young spring growth)
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Culture section (rabbit protection on young growth, deadheading vs volunteer renewal)
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Care and wildlife resistance notes
---

# Establish Anise Hyssop (*Agastache foeniculum*)

This procedure covers planting, propagation, spacing, and first-season care for [anise hyssop](../crops/anise-hyssop.md).

## 1. Site selection and sharp drainage

1. Choose an open **full-sun** bed (`>=6 hr` direct sun daily); light shade is tolerated in hot summers, but excessive shade causes floppy tall stems that require staking.[^uw-anise-hyssop][^ncsu-anise-hyssop]
2. Prioritize drainage over fertility: sandy, gravelly, rocky, or loose loamy beds keep winter moisture off the crown taproot, whereas heavy waterlogged clay causes rapid crown and root rot.[^uw-anise-hyssop][^ncsu-anise-hyssop] Avoid heavy rich manuring that induces soft, sprawling shoots.[^uw-anise-hyssop]

## 2. Seed sowing vs. vegetative propagation

<a id="light-required-seed-sowing"></a>1. **From seed (true species only)**: Press seeds firmly onto moist, fine seed-starting mix in early spring indoors or in a cold frame after optional cold-moist stratification, and leave bare or dust with only a whisper of mix because seeds require light to germinate.[^uw-anise-hyssop][^pfaf-anise-hyssop] Germination typically completes in `1–4 weeks`, and spring transplants often produce flower spikes in their first summer.[^uw-anise-hyssop][^pfaf-anise-hyssop]

<a id="vegetative-propagation-for-hybrids"></a>2. **By division or cuttings (named clones and sterile hybrids)**: Divide established clumps in spring as shoots emerge or in early autumn before freeze-up, discarding any mushy older core.[^uw-anise-hyssop][^pfaf-anise-hyssop] For sterile hybrids such as `'Blue Fortune'` (which produce no viable seed), take `basal` greenwood shoots in spring or `semi-ripe` lateral stem cuttings in summer rather than sowing volunteers.[^uw-anise-hyssop][^pfaf-anise-hyssop]

## 3. Spacing, watering, and early protection

<a id="plant-spacing-for-airflow"></a>1. Set transplants or seedlings `12–36 in` (`1–3 ft`) apart depending on soil richness and cultivar vigor so air circulates freely through mature `1–3 ft` clumps, limiting powdery mildew and foliar rust in humid weather.[^uw-anise-hyssop][^ncsu-anise-hyssop]
2. Water evenly until new roots anchor into surrounding soil, then taper watering so soil dries between rains; established taprooted plants are moderately drought-tolerant and resent continuously wet crowns.[^uw-anise-hyssop][^pfaf-anise-hyssop] Avoid overhead watering that wets lower foliage late in the day.[^ncsu-anise-hyssop]

<a id="spring-shoot-and-volunteer-care"></a>3. Protect tender emerging spring shoots with barriers or collars against **slugs** and **rabbits**, which browse young foliage even though mature aromatic stems are strongly deer- and rabbit-resistant.[^pfaf-anise-hyssop][^uw-anise-hyssop][^ncsu-anise-hyssop] Keep coarse mulch pulled `1–2 in` back from stems so winter moisture does not pond against the crown.
4. Decide stand strategy by late summer:
   - **Tidy border / cultivar purity**: Deadhead spent spikes promptly to extend lateral flowering and suppress self-sown seedlings (note seed-grown volunteers around `'Blue Fortune'` will not come true).[^uw-anise-hyssop]
   - **Self-sustaining herb stand**: Leave a few late spikes uncut to feed goldfinches and drop nutlets; rogue excess seedlings or pot strong volunteers each spring to replace declining `2–4`-year-old mother crowns.[^uw-anise-hyssop][^ncsu-anise-hyssop]

## Sources

[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^ncsu-anise-hyssop]: NC State Extension Gardener Plant Toolbox: *Agastache foeniculum* — <https://plants.ces.ncsu.edu/plants/agastache-foeniculum/>
[^pfaf-anise-hyssop]: Plants For A Future: *Agastache foeniculum* — <https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum>
