---
type: Cultivar
title: Ajwain Ajmer 93 (AA-93)
description: Early-maturing selection with conflicting institutional duration reports.
status: draft
sources:
- id: icar-ajwain2016
  title: DARE/ICAR Annual Report 2015–16 — Crop improvement, Spices, p. 41
  resource: https://www.icar.org.in/sites/default/files/2022-05/crop-improvement-AR-2015-16.pdf
- id: icar-ajwain2020
  title: ICAR — State Level Virtual Workshop on Ajwain Production Technology organized, 17 August 2020,
    Maharashtra
  resource: https://www.icar.gov.in/en/node/2939
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: The DARE/ICAR 2015–16 annual report identifies Ajmer Ajwain 93 (AA-93) as an early-maturing
      cultivar released for cultivation in Rajasthan.
    applicability:
      conditions: Historical release report; not evidence of present seed availability or worldwide adaptation.
    evidence:
    - source_id: icar-ajwain2016
      relation: supports
      locator: Printed page 41, Spices paragraph
  - id: report-maturity
    kind: descriptive
    statement: The annual report gives AA-93 a maturity duration of 123–125 days.
    applicability:
      conditions: Rajasthan release summary; season, maturity definition and time origin are not specified
        in the paragraph.
    evidence:
    - source_id: icar-ajwain2016
      relation: supports
      locator: Printed page 41, Spices, Ajmer Ajwain 93 description
    quantity:
      property: reported_maturity_duration
      unit: days
      min: 123
      max: 125
      basis: Annual-report description; not a harvest deadline and not explicitly measured from sowing.
  - id: workshop-maturity
    kind: descriptive
    statement: ICAR’s report of the August 2020 Maharashtra workshop attributes a 145-day maturity duration
      for AA-93 to the NRCSS director.
    applicability:
      conditions: Workshop advice report, not a supplied trial dataset; time origin and matched environmental
        conditions unspecified.
    evidence:
    - source_id: icar-ajwain2020
      relation: supports
      locator: Paragraph beginning Dr. Gopal Lal
    quantity:
      property: reported_maturity_duration
      unit: days
      value: 145
      basis: Workshop report; differs from annual-report duration and is not averaged with it.
  relations:
  - predicate: cultivar_of
    target: /crops/ajwain.md
---

# Ajwain Ajmer 93 (AA-93)

<a id="identity"></a>
The DARE/ICAR 2015–16 annual report identifies Ajmer Ajwain 93 (AA-93) as an early-maturing cultivar released for cultivation in Rajasthan.[^icar-ajwain2016]

<a id="report-maturity"></a>
The annual report gives AA-93 a maturity duration of 123–125 days.[^icar-ajwain2016]

<a id="workshop-maturity"></a>
ICAR’s report of the August 2020 Maharashtra workshop attributes a 145-day maturity duration for AA-93 to the NRCSS director.[^icar-ajwain2020]

Belongs to [ajwain](../crops/ajwain.md). Obtain botanically and cultivar-labeled planting seed; preserve supplier, lot, local season and packet instructions. These historical reports do not establish the identity of an unlabeled seed lot.

## Choosing and using the evidence

The two durations cannot be reconciled from the inspected accounts. Different growing conditions are a possible explanation, not an established cause. Neither account supplies enough matched methods to prescribe a universal sow-to-harvest interval. Obtain a regional cultivar trial or current supplier directions specifying sowing date, environment, time origin and maturity criterion before using a duration to decide whether the local season is long enough.

For an established crop, compare actual umbels and fruits with the separately sourced [harvest cue and handling procedure](../procedures/harvest-ajwain.md). That cue has not been validated specifically for AA-93 by these reports. Record sowing, emergence, flowering and observed maturity separately. Flowering does not itself trigger seed-spice harvest.

[General field sowing](../procedures/sow-ajwain-india.md) and [care](../procedures/tend-ajwain-india.md) provide context, not a cultivar-tested package. The [Gujarat Ajwain 3](ajwain-gujarat3.md) seed rate and sowing date do not automatically apply to AA-93. Cultivar-specific sowing, nutrition, irrigation, diagnosis and drying evidence remain incomplete; container and controlled-system routes are unresolved. No numerical yield forecast is supplied.

[Source review](../sources/ajwain-research.md).


[^icar-ajwain2016]: [DARE/ICAR Annual Report 2015–16 — Crop improvement, Spices, p. 41](https://www.icar.org.in/sites/default/files/2022-05/crop-improvement-AR-2015-16.pdf).
[^icar-ajwain2020]: [ICAR — State Level Virtual Workshop on Ajwain Production Technology organized, 17 August 2020, Maharashtra](https://www.icar.gov.in/en/node/2939).
