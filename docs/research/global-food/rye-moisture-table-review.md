---
title: Rye 919 conversion-table review
description: Recovered original table, synthetic lookup and thermometer setup additions.
---

# Rye moisture-table review

Reviewer: Codex, 2026-12-31; working tree based on `01a9c2f`. Previous turn made progress with teff cooking guidance. This addition resolves the previously inaccessible rye conversion table and adds two temperature-measurement details. Two new concepts, five new claims. No grain sample, instrument verification, storage success or regional crop trial was supplied or invented.

## Original evidence

CGC live conversion catalog, rye row: read crop, sample mass, revision and PDF link. Original rye PDF downloaded directly from publisher after web-reader failure. Both pages rendered and visually inspected: grain/model/sample header, temperature columns, dial-reading rows, page continuation, table revision and calibration footer. Page 1 row 40.0, column 20°C gives 13.4; first/last rows on pages 1/2 define the printed dial range. No complete table transcription or calibration formula is distributed. Inspected PDF SHA-256: `93959db8260c6112d262e05c3698864d3a6c2cfeea6da81d5dcc4e7c1a2506ba` (retrieval identity, not proof of calibration accuracy).

CGC original 919 guidelines: read preparation, calibration, grain temperature, meter readings, conversion, maintenance and lightweight sections. Confirmed thermometer bulb placement and stabilization interval, as well as the existing model-specific setup dependency. The page’s temperature typo is resolved by its surrounding explicit range, not a new inferred rule. Calculator endpoint retrieved through direct request, but no calculation response exercised; the worked value is from the PDF. No missing interpolation rule, lightweight-rye correction or oven protocol is reconstructed.

## Scope and rubric

For MeasurementMethod, usefulness dimensions mean: property and prerequisite clarity; measurement-to-result workflow; handling suspect/out-of-range results; explicit applicability and uncertainty. These role-specific meanings follow the existing ontology distinction between a method and a measured value.

Order: identity, source fitness, fidelity, conflicts; summary, task, troubleshooting, gaps; structure, navigation.

| Entity | Ratings | Weighted groups / total |
| --- | --- | --- |
| [Rye lookup MeasurementMethod](../../../skills/steelthumb-almanac/references/methods/read-rye-919-table.md) | 3/3/4/4/3/3/3/4/4/4 | 35 research + 31.25 usefulness + 20 OKF = 86.25 |
| [Table Source](../../../skills/steelthumb-almanac/references/sources/rye-moisture-table.md) | 3/3/4/4/3/3/3/4/4/4 | 35 + 31.25 + 20 = 86.25 |
| Existing harvest Procedure, added temperature details and model-specific dependency | NR/3/4/4/NR/NR/NR/4/4/4 | Partial review; no normalized total |
| Existing crop and source navigation | NR/NR/NR/NR/NR/NR/NR/NR/4/4 | No normalized total |

Deductions: no instrument/lot validation, no non-grid conversion demonstrated, no rye-specific lightweight correction and no full sampling design. Task resolves exact printed-entry lookup and refers non-grid cases to an official route; it does not claim universal measurement coverage. Troubleshooting checks setup and retains failed/disagreeing readings before referral. Next evidence: official calculator behavior for non-grid inputs and reference-service comparison for the actual equipment, followed by local sampling and drying/storage methods. New concepts are usable scoped drafts, with no known release blocker after checks; earlier harvest, food-quality and agronomic assertions remain outside this review.

## Reader task walk

Confirm known rye, actual meter/model, correct sample preparation and table revision. Follow the existing calibration and sampling prerequisites. Measure grain temperature with the bulb away from container walls and allow the stated thermometer stabilization. Take repeated readings, preserve all kernels and average dial divisions. Select the matching row and temperature column and record percentage with both inputs. Check questionable alignment/setup before remeasurement; use a technician or official method where the table does not directly apply.

The synthetic arithmetic uses three invented teaching inputs clearly labeled as such; none enters field-evidence counts. The illustrative percentage is not storage permission, ergot clearance or proof of instrument accuracy. Oven-calibration footer is not a drying recipe. Nordic/Eastern European cultivar adaptation, local care, drying/storage, food use and protected systems remain open in the global target list.

## Checks

Passed: inventory integrity (514 candidates, 502 linked profiles, 22 system queues); regenerated index (2,880 concepts); canonical and standalone copied-bundle checks (2,881 documents, 9,426 claims, 17,940 local references each); five new claim/body matches, three quantity records, synthetic mean arithmetic and seven contributor local links; `git diff --check`. Manual fidelity review covered all five new claims, the selected cell and table endpoints, and model-specific setup dependencies. Administrative counts do not establish global completeness. No full OKF-spec conformance, universal calibration audit or field validation asserted.
