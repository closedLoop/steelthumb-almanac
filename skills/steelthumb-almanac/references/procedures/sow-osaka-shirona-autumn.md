---
type: Procedure
title: Sow Osaka shirona in an autumn soil bed
description: Kansai home-garden sowing guidance with conditional shade and explicit
  source combination.
status: draft
sources:
- id: hattori-shirona-seasonal
  title: Kazuo and Aiko Hattori — 大阪シロナのお手入れ, Banraisha
  resource: https://www.banraisha.co.jp/saien/part1/yasai/sirona.htm
- id: hattori-shirona
  title: Kazuo and Aiko Hattori — 大阪シロナの栽培, Banraisha
  resource: https://www.banraisha.co.jp/saien/yasai/02/shirona/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare-bed
    kind: recommendation
    statement: The Hattoris advise mixing about 200 g oil cake per square metre into
      soil about one week before sowing.
    applicability:
      conditions: Hattori soil-bed guidance for Kansai autumn Osaka shirona; not a
        container rate or all-season prescription.
    evidence:
    - source_id: hattori-shirona
      relation: supports
      locator: Basal fertilizer paragraph
  - id: rows
    kind: recommendation
    statement: Their autumn method uses 80–90 cm beds with shallow rows about 20 cm
      apart.
    applicability:
      conditions: Hattori soil-bed guidance for Kansai autumn Osaka shirona; not a
        container rate or all-season prescription.
    evidence:
    - source_id: hattori-shirona-seasonal
      relation: supports
      locator: September section, bed and row paragraph
  - id: cover-water
    kind: recommendation
    statement: Cover so seeds remain partly visible, press lightly and water thoroughly
      after sowing.
    applicability:
      conditions: Hattori soil-bed guidance for Kansai autumn Osaka shirona; not a
        container rate or all-season prescription.
    evidence:
    - source_id: hattori-shirona-seasonal
      relation: supports
      locator: September section, sowing and watering paragraphs
  - id: shade
    kind: recommendation
    statement: For hot, drying early-September conditions, cover the bed with shade
      cloth after covering seed; remove it after sunset once emergence starts.
    applicability:
      conditions: Hattori soil-bed guidance for Kansai autumn Osaka shirona; not a
        container rate or all-season prescription.
    evidence:
    - source_id: hattori-shirona-seasonal
      relation: supports
      locator: September section, temporary shade paragraph
  relations:
  - predicate: applies_to
    target: /crops/osaka-shirona.md
---

# Sow Osaka shirona in an autumn soil bed

This task uses the Hattoris' Kansai autumn guidance for [Osaka shirona](../crops/osaka-shirona.md). Have identified seed suitable for your local autumn, a measured soil bed, an appropriate labeled oil-cake fertilizer, water, a light watering implement and a hoe. Temporary shade cloth is needed only for the conditions described below. Confirm the seed packet's seasonal applicability first; this is not a calendar for another climate.

The bed-preparation instruction comes from their general crop article; row sowing and shade come from their seasonal article. Combining those sections is editorial, not a separately tested complete protocol. Resolve an existing fertilization plan or soil-test recommendation before adding another amendment; do not stack this rate on top of an unknown prior application.

<a id="prepare-bed"></a>
## Prepare the bed

The general article advises mixing approximately **200 g oil cake per m²** into soil about **one week before sowing**.[^hattori-shirona] This is product mass per soil area, not grams of nitrogen or a pot-volume dose. Product composition and existing fertility still matter; if the selected product's directions do not fit this application, obtain local advice before using it. The article provides no universal lime rate or repeat-feeding schedule.

<a id="rows"></a>
## Lay out and sow

Use an **80–90 cm-wide bed** with shallow rows approximately **20 cm apart**, as described in the autumn method.[^hattori-shirona-seasonal] Measure the usable bed rather than assuming a fixed number of rows.

<a id="cover-water"></a>
Cover the seed lightly enough that it remains partly visible, press gently, and water thoroughly after sowing.[^hattori-shirona-seasonal] This visual cover cue is retained rather than inventing a millimetre depth. Record the sowing date and actual seed placement.

<a id="shade"></a>
## Respond to hot, drying conditions

For hot, drying early-September conditions, the seasonal article uses shade cloth over the seeded bed; after emergence starts, it removes the cloth after sunset.[^hattori-shirona-seasonal] Do not leave this temporary emergence cover in place as an assumed season-long protection system. The source does not specify shade percentage, so obtain material advice appropriate to the local exposure before applying the method.

## Check emergence and continue

Inspect whether seedlings emerge evenly and whether the soil surface is drying. If emergence is patchy, document the seed lot, covering and moisture pattern and use the [emergence guide](../guides/osaka-shirona-emergence.md) before resowing or adding fertilizer. There is no guaranteed emergence day or irrigation interval in these sources.

Once true leaves begin, continue to the [thinning task](thin-harvest-osaka-shirona.md#thin). That task retains its own source's spacing. The seasonal article gives a close but separate thinning range, documented in [source notes](../sources/osaka-shirona-research.md#autumn-route); no density optimum is asserted here.

Post-emergence irrigation, additional feeding, pest management, physical harvest and food handling still need local instructions. This completes the supported sowing decisions, not the full growing cycle. Containers, bags, greenhouse and water-based systems require their own setup evidence.

[^hattori-shirona-seasonal]: [Kazuo and Aiko Hattori — 大阪シロナのお手入れ, Banraisha](https://www.banraisha.co.jp/saien/part1/yasai/sirona.htm).

[^hattori-shirona]: [Kazuo and Aiko Hattori — 大阪シロナの栽培, Banraisha](https://www.banraisha.co.jp/saien/yasai/02/shirona/index.html).
