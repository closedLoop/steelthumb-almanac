---
type: Procedure
title: Care for biennial caraway and collect seed
description: Temperate outdoor maintenance, lifecycle investigation and physical seed collection with
  drying limits.
status: draft
sources:
- id: umd-herb-care
  title: Care of Herbs and Starting Herbs from Seed — UMD Extension, February 2023
  resource: https://extension.umd.edu/resource/care-herbs-and-starting-herbs-seed
- id: umd-caraway
  title: Caraway — University of Maryland Extension, February 2023
  resource: https://extension.umd.edu/resource/caraway
- id: umd-herb-harvest
  title: Harvesting and Preserving Herbs — UMD Extension, September 2023
  resource: https://extension.umd.edu/resource/harvesting-and-preserving-herbs
- id: mtt-caraway
  title: Kumina tuotantokasvina — Marjo Keskitalo (ed.), MTT Report 136, 2014
  resource: https://jukuri.luke.fi/bitstreams/d1ec3ac6-d0c4-424e-a135-f7d551fcd639/download
- id: johnny-caraway
  title: Caraway — Key Growing Information, Johnny’s Selected Seeds
  resource: https://www.johnnyseeds.com/growers-library/herbs/caraway/caraway-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water established herbs during drought; keep moisture-conserving mulch clear of plant bases.
    applicability:
      conditions: Maryland general herb guidance, explicitly including biennial caraway; application to
        this seed crop is a disclosed synthesis.
    evidence:
    - source_id: umd-herb-care
      relation: supports
      locator: Site and growing conditions
  - id: winter
    kind: recommendation
    statement: For winter protection, apply 4 inches of straw, oak leaves or evergreen boughs after ground
      freezes; remove when spring growth begins.
    applicability:
      conditions: Maryland general herb guidance, explicitly including biennial caraway; application to
        this seed crop is a disclosed synthesis.
    evidence:
    - source_id: umd-herb-care
      relation: supports
      locator: Overwintering herbs
    quantity:
      property: winter_mulch_depth
      unit: in
      value: 4
      basis: General Maryland biennial/perennial ground protection, not a pot insulation prescription.
  - id: cycle
    kind: descriptive
    statement: Caraway usually produces no seed in its first year; autumn-sown plants can seed the following
      year.
    applicability:
      conditions: Maryland home-garden guidance for biennial Carum carvi; not an annual-selection trial.
    evidence:
    - source_id: umd-caraway
      relation: supports
      locator: Culture
  - id: ripe
    kind: recommendation
    statement: Pick ripe grayish-brown seeds, approximately a month after flowering.
    applicability:
      conditions: Maryland home-garden guidance for biennial Carum carvi; not an annual-selection trial.
    evidence:
    - source_id: umd-caraway
      relation: supports
      locator: Harvesting
    quantity:
      property: seed_ripening_interval
      unit: month
      value: 1
      basis: Approximate period after flowering, not sowing; visible seed stage takes priority.
  - id: clean-tools
    kind: recommendation
    statement: Use washed scissors or clippers and a washed collection bowl.
    applicability:
      conditions: Maryland general culinary-herb harvest hygiene; applied to caraway.
    evidence:
    - source_id: umd-herb-harvest
      relation: supports
      locator: Harvesting herbs
  - id: dry
    kind: recommendation
    statement: Hang small cut bunches inside a perforated clean paper bag in a warm, dry, ventilated room.
    applicability:
      conditions: General herb air-drying method including fallen seeds; applied to cut caraway seed stalks,
        not a validated moisture endpoint.
    evidence:
    - source_id: umd-herb-harvest
      relation: supports
      locator: Air drying herbs—indoors
  - id: later-seed
    kind: descriptive
    statement: Biennial-form plants can seed later than year two; individuals die after producing seed.
    applicability:
      conditions: Finnish MTT 2014 report; cultivated caraway forms and biennial field context. Not a
        current cultivar recommendation or global climate threshold.
    evidence:
    - source_id: mtt-caraway
      relation: supports
      locator: Printed p. 11, section 1.2, lifecycle paragraphs
  - id: crowding
    kind: descriptive
    statement: Excessively dense first-year stands can remain small, compromising winter survival or subsequent
      flowering.
    applicability:
      conditions: Finnish MTT 2014 report; cultivated caraway forms and biennial field context. Not a
        current cultivar recommendation or global climate threshold.
    evidence:
    - source_id: mtt-caraway
      relation: supports
      locator: Printed p. 74, Taimet sopivan harvaan
  - id: weed
    kind: recommendation
    statement: Weed young caraway carefully, avoiding root injury.
    applicability:
      conditions: Johnny’s biennial Carum carvi supplier guidance; cultivar unspecified, separate from
        Maryland/WCS synthesis.
    evidence:
    - source_id: johnny-caraway
      relation: supports
      locator: Sowing
  - id: supplier-collect
    kind: recommendation
    statement: Cut or pull at initial fruit ripening; catch seed on cloth or in paper bags, then thresh
      and winnow.
    applicability:
      conditions: Johnny’s biennial Carum carvi supplier guidance; cultivar unspecified, separate from
        Maryland/WCS synthesis.
    evidence:
    - source_id: johnny-caraway
      relation: supports
      locator: Harvest
  - id: supplier-drying
    kind: descriptive
    statement: Johnny’s specifies 10% seed moisture and drying at no more than 38°C.
    applicability:
      conditions: Johnny’s biennial Carum carvi supplier guidance; cultivar unspecified, separate from
        Maryland/WCS synthesis.
    evidence:
    - source_id: johnny-caraway
      relation: supports
      locator: Harvest
    quantity:
      property: maximum_drying_temperature
      unit: °C
      value: 38
      basis: Supplier printed Celsius ceiling; moisture basis, instrument and sensor position unspecified.
  relations:
  - predicate: applies_to
    target: /crops/caraway.md
---

# Care for biennial caraway and collect seed

## Before harvest

Maintain the labeled [caraway planting](../crops/caraway.md) and its [sowing record](sow-caraway.md). Retain plants intended for seed through the seasonal cycle. Have watering access, suitable mulch, clean cutting tools, a bowl, paper bags and a ventilated indoor drying location. Ground guidance below does not establish a container or protected-system recipe.

<a id="water"></a>
Water established herbs during drought; keep moisture-conserving mulch clear of plant bases.[^umd-herb-care]

<a id="winter"></a>
For winter protection, apply 4 inches of straw, oak leaves or evergreen boughs after ground freezes; remove when spring growth begins.[^umd-herb-care]

<a id="cycle"></a>
Caraway usually produces no seed in its first year; autumn-sown plants can seed the following year.[^umd-caraway]

## Investigate missing seed

Distinguish a living first-year plant without a flower stalk from a previously flowering plant that failed to set seed, and from a plant that died over winter. Check label, sowing season, winter survival and flowering dates. For the normal first-year case, retain the plant and observe the following season; do not apply more fertilizer solely to force seed. If an overwintered plant fails to flower or flowers fail to set seed, seek local extension advice with those records. Pollination and cold-response thresholds remain unestablished here, so no treatment is inferred.

General Maryland guidance cautions against excessive fertility, but a specific caraway nutrient amount and deficiency diagnosis are not supplied. Obtain a local soil-based nutrient recommendation before supplemental feeding. Record irrigation and new growth after any advised change; a response alone does not prove its cause.

## Additional lifecycle checks

<a id="later-seed"></a>
Biennial-form plants can seed later than year two; individuals die after producing seed.[^mtt-caraway]

<a id="crowding"></a>
Excessively dense first-year stands can remain small, compromising winter survival or subsequent flowering.[^mtt-caraway]

<a id="weed"></a>
Weed young caraway carefully, avoiding root injury.[^johnny-caraway]

When a plant survives winter without flowering, record stand crowding and first-season growth as well as age. These are possible contributors, not a diagnosis from appearance. Mark individuals so later-flowering plants are not mistaken for repeated seed harvests from the same plant. Maintain the chosen source's layout and seek local advice for persistent failure; no universal cold-duration or root-diameter threshold is prescribed.

## Collect seed and begin drying

<a id="ripe"></a>
Pick ripe grayish-brown seeds, approximately a month after flowering.[^umd-caraway]

<a id="clean-tools"></a>
Use washed scissors or clippers and a washed collection bowl.[^umd-herb-harvest]

<a id="dry"></a>
Hang small cut bunches inside a perforated clean paper bag in a warm, dry, ventilated room.[^umd-herb-harvest]

Cut the ripe seed stalks with the prepared tools into the bowl, then tie the cut ends into small bunches for the linked general drying method. This physical sequence is an editorial combination of caraway readiness and general herb handling. The bag catches falling seed. Record ripeness, collection date and any damp or suspect material; separate suspect batches for assessment.

The source's leaf-crumbling and stem-snapping tests do not establish a measured caraway seed moisture endpoint. The supplier alternative below adds separation and drying settings; drying duration, cleaning equipment, moisture measurement and storage life remain unresolved for this seed crop. Do not export leaf-dehydrator settings or a general herb shelf life as a caraway-specific validated process. Resolve these with seed-spice postharvest guidance before long-term storage.

## Supplier seed-processing alternative

<a id="supplier-collect"></a>
Cut or pull at initial fruit ripening; catch seed on cloth or in paper bags, then thresh and winnow.[^johnny-caraway]

<a id="supplier-drying"></a>
Johnny’s specifies 10% seed moisture and drying at no more than 38°C.[^johnny-caraway]

This collection cue is earlier than waiting for uniformly ripe gray-brown seed; the source aims to reduce shedding losses. Confirm seed lot and maturity behavior before choosing a harvest cue. Threshing separates seed from dry plant material; winnowing separates lighter chaff using air. The source provides neither equipment settings nor a seed-moisture measurement method. Its moisture percentage is documented as an incomplete source setting, not an executable storage approval. Obtain the moisture basis, representative sampling method and caraway-appropriate calibration for the actual instrument before using it. Use caraway calibration specifically; cumin values do not establish it.

See [source notes](../sources/caraway-research.md). No field success, germination test, seed yield or finished-food validation has been supplied.


[^umd-herb-care]: [Care of Herbs and Starting Herbs from Seed — UMD Extension, February 2023](https://extension.umd.edu/resource/care-herbs-and-starting-herbs-seed).
[^umd-caraway]: [Caraway — University of Maryland Extension, February 2023](https://extension.umd.edu/resource/caraway).
[^umd-herb-harvest]: [Harvesting and Preserving Herbs — UMD Extension, September 2023](https://extension.umd.edu/resource/harvesting-and-preserving-herbs).

[^mtt-caraway]: [Kumina tuotantokasvina — Marjo Keskitalo (ed.), MTT Report 136, 2014](https://jukuri.luke.fi/bitstreams/d1ec3ac6-d0c4-424e-a135-f7d551fcd639/download).

[^johnny-caraway]: [Caraway — Key Growing Information, Johnny’s Selected Seeds](https://www.johnnyseeds.com/growers-library/herbs/caraway/caraway-key-growing-information.html).
