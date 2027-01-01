---
type: Guide
title: Lemon aspen postharvest evidence
description: Two historical sources assign a similar interval to different cold-handling
  operations.
status: draft
sources:
- id: csiro-aspen-quality2007
  title: CSIRO and RIRDC — Lemon aspen, white aspen, Native food produce quality information
    sheet No. 7, September 2007 v1
  resource: https://www.ausbushfoods.com/bushfoodsonline/reports/Fact%20Sheets/CSIROLemon_aspen.pdf
- id: rirdc-lemon-aspen14116
  title: RIRDC — Focus on Lemon Aspen, publication 14/116, three-page mirror
  resource: https://irp-cdn.multiscreensite.com/4c3353cf/files/uploaded/LemonAspen.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: freeze-window
    kind: descriptive
    statement: The 2007 sheet calls for freezing within 12–24 hours of harvest.
    applicability:
      conditions: Historical lemon/white-aspen quality guidance; not a validated home
        safety limit.
    evidence:
    - source_id: csiro-aspen-quality2007
      relation: supports
      locator: Postharvest handling, first bullet
    quantity:
      property: reported_harvest_to_freezing_interval
      unit: hour
      min: 12
      max: 24
      basis: Time from harvest to freezing; source wording is within 12–24 hours,
        not an instruction to wait.
  - id: refrigerate-window
    kind: descriptive
    statement: Publication 14/116 instead places refrigeration within 12–24 hours
      after picking.
    applicability:
      conditions: Historical lemon-aspen industry overview; different operation from
        freezing.
    evidence:
    - source_id: rirdc-lemon-aspen14116
      relation: supports
      locator: Page 2, Storage
    quantity:
      property: reported_harvest_to_refrigeration_interval
      unit: hour
      min: 12
      max: 24
      basis: Time after picking to refrigeration; not a freezing deadline or room-temperature
        allowance.
---

# Lemon aspen postharvest evidence

Read before planning the [lemon-aspen harvest](../procedures/harvest-lemon-aspen.md). This guide compares historical instructions; it does not validate a storage procedure.

<a id="freeze-window"></a>The 2007 quality sheet assigns **12–24 hours after harvest to freezing**.[^csiro-aspen-quality2007] <a id="refrigerate-window"></a>The later industry overview assigns **12–24 hours after picking to refrigeration**.[^rirdc-lemon-aspen14116] The sheet also calls for prompt refrigeration.[^csiro-aspen-quality2007] These statements concern different operations. Do not merge them, interpret them as permission to hold fruit warm, or assume the later wording proves the earlier instruction obsolete.

## Resolve the route before collecting a large crop

Ask an applicable food-handling authority or qualified processor for a protocol covering initial fruit condition, cleaning, packaging, cooling rate, temperatures, freezing and thawing. Identify whether the product is whole fruit, juice or puree. Confirm the species and intended use. These are missing inputs, not settings supplied by this guide.

Record actual harvest and cold-storage times and measured temperatures if carrying out a supported protocol. If the cold chain is uncertain, seek an assessment instead of treating appearance or retained flavour as proof of safety. No shelf-life claim is adopted here. The source sheet is a produce-quality document, and its visual check does not validate microbiological safety.

[Source inspection and next evidence](../sources/lemon-aspen-research.md). No field attempt or outcome is asserted.

[^csiro-aspen-quality2007]: [CSIRO and RIRDC — Lemon aspen, white aspen, Native food produce quality information sheet No. 7, September 2007 v1](https://www.ausbushfoods.com/bushfoodsonline/reports/Fact%20Sheets/CSIROLemon_aspen.pdf).
[^rirdc-lemon-aspen14116]: [RIRDC — Focus on Lemon Aspen, publication 14/116, three-page mirror](https://irp-cdn.multiscreensite.com/4c3353cf/files/uploaded/LemonAspen.pdf).
