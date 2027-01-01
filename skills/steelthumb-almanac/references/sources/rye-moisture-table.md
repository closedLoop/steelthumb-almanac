---
type: Source
title: Rye moisture conversion evidence
description: Inspection of CGC rye table 6 and retained model, sample, conversion and storage boundaries.
status: draft
sources:
- id: cgc-rye-table6
  title: Canadian Grain Commission — Rye conversion table for model 919/3.5, table 6, July 2022,
    two pages
  resource: https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/pdf/rye.pdf
- id: cgc-919-method
  title: Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent; inspected 31
    December 2026
  resource: https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true
- id: cgc-919-tables
  title: Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent; inspected
    31 December 2026
  resource: https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# Rye moisture conversion evidence

Inspected original CGC sources on 2026-12-31. The live catalog’s rye row and the two-page rye PDF agree on table 6, July 2022 and the required sample mass. The web reader could not open the PDF, but direct publisher retrieval succeeded. Both pages were rendered and visually inspected: title/model, grain, sample mass, row endpoints, temperature headers, revision/footer and the worked-example cell. The [lookup method](../methods/read-rye-919-table.md) uses a small factual example, not a redistributed table or calibration implementation.[^cgc-rye-table6][^cgc-919-tables]

CGC’s original 919 guidelines, preparation, calibration, grain-temperature measurement, repeated readings, conversion, maintenance and lightweight-sample sections were read. The added thermometer placement and stabilization details belong to that instrument procedure. The page has a typographical “from 11°C or 30°C” phrase, but its preparation and out-of-range instructions consistently describe the interval. No new interpretation of that wording is required.[^cgc-919-method]

The table’s oven-calibration footer describes reference calibration, not grain-drying or food processing. It does not contain all laboratory steps. No oven procedure, table formula, whole-table transcription or claim of reference-method conformance is authored. The official calculator page was retrieved directly but no calculated result was tested; the example comes from the visually inspected PDF cell.

## What this resolves

The previously inaccessible table is now inspected. The reader can navigate from [rye setup](../procedures/harvest-and-assess-rye-grain.md#meter-mass) to a direct row/column lookup and preserve the distinction between raw dial divisions and moisture percentage. Synthetic readings are clearly labeled and are not a FieldReport or a claimed verification of an instrument.

## Remaining decisions

Non-grid inputs require an official conversion route; this addition does not invent interpolation, extrapolation or a rye lightweight correction. Sampling across a lot, instrument condition, comparison with a reference service, moisture basis for a separate storage target, drying practice, storage duration and food-quality assessment remain distinct. A single illustrative value cannot certify a household crop. No Nordic or Eastern European cultivar calibration trial is established by the Canadian table.

Earlier [rye source history](rye-research.md) remains available; its other agronomic and storage claims were not re-reviewed. Source artifacts retain their rights. Original paraphrases and one factual lookup are used with attribution; no page images are included in the bundle.


[^cgc-rye-table6]: [Canadian Grain Commission — Rye conversion table for model 919/3.5, table 6, July 2022, two pages](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/pdf/rye.pdf).

[^cgc-919-method]: [Canadian Grain Commission — Guidelines for model 919/3.5 inch or equivalent; inspected 31 December 2026](https://www.grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-determination-guidelines.html?wbdisable=true).

[^cgc-919-tables]: [Canadian Grain Commission — Conversion tables for model 919/3.5 inch or equivalent; inspected 31 December 2026](https://grainscanada.gc.ca/en/grain-quality/grain-grading/grading-factors/moisture-content/moisture-meter-conversion-tables.html).
