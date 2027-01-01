---
type: Procedure
title: Harvest and assess rye grain
description: Irish mechanical-harvest considerations and inspection, with unresolved home processing and
  storage.
status: draft
sources:
- id: teagasc-rye2026
  title: Richie Hackett — Teagasc Rye Growers Guide, January 2026
  resource: https://teagasc.ie/wp-content/uploads/uploads/media/website/publications/2026/Teagasc-Rye-Growers-Guide.pdf
- id: johnny-winter-rye
  title: 'Johnny’s Selected Seeds — Winter Grains: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/winter-grains-key-growing-information.html
- id: uaf-grains2010
  title: Bob Van Veldhuizen — Growing Small Grains in Your Garden, AFES Circular 135, February 2010
  resource: https://www.uaf.edu/afes/publications/database/circulars/files/pdfs/C135.pdf
- id: mb-rye
  title: 'Manitoba Agriculture — Rye: Production and Management'
  resource: https://www.gov.mb.ca/agriculture/crops/crop-management/rye.html
- id: cgc-moisture
  title: Canadian Grain Commission — Moisture content for Canadian grains
  resource: https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/
- id: cgc-919-tables
  title: Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent
  resource: https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html
- id: cgc-919-method
  title: Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent
  resource: https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: green-stems
    kind: descriptive
    statement: Rye stems may remain green when grain moisture is suitable for harvest.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 28 — Grain Harvest
  - id: combine-weather
    kind: recommendation
    statement: Teagasc favors a bright, sunny day for combining rye to improve crop flow through the machine.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 29 — Grain Harvest
  - id: ergot
    kind: descriptive
    statement: Ergot can replace a rye grain with a black fungal body that may remain in the combined
      sample.
    applicability:
      conditions: Irish hybrid winter rye for grain, Teagasc January 2026; not spring rye, population
        varieties or cover-crop termination.
    evidence:
    - source_id: teagasc-rye2026
      relation: supports
      locator: Printed page 24 — Ergot
  - id: supplier-cut
    kind: recommendation
    statement: For edible grain, Johnny’s directs cutting and bundling after seed maturity when rye heads
      are fully dried.
    applicability:
      conditions: Johnny’s winter rye guidance for Secale cereale; cultivar and publication date unspecified.
        Edible-grain endpoint, distinct from green-manure termination.
    evidence:
    - source_id: johnny-winter-rye
      relation: supports
      locator: Harvest
  - id: supplier-separate
    kind: recommendation
    statement: Johnny’s then directs threshing and winnowing the grain.
    applicability:
      conditions: Johnny’s winter rye guidance for Secale cereale; cultivar and publication date unspecified.
        Edible-grain endpoint, distinct from green-manure termination.
    evidence:
    - source_id: johnny-winter-rye
      relation: supports
      locator: Harvest
  - id: home-cut
    kind: recommendation
    statement: The Alaska guide cuts ripe small grains with pruning shears or a hand scythe, about 3–4
      inches above ground.
    applicability:
      conditions: Alaska small-garden grain guidance, AFES Circular 135 (2010), including rye. Shared
        hand-processing method, not a rye cultivar trial or validation in other climates.
    evidence:
    - source_id: uaf-grains2010
      relation: supports
      locator: Printed page 20 — Harvesting, cleaning, drying, and storage, cutting paragraph
    quantity:
      property: cutting_height
      unit: in
      min: 3
      max: 4
      basis: Shared small-grain hand-harvest method; not a universal rye stubble target.
  - id: home-carry
    kind: recommendation
    statement: Carry cut heads under cover in paper or cloth sacks, or a cart; the guide excludes plastic
      harvest sacks.
    applicability:
      conditions: Alaska small-garden grain guidance, AFES Circular 135 (2010), including rye. Shared
        hand-processing method, not a rye cultivar trial or validation in other climates.
    evidence:
    - source_id: uaf-grains2010
      relation: supports
      locator: Printed page 20 — cutting and transport paragraph
  - id: home-thresh
    kind: recommendation
    statement: Thresh heads inside cloth sacks on a dry hard surface by walking over them; check stems
      periodically and remove those already threshed.
    applicability:
      conditions: Alaska small-garden grain guidance, AFES Circular 135 (2010), including rye. Shared
        hand-processing method, not a rye cultivar trial or validation in other climates.
    evidence:
    - source_id: uaf-grains2010
      relation: supports
      locator: Printed page 20 — sack threshing paragraph
  - id: home-clean
    kind: recommendation
    statement: Shake grain through stacked scalping and sifting screens, then pour it past a low-speed
      household fan into a receiving pan, adjusting airflow to the sample.
    applicability:
      conditions: Alaska small-garden grain guidance, AFES Circular 135 (2010), including rye. Shared
        hand-processing method, not a rye cultivar trial or validation in other climates.
    evidence:
    - source_id: uaf-grains2010
      relation: supports
      locator: Printed pages 20–21 — seed cleaning and hand-screen alternative
  - id: shatter
    kind: descriptive
    statement: The Alaska guide identifies rye head shattering as a harvest-loss and subsequent volunteer-plant
      risk.
    applicability:
      conditions: Alaska small-garden grain guidance, AFES Circular 135 (2010), including rye. Shared
        hand-processing method, not a rye cultivar trial or validation in other climates.
    evidence:
    - source_id: uaf-grains2010
      relation: supports
      locator: Printed page 11 — Rye
  - id: mb-storage
    kind: descriptive
    statement: Manitoba describes rye as generally stored below 13.5% moisture.
    applicability:
      conditions: Manitoba rye production guidance, undated page inspected 2026-09-28; storage duration,
        container, moisture basis and measurement method unspecified.
    evidence:
    - source_id: mb-rye
      relation: supports
      locator: Harvesting — Combining
    quantity:
      property: storage_moisture_threshold
      unit: '%'
      value: 13.5
      basis: Strictly below this value; not inclusive. Source leaves moisture basis and storage duration
        unspecified.
  - id: moisture-sample
    kind: recommendation
    statement: For meter testing, the Canadian Grain Commission calls for a representative sample free
      of dockage and at a temperature appropriate to the instrument.
    applicability:
      conditions: Canadian Grain Commission on-farm grain moisture-testing guidance, inspected 2026-09-28;
        use the calibration and instructions for the actual grain and meter.
    evidence:
    - source_id: cgc-moisture
      relation: supports
      locator: FAQ 6 — sample preparation
  - id: moisture-equilibrate
    kind: recommendation
    statement: After artificial drying, the Commission recommends waiting one day before testing so moisture
      can become more evenly distributed between kernels.
    applicability:
      conditions: Canadian Grain Commission on-farm grain moisture-testing guidance, inspected 2026-09-28;
        use the calibration and instructions for the actual grain and meter.
    evidence:
    - source_id: cgc-moisture
      relation: supports
      locator: FAQ 6 — sample preparation
    quantity:
      property: post_drying_wait
      unit: day
      value: 1
      basis: Sample preparation before moisture testing, not a grain-storage interval.
  - id: moisture-repeat
    kind: recommendation
    statement: Take three readings per sample and average them, following the meter’s calibration, maintenance
      and operating instructions.
    applicability:
      conditions: Canadian Grain Commission on-farm grain moisture-testing guidance, inspected 2026-09-28;
        use the calibration and instructions for the actual grain and meter.
    evidence:
    - source_id: cgc-moisture
      relation: supports
      locator: FAQ 6 — instrument maintenance and final paragraph
    quantity:
      property: moisture_readings
      unit: reading
      value: 3
      basis: Replicate readings of a sample; not three separate locations in a grain lot.
  - id: meter-mass
    kind: recommendation
    statement: The Commission’s catalog specifies a 250 g rye sample and lists conversion table 6, dated
      July 2022.
    applicability:
      conditions: Rye samples tested with a model 919/3.5-inch or equivalent moisture meter under Canadian
        Grain Commission guidance inspected 2026-09-28; not UGMA or arbitrary handheld meters.
    evidence:
    - source_id: cgc-919-tables
      relation: supports
      locator: Conversion tables — Rye row
    quantity:
      property: meter_sample_mass
      unit: g
      value: 250
      basis: Clean rye sample for the listed 919/3.5-inch conversion table.
  - id: meter-temperature
    kind: recommendation
    statement: Test samples between 11°C and 30°C; hold out-of-range samples airtight until they enter
      this range.
    applicability:
      conditions: Rye samples tested with a model 919/3.5-inch or equivalent moisture meter under Canadian
        Grain Commission guidance inspected 2026-09-28; not UGMA or arbitrary handheld meters.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Steps 1 and 3
    quantity:
      property: sample_temperature
      unit: °C
      min: 11
      max: 30
      basis: Sample temperature for CGC 919/3.5-inch calibrations.
  - id: meter-calibrate
    kind: recommendation
    statement: 'For intermittent testing, calibrate before each sample: switch on, select CAL, set the
      large dial to 53 and adjust the small knob to minimize needle deflection.'
    applicability:
      conditions: Rye samples tested with a model 919/3.5-inch or equivalent moisture meter under Canadian
        Grain Commission guidance inspected 2026-09-28; not UGMA or arbitrary handheld meters.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Step 2
  - id: meter-reading
    kind: recommendation
    statement: Select OP, release the weighed sample from the dump cylinder into the cell, remove the
      cylinder and adjust the large dial to minimum needle deflection; record to the nearest half division.
    applicability:
      conditions: Rye samples tested with a model 919/3.5-inch or equivalent moisture meter under Canadian
        Grain Commission guidance inspected 2026-09-28; not UGMA or arbitrary handheld meters.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Step 4
  - id: meter-conversion
    kind: recommendation
    statement: Return all kernels for repeat readings, then convert the mean dial reading and sample temperature
      using the grain-specific table or calculator.
    applicability:
      conditions: Rye samples tested with a model 919/3.5-inch or equivalent moisture meter under Canadian
        Grain Commission guidance inspected 2026-09-28; not UGMA or arbitrary handheld meters.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Steps 4–5
  - id: thermometer-position
    kind: recommendation
    statement: Place the thermometer in the weighed, cleaned grain in the warm-up container or dump cylinder,
      keeping its bulb off the container walls.
    applicability:
      conditions: CGC model 919/3.5-inch or equivalent procedure, inspected 31 December 2026; grain sample
        temperature, not room air temperature.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Step 3, first three bullets
  - id: thermometer-stabilize
    kind: recommendation
    statement: Allow 1–3 minutes for the thermometer to stabilize before recording grain temperature.
    applicability:
      conditions: CGC model 919/3.5-inch or equivalent procedure, inspected 31 December 2026; grain sample
        temperature, not room air temperature.
    evidence:
    - source_id: cgc-919-method
      relation: supports
      locator: Step 3, thermometer stabilization and recording bullets
    quantity:
      property: thermometer_stabilization_time
      unit: min
      min: 1
      max: 3
      basis: In-grain thermometer stabilization, not bulk-sample equilibration time.
  relations:
  - predicate: applies_to
    target: /crops/rye.md
---

# Harvest and assess rye grain

## Purpose and prerequisites

Collect mature rye grain and assess the batch before food processing. Arrange an experienced operator, equipment instructions and a rye-appropriate grain-moisture method. Obtain locally supported maturity and storage targets; the Manitoba storage reference below is conditional and does not specify duration. This initial method concerns combining, not wholecrop silage or green-manure cutting.

## Harvest and inspect

<a id="green-stems"></a>
Rye stems may remain green when grain moisture is suitable for harvest.[^teagasc-rye2026]

<a id="combine-weather"></a>
Teagasc favors a bright, sunny day for combining rye to improve crop flow through the machine.[^teagasc-rye2026]

<a id="ergot"></a>
Ergot can replace a rye grain with a black fungal body that may remain in the combined sample.[^teagasc-rye2026]

Editorial workflow: inspect representative heads and the collected sample for unusual dark bodies and kernel damage. Keep a suspect batch separate and seek crop-disease identification and food-quality assessment before using it. An apparently clean sample or removal of visible bodies is not evidence of food acceptance. No legal limit, toxin assay or home detoxification method is supplied here.

Do not use stem greenness alone to delay or authorize harvest. Measure grain condition and use operator guidance. Record cultivar, weather, moisture method/readings and harvest settings. If crop flow is poor, pause for operator adjustment; the source does not establish a universal cylinder speed or concave clearance.

## Supplier cut-and-bundle branch

<a id="supplier-cut"></a>
For edible grain, Johnny’s directs cutting and bundling after seed maturity when rye heads are fully dried.[^johnny-winter-rye]

<a id="supplier-separate"></a>
Johnny’s then directs threshing and winnowing the grain.[^johnny-winter-rye]

The source calls its dried-head cue “hard dough”; this wording is retained as an ambiguity rather than converted into a moisture threshold or standardized growth stage. Assess actual grain condition and obtain cultivar-specific maturity guidance. The supplier lists operations but not the cutting tool, hand-threshing technique, fan settings or cleanup standard. This is therefore a supported sequence, not yet a complete home-processing method.

Keep this branch separate from the Irish combining route. Its instruction to store grain does not supply a moisture target or storage method; grain-quality and drying decisions below still apply.

## Alaska hand-processing branch

<a id="home-cut"></a>
The Alaska guide cuts ripe small grains with pruning shears or a hand scythe, about 3–4 inches above ground.[^uaf-grains2010]

<a id="home-carry"></a>
Carry cut heads under cover in paper or cloth sacks, or a cart; the guide excludes plastic harvest sacks.[^uaf-grains2010]

<a id="home-thresh"></a>
Thresh heads inside cloth sacks on a dry hard surface by walking over them; check stems periodically and remove those already threshed.[^uaf-grains2010]

<a id="home-clean"></a>
Shake grain through stacked scalping and sifting screens, then pour it past a low-speed household fan into a receiving pan, adjusting airflow to the sample.[^uaf-grains2010]

<a id="shatter"></a>
The Alaska guide identifies rye head shattering as a harvest-loss and subsequent volunteer-plant risk.[^uaf-grains2010]

Use clean equipment suitable for collecting food grain. These are the source’s shared small-grain operations, applied within its stated rye scope; they are not a tested Irish-hybrid protocol. Confirm ripeness and drying arrangements before cutting. Check the retained grain and rejected material during cleaning to identify damage or grain loss; this editorial check does not establish food-grade acceptance.

The source’s moisture-estimation method is withheld because its weighing instructions appear to include the pan in the denominator. Use the meter-preparation guidance below with an actual rye calibration. A physical cutting/threshing/cleaning sequence is now available, but a full drying and storage method remains unresolved.

## Moisture assessment before storage

<a id="mb-storage"></a>
Manitoba describes rye as generally stored below 13.5% moisture.[^mb-rye]

<a id="moisture-sample"></a>
For meter testing, the Canadian Grain Commission calls for a representative sample free of dockage and at a temperature appropriate to the instrument.[^cgc-moisture]

<a id="moisture-equilibrate"></a>
After artificial drying, the Commission recommends waiting one day before testing so moisture can become more evenly distributed between kernels.[^cgc-moisture]

<a id="moisture-repeat"></a>
Take three readings per sample and average them, following the meter’s calibration, maintenance and operating instructions.[^cgc-moisture]

Record the meter model, rye calibration, sample preparation, temperature, individual readings and average. This editorial record supports later comparison; it does not turn one sample into proof that the entire batch is dry. Obtain the instrument’s complete method or a grain-testing service before relying on a reading.

Manitoba’s combining paragraph also describes harvesting at 14% without drying, but does not explain the transition to its lower storage level. Do not use the harvest statement as permission to seal a batch at that moisture. Storage time, temperature management, container choice and a drying operation still need a complete local method. Moisture alone does not resolve the ergot/food-quality assessment above.

## Model-specific meter setup

<a id="meter-mass"></a>
The Commission’s catalog specifies a 250 g rye sample and lists conversion table 6, dated July 2022.[^cgc-919-tables]

<a id="meter-temperature"></a>
Test samples between 11°C and 30°C; hold out-of-range samples airtight until they enter this range.[^cgc-919-method]

<a id="meter-calibrate"></a>
For intermittent testing, calibrate before each sample: switch on, select CAL, set the large dial to 53 and adjust the small knob to minimize needle deflection.[^cgc-919-method]

<a id="thermometer-position"></a>
Place the thermometer in the weighed, cleaned grain in the warm-up container or dump cylinder, keeping its bulb off the container walls.[^cgc-919-method]

<a id="thermometer-stabilize"></a>
Allow 1–3 minutes for the thermometer to stabilize before recording grain temperature.[^cgc-919-method]

<a id="meter-reading"></a>
Select OP, release the weighed sample from the dump cylinder into the cell, remove the cylinder and adjust the large dial to minimum needle deflection; record to the nearest half division.[^cgc-919-method]

<a id="meter-conversion"></a>
Return all kernels for repeat readings, then convert the mean dial reading and sample temperature using the grain-specific table or calculator.[^cgc-919-method]

Use the [complete Commission instructions](https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true) alongside the actual instrument manual, including scale/thermometer checks and maintenance. The [three-reading requirement](#moisture-repeat) applies; a dial reading is not itself percentage moisture.

The original rye table has now been inspected. Use the [table-reading method and synthetic example](../methods/read-rye-919-table.md) after this setup; it explains the row/temperature-column intersection and preserves the raw inputs. Do not extrapolate beyond the table or substitute wheat corrections for unusual rye samples. Refer out-of-range or questionable samples to a grain laboratory. This branch supplies equipment setup, not a calibrated instrument, a storage guarantee or an oven reference method.

## Follow-up and gaps

The Alaska branch adds hand tools, sack threshing and screen/fan cleaning; transfer to a named local cultivar and measured drying still need assessment. Drying, storage calibration, shelf life, milling and baking are separate open tasks. The guide has differing early/mid versus mid/late August maturity summaries; this procedure uses measured grain readiness rather than choosing one calendar phrase.

[Rye crop](../crops/rye.md) · [Establishment](sow-and-maintain-grain-rye.md) · [Sources](../sources/rye-research.md).


[^teagasc-rye2026]: [Richie Hackett — Teagasc Rye Growers Guide, January 2026](https://teagasc.ie/wp-content/uploads/uploads/media/website/publications/2026/Teagasc-Rye-Growers-Guide.pdf).

[^johnny-winter-rye]: [Johnny’s Selected Seeds — Winter Grains: Key Growing Information](https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/winter-grains-key-growing-information.html).

[^uaf-grains2010]: [Bob Van Veldhuizen — Growing Small Grains in Your Garden, AFES Circular 135, February 2010](https://www.uaf.edu/afes/publications/database/circulars/files/pdfs/C135.pdf).

[^mb-rye]: [Manitoba Agriculture — Rye: Production and Management](https://www.gov.mb.ca/agriculture/crops/crop-management/rye.html).

[^cgc-moisture]: [Canadian Grain Commission — Moisture content for Canadian grains](https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/).

[^cgc-919-tables]: [Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html).

[^cgc-919-method]: [Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent](https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true).
