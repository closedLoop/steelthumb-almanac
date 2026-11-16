---
type: Procedure
title: 'Establish and Contain Sweet Woodruff in Woodland Shade'
description: 'Siting Galium odoratum under deciduous and black-walnut shade, humus soil prep, spring division vs fresh seed propagation, summer moisture care, and active rhizome containment.'
status: draft
sources:
  - id: uw-woodruff
    title: 'UW-Madison Horticulture Extension: Sweet Woodruff, Galium odorata'
    resource: https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/
  - id: ncsu-woodruff
    title: 'NC State Extension Gardener Plant Toolbox: Galium odoratum'
    resource: https://plants.ces.ncsu.edu/plants/galium-odoratum/
  - id: cornell-woodruff
    title: 'Cornell Home Gardening Growing Guide: Sweet Woodruff (Galium odoratum)'
    resource: https://gardening.cornell.edu/homegardening/scenea6bc.html
  - id: pfaf-woodruff
    title: 'Plants For A Future: Galium odoratum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum
  - id: uw-lawn-groundcovers
    title: 'UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers'
    resource: https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sweet-woodruff.md
  claims:
    - id: shade-and-walnut-juglone-siting
      kind: recommendation
      statement: 'Plant sweet woodruff in partial to deep shade—even beneath black walnut trees and off high-foot-traffic paths—using moist humus-rich leaf mold, avoiding hot full sun that scorches foliage.'
      evidence:
        - source_id: uw-woodruff
          relation: supports
          locator: Shade preference, juglone tolerance, and full-sun scorch warning
        - source_id: uw-lawn-groundcovers
          relation: supports
          locator: Heavy shade groundcover suitability and poor foot-traffic recovery
    - id: spring-division-spacing-and-fresh-seed
      kind: recommendation
      statement: 'Propagate reliably by dividing creeping rhizomes in early spring spaced about 12 in (1 ft) apart with steady establishment watering, or sow ripe July-August seed immediately outdoors rather than storing dry seed without stratification.'
      quantity:
        property: plant_spacing
        unit: in
        value: 12
      evidence:
        - source_id: cornell-woodruff
          relation: supports
          locator: Spring division (~1 ft spacing) and slow cold-stratified spring seed
        - source_id: pfaf-woodruff
          relation: supports
          locator: Immediate July-Aug ripe seed sowing and spring/autumn division
    - id: spread-containment-not-stem-pulling
      kind: recommendation
      statement: 'Confine spreading patches with tree-ring edging, mowed lawn buffers (rotary mower set high), or thorough fork excavation of intact rhizomes rather than hand-pulling brittle stems that break off underground and resprout; avoid open woodland escapes especially in Oregon.'
      evidence:
        - source_id: uw-woodruff
          relation: supports
          locator: Oregon invasive status and brittle stem snap-off during hand-weeding
        - source_id: ncsu-woodruff
          relation: supports
          locator: Physical bed containment and high rotary mowing for perimeter control
---

# Establish and Contain Sweet Woodruff (*Galium odoratum*)

This guide covers woodland siting, division spacing, drought care, and escape prevention for [sweet woodruff](../crops/sweet-woodruff.md).

## 1. Site selection and humus preparation

<a id="shade-and-walnut-juglone-siting"></a>1. **Shade & microclimate**: Choose dappled woods, north-facing foundation beds, or dense deciduous tree shade away from direct afternoon sun, which crisps delicate whorled leaves.[^uw-woodruff][^ncsu-woodruff] It is one of the few fragrant culinary herbs that thrives in **black walnut (*Juglans*) root zones** despite juglone exudates.[^uw-woodruff] Do not plant across busy walkways because mats bruise under regular trampling (`uw-lawn-groundcovers`).[^uw-lawn-groundcovers]
2. **Moisture-holding leaf mold**: Work `2–3 in` of shredded oak leaves, finished compost, or woodland humus into top `6 in` of soil—clay is fine if beds never sit flood-logged.[^uw-woodruff][^ncsu-woodruff] Note soil-pH tolerance is unusually broad (`pH 4.3–8.3` per Cornell, acidic `<6.0` per NC State, moist calcareous per PFAF), so let compost richness and shade guide siting more than heavy lime or sulfur swings.[^cornell-woodruff][^ncsu-woodruff][^pfaf-woodruff]

## 2. Division spacing and seed propagation

<a id="spring-division-spacing-and-fresh-seed"></a>1. **Spring division (fastest carpet)**: In early spring right as shoots emerge (or early autumn in mild climates), lift chunks of shallow spreading rhizomes and plant **`~12 in` (`1 ft`) apart** at original crown depth, keeping beds evenly moist for the first month.[^cornell-woodruff][^pfaf-woodruff]
2. **Fresh seed**: Collect tiny hooked-bristle ripe seeds in July–August and **sow immediately into a shaded moist nursery tray or cold frame** (`pfaf-woodruff`), as dried stored seed germinates erratically unless given cold-moist stratification (`cornell-woodruff`).[^pfaf-woodruff][^cornell-woodruff]
3. **Drought dormancy note**: Water deeply during dry midsummer spells to stay evergreen; unwatered beds turn tan and go dormant cleanly until cool autumn rains wake fresh crowns.[^uw-woodruff][^cornell-woodruff]

## 3. Proactive spread containment

<a id="spread-containment-not-stem-pulling"></a>1. **Contain before planting**: Because aggressive shallow stolons and sticky burred seeds allow naturalization—and **invasive behavior is documented in Oregon** (`uw-woodruff`)—sink `6–8 in` steel, stone, or concrete mowing strips around dedicated beds or isolate colonies inside mowed turf islands under isolated shade trees.[^uw-woodruff][^ncsu-woodruff]
2. **Do not pull stems off bare soil**: Hand-tugging simply snaps fragile green stems off at soil level, triggering thick regrowth from unbroken orange-white underground rhizomes.[^uw-woodruff] To remove an unwanted section cleanly:
   - Sink a fork beneath the perimeter, loosen the top `4–6 in` of soil completely, and sift out **every whole rhizome cord**, OR
   - Trim runaway lawn borders efficiently using a **rotary lawnmower set high** (`ncsu-woodruff`).[^uw-woodruff][^ncsu-woodruff]

## Sources

[^uw-woodruff]: UW-Madison Horticulture Extension: Sweet Woodruff, *Galium odorata* — <https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/>
[^ncsu-woodruff]: NC State Extension Gardener Plant Toolbox: *Galium odoratum* — <https://plants.ces.ncsu.edu/plants/galium-odoratum/>
[^cornell-woodruff]: Cornell Home Gardening Growing Guide: Sweet Woodruff (*Galium odoratum*) — <https://gardening.cornell.edu/homegardening/scenea6bc.html>
[^pfaf-woodruff]: Plants For A Future: *Galium odoratum* — <https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum>
[^uw-lawn-groundcovers]: UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers — <https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/>
