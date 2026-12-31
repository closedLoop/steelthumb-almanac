---
type: Procedure
title: Sample soil before planting aronia in Polish ground conditions
description: Separate areas and depths before obtaining a local nutrient plan.
status: draft
sources:
- id: poland-ip-2023
  title: IO-PIB, edited by Paweł Wójcik — Metodyka Integrowanej Produkcji Aronii, third revised edition,
    January 2023
  resource: https://iprcert.pl/img/content/gFcCiTVX7XnHw5M/metodyka-integrowanej-produkcji-aronia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: zones
    kind: recommendation
    statement: Keep samples separate where topography or fertilizer history differs.
    applicability:
      conditions: Polish January 2023 manual, preplant ground sampling; not an established drip-irrigated
        planting or container medium.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: II.1.1 Pobieranie próbek gleby i ich analiza chemiczna, printed pages 10–11
  - id: depths
    kind: recommendation
    statement: Before planting, sample the 0–20 cm and 21–40 cm layers separately.
    applicability:
      conditions: Polish January 2023 manual, preplant ground sampling; not an established drip-irrigated
        planting or container medium.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: II.1.1 Pobieranie próbek gleby i ich analiza chemiczna, printed pages 10–11
    quantity:
      property: upper_sampling_layer
      min: 0
      max: 20
      unit: cm
      basis: Depth below soil surface for the separate upper sample. The distinct lower layer is 21–40
        cm as stated in the source; not a combined 0–40 cm sample.
  - id: composite
    kind: recommendation
    statement: Combine 20–25 individual samples from each uniform sampling area.
    applicability:
      conditions: Polish January 2023 manual, preplant ground sampling; not an established drip-irrigated
        planting or container medium.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: II.1.1 Pobieranie próbek gleby i ich analiza chemiczna, printed pages 10–11
    quantity:
      property: subsamples_per_composite
      min: 20
      max: 25
      unit: sample
      basis: Per uniform area and depth; do not combine unlike management zones or layers.
  - id: submission
    kind: recommendation
    statement: After mixing, retain approximately 1 kg, shade-dry and submit to an agrochemical laboratory.
    applicability:
      conditions: Polish January 2023 manual, preplant ground sampling; not an established drip-irrigated
        planting or container medium.
    evidence:
    - source_id: poland-ip-2023
      relation: supports
      locator: II.1.1 Pobieranie próbek gleby i ich analiza chemiczna, printed pages 10–11
    quantity:
      property: representative_sample_mass
      value: 1
      unit: kg
      basis: Approximate mass taken from the mixed sample, before shade-drying.
  relations:
  - predicate: applies_to
    target: /crops/aronia.md
---

# Sample soil before planting aronia in Polish ground conditions

Arrange an agrochemical laboratory and confirm its current submission instructions, labeling and requested analyses. Have a soil probe/auger or spade, a mixing bucket and separately labeled containers. Map the intended planting and its management history before collecting. This is the manual's preplant branch; do not transfer it unchanged to pots or existing drip-irrigated rows.

<a id="zones"></a>
Keep samples separate where topography or fertilizer history differs.[^poland-ip-2023]

<a id="depths"></a>
Before planting, sample the 0–20 cm and 21–40 cm layers separately.[^poland-ip-2023]

<a id="composite"></a>
Combine 20–25 individual samples from each uniform sampling area.[^poland-ip-2023]

<a id="submission"></a>
After mixing, retain approximately 1 kg, shade-dry and submit to an agrochemical laboratory.[^poland-ip-2023]

The manual prefers sampling a year before planting. In former orchards it separates former treated strips from grassed areas. With a spade, collect slices of comparable dimensions; it specifies a cloth bag or cardboard box for submission.[^poland-ip-2023]

Editorial work sequence: label each area and depth, collect the applicable subsamples, mix each group separately, and package its representative portion. Preserve the source's stated depth intervals rather than silently rewriting their boundary. Confirm the laboratory's depth convention if equipment or local methods differ. Record sample identifiers, location, date, depths, previous crops and nutrient inputs with the submitted material.

Ask the laboratory to identify its analytical method and interpret results for the actual soil and intended crop. A soil concentration is not itself an application dose. Keep the laboratory result, proposed nutrient action and later plant response separate. If labels or area histories were mixed, resolve that before acting on the result. Fertilizer products, doses and post-application monitoring remain a separate local plan.

Continue to [ground establishment](establish-aronia.md#poland-plant-season). [Source inspection](../sources/aronia-polish-establishment-research.md) · [Crop](../crops/aronia.md). No certification compliance is asserted.

[^poland-ip-2023]: [IO-PIB, edited by Paweł Wójcik — Metodyka Integrowanej Produkcji Aronii, third revised edition, January 2023](https://iprcert.pl/img/content/gFcCiTVX7XnHw5M/metodyka-integrowanej-produkcji-aronia.pdf).
