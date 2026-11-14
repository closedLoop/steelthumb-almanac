---
type: Procedure
title: Harvest and process spelt
description: Mechanical-harvest checks and the dehulling boundary for mature spelt grain.
status: draft
sources:
- id: nsw-spelt2011
  title: Robyn Neeson — Organic spelt production, Primefact 1091, March 2011
  resource: https://archive.dpi.nsw.gov.au/__data/assets/pdf_file/0003/380784/organic-spelt-production.pdf
- id: tudor-spelt-dehuller
  title: Nigel Tudor, Weatherbury Farm — Farmer Built Spelt Dehuller, SARE FNE11-731 final report
  resource: https://projects.sare.org/project-reports/fne11-731/
- id: ogrin-dehull-comparison
  title: Elizabeth Dyck / OGRIN — SARE LNE17-357 final report, dehuller research
  resource: https://projects.sare.org/project-reports/lne17-357/
- id: uvm-spelt2023
  title: Heather Darby, John Bruce and Anna R. Brown — 2023 Spelt Variety Trial, UVM Extension, January
    2024
  resource: https://www.uvm.edu/d10-files/documents/2024-08/2023_Spelt_Variety_Trial_Final.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: shatter
    kind: descriptive
    statement: Harvest delay can increase spelt head-shattering losses.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 6 — Harvesting and storage
  - id: moisture
    kind: recommendation
    statement: The NSW guide favors harvesting at grain moisture of 12% or less.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 6 — Harvesting and storage
    quantity:
      property: harvest_moisture_maximum
      unit: '%'
      value: 12
      basis: Inclusive upper value; source does not specify moisture basis or meter calibration.
  - id: trial
    kind: recommendation
    statement: Make a trial harvest run and check for damaged kernels, grain lost with chaff and heads
      left unthreshed.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 6 — Harvesting and storage, trial-run paragraph
  - id: dehull
    kind: recommendation
    statement: Mechanically dehull hulled spelt shortly before milling.
    applicability:
      conditions: NSW organic field-spelt guidance, Primefact 1091 first edition, March 2011. Cultivar,
        soil and machinery applicability require local assessment; not a protected-system or container
        protocol.
    evidence:
    - source_id: nsw-spelt2011
      relation: supports
      locator: Printed page 6 — Processing and marketing
  - id: dehull-stages
    kind: descriptive
    statement: Tudor distinguishes hull removal, aspiration of empty hulls, and separation of kernels
      still retaining hulls.
    applicability:
      conditions: Nigel Tudor’s farmer-authored SARE FNE11-731 report of a custom small-farm spelt dehuller;
        reported experience, not independent replication or a household manual.
    evidence:
    - source_id: tudor-spelt-dehuller
      relation: supports
      locator: Introduction; Future Recommendations
  - id: separate-hulls
    kind: descriptive
    statement: The report describes sorting by size with a grain cleaner or by density with a gravity
      table, returning incompletely dehulled grain for another pass.
    applicability:
      conditions: Nigel Tudor’s farmer-authored SARE FNE11-731 report of a custom small-farm spelt dehuller;
        reported experience, not independent replication or a household manual.
    evidence:
    - source_id: tudor-spelt-dehuller
      relation: supports
      locator: Introduction — final separation step
  - id: lot-screen
    kind: descriptive
    statement: Tudor changed to an emmer screen for a smaller-grained spelt lot from the drought year
      2012.
    applicability:
      conditions: Nigel Tudor’s farmer-authored SARE FNE11-731 report of a custom small-farm spelt dehuller;
        reported experience, not independent replication or a household manual.
    evidence:
    - source_id: tudor-spelt-dehuller
      relation: supports
      locator: Research results and discussion — second spelt lot
  - id: separation-gap
    kind: descriptive
    statement: The built machine performed dehulling and aspiration; the report retained final separation
      as a subject for further research.
    applicability:
      conditions: Nigel Tudor’s farmer-authored SARE FNE11-731 report of a custom small-farm spelt dehuller;
        reported experience, not independent replication or a household manual.
    evidence:
    - source_id: tudor-spelt-dehuller
      relation: supports
      locator: Future Recommendations
  - id: comparison-subsample
    kind: descriptive
    statement: The comparison hand-sorted a 100 g output subsample into empty hulls, undehulled, dehulled
      and cracked fractions.
    applicability:
      conditions: SARE LNE17-357 Oberkulmer winter-spelt equipment comparison; same cultivar, production
        year and farm source, four samples per machine. Results precede final separation unless stated
        otherwise.
    evidence:
    - source_id: ogrin-dehull-comparison
      relation: supports
      locator: Research — Materials and methods
    quantity:
      property: output_subsample_mass
      unit: g
      value: 100
      basis: Subsample from each machine output, not total batch size.
  - id: comparison-efficiency
    kind: descriptive
    statement: Dehulling efficiency counted whole and broken dehulled kernels relative to sample mass
      after excluding empty hulls.
    applicability:
      conditions: SARE LNE17-357 Oberkulmer winter-spelt equipment comparison; same cultivar, production
        year and farm source, four samples per machine. Results precede final separation unless stated
        otherwise.
    evidence:
    - source_id: ogrin-dehull-comparison
      relation: supports
      locator: Research — Materials and methods
  - id: comparison-tudor-codema
    kind: descriptive
    statement: Table 2 reports 94% dehulled grain for Tudor and 86% for Codema; their different Tukey
      letters indicate a significant difference in this trial.
    applicability:
      conditions: SARE LNE17-357 Oberkulmer winter-spelt equipment comparison; same cultivar, production
        year and farm source, four samples per machine. Results precede final separation unless stated
        otherwise.
    evidence:
    - source_id: ogrin-dehull-comparison
      relation: supports
      locator: Research — Table 2, percent grain dehulled; table footnote
    quantity:
      property: dehulling_efficiency
      unit: '%'
      value: 94
      basis: Tudor mean for Oberkulmer; includes broken dehulled kernels, excludes empty hulls from denominator.
        Codema comparator 86%.
  - id: comparison-throughput
    kind: descriptive
    statement: The researchers identified uncertain discharge timing and said Tudor and Beiler throughput
      estimates needed verification against operator experience.
    applicability:
      conditions: SARE LNE17-357 Oberkulmer winter-spelt equipment comparison; same cultivar, production
        year and farm source, four samples per machine. Results precede final separation unless stated
        otherwise.
    evidence:
    - source_id: ogrin-dehull-comparison
      relation: supports
      locator: Research results and discussion — throughput paragraphs
  - id: vermont-processing
    kind: descriptive
    statement: UVM harvested with an Almaco SPC50 plot combine, dehulled grain with a Trumpet Abrasion
      Dehuller, and measured test weight after dehulling.
    applicability:
      conditions: UVM winter-spelt variety trial at Borderview Research Farm, Alburgh, Vermont, planted
        September 17, 2022; eleven varieties in four replicated blocks. Fixed methods, not seeding-rate
        optimization.
    evidence:
    - source_id: uvm-spelt2023
      relation: supports
      locator: PDF page 3 — harvest and grain-quality methods
  relations:
  - predicate: applies_to
    target: /crops/spelt.md
---

# Harvest and process spelt

## Purpose and prerequisites

Collect mature grain for subsequent food processing. Arrange an experienced operator, a spelt-appropriate moisture measurement, machinery instructions and a compatible dehulling service or machine. Home hand-cutting and hand-dehulling are not established by this collection.

## Harvest and check

<a id="shatter"></a>
Harvest delay can increase spelt head-shattering losses.[^nsw-spelt2011]

<a id="moisture"></a>
The NSW guide favors harvesting at grain moisture of 12% or less.[^nsw-spelt2011]

<a id="trial"></a>
Make a trial harvest run and check for damaged kernels, grain lost with chaff and heads left unthreshed.[^nsw-spelt2011]

<a id="dehull"></a>
Mechanically dehull hulled spelt shortly before milling.[^nsw-spelt2011]

Editorial workflow: inspect the collected sample and machine discharge during the trial run; adjust using the operator’s instructions before continuing. Keep suspect, damaged or visibly contaminated material separate for assessment. Clean-looking grain is not a complete food-quality test. Record moisture method, cultivar, weather and settings without inventing an acceptable loss percentage.

## Small-farm dehulling evidence

<a id="dehull-stages"></a>
Tudor distinguishes hull removal, aspiration of empty hulls, and separation of kernels still retaining hulls.[^tudor-spelt-dehuller]

<a id="separate-hulls"></a>
The report describes sorting by size with a grain cleaner or by density with a gravity table, returning incompletely dehulled grain for another pass.[^tudor-spelt-dehuller]

<a id="lot-screen"></a>
Tudor changed to an emmer screen for a smaller-grained spelt lot from the drought year 2012.[^tudor-spelt-dehuller]

<a id="separation-gap"></a>
The built machine performed dehulling and aspiration; the report retained final separation as a subject for further research.[^tudor-spelt-dehuller]

Before selecting a machine or service, ask how each stage is handled and how the actual seed lot will be trialed. As an editorial acceptance workflow, keep fully dehulled kernels, partly hulled kernels and broken material distinguishable during a trial; inspect all output streams before increasing batch size. Record hull retention, damage and losses separately rather than using one throughput figure as a quality measure.

These descriptions identify operations and a reported adjustment, not universal settings or a fabrication specification. Obtain the actual operator instructions and a suitable cleaning/food-quality endpoint. The published experiment does not establish that its equipment is practical for a few garden plants. No household hand-dehulling method is claimed.

## Comparative trial and evaluation limits

<a id="comparison-subsample"></a>
The comparison hand-sorted a 100 g output subsample into empty hulls, undehulled, dehulled and cracked fractions.[^ogrin-dehull-comparison]

<a id="comparison-efficiency"></a>
Dehulling efficiency counted whole and broken dehulled kernels relative to sample mass after excluding empty hulls.[^ogrin-dehull-comparison]

<a id="comparison-tudor-codema"></a>
Table 2 reports 94% dehulled grain for Tudor and 86% for Codema; their different Tukey letters indicate a significant difference in this trial.[^ogrin-dehull-comparison]

<a id="comparison-throughput"></a>
The researchers identified uncertain discharge timing and said Tudor and Beiler throughput estimates needed verification against operator experience.[^ogrin-dehull-comparison]

Use separate measures for hull removal, retained whole kernels and processing rate when reviewing a trial. A high dehulling percentage can include broken kernels and is not the mass yield of intact food grain. Compare equivalent stages: a dehuller outlet is different from a complete system after sorting. These editorial evaluation rules do not supply a universal acceptance threshold.

Machine feed quantities differed, and the source does not establish performance for every cultivar or moisture condition. The table’s Beiler and Trumpet cracking groups overlap, despite stronger wording in the narrative; do not claim that pair differs significantly. Current availability, costs and household-scale feasibility require separate evidence.

## Vermont trial processing context

<a id="vermont-processing"></a>
UVM harvested with an Almaco SPC50 plot combine, dehulled grain with a Trumpet Abrasion Dehuller, and measured test weight after dehulling.[^uvm-spelt2023]

This confirms an equipment sequence used in a regional study; it does not supply machine settings or demonstrate hand-processing feasibility. Keep dehulled test-weight measurements distinct from measurements on hulled grain. No trial yield or food-contaminant threshold is adopted here.

## Follow-up and unresolved work

Confirm the hull-removal endpoint before milling; threshing and dehulling are different decisions. Equipment settings, throughput, cleaning standards and a small-garden dehulling method need further evidence. Storage duration, drying procedure and moisture calibration are also unresolved. Do not turn the harvest moisture reference into a shelf-life guarantee.

[Spelt crop](../crops/spelt.md) · [Establishment](establish-food-spelt.md) · [Sources](../sources/spelt-research.md).


[^nsw-spelt2011]: [Robyn Neeson — Organic spelt production, Primefact 1091, March 2011](https://archive.dpi.nsw.gov.au/__data/assets/pdf_file/0003/380784/organic-spelt-production.pdf).

[^tudor-spelt-dehuller]: [Nigel Tudor, Weatherbury Farm — Farmer Built Spelt Dehuller, SARE FNE11-731 final report](https://projects.sare.org/project-reports/fne11-731/).

[^ogrin-dehull-comparison]: [Elizabeth Dyck / OGRIN — SARE LNE17-357 final report, dehuller research](https://projects.sare.org/project-reports/lne17-357/).

[^uvm-spelt2023]: [Heather Darby, John Bruce and Anna R. Brown — 2023 Spelt Variety Trial, UVM Extension, January 2024](https://www.uvm.edu/d10-files/documents/2024-08/2023_Spelt_Variety_Trial_Final.pdf).
