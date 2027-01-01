---
type: Procedure
title: Establish common mallow from labeled seed
description: Separate NordGen nursery and UK direct-sowing branches, with rust inspection
  and unresolved operational inputs.
status: draft
sources:
- id: nordgen-mallow-2022
  title: NordGen — Malva sylvestris, Cultivation Manual 2022:01
  resource: https://publication.nordgen.org/Cultivation-Manual-Medicinal-and-Aromatic-Plants/malva-sylvestris.html
- id: jekka-common-mallow
  title: Jekka’s — Malva sylvestris (Common Mallow); undated
  resource: https://www.jekkas.com/collections/jekkapedia-pollinating-herbs/products/common-mallow
- id: rhs-hollyhock-rust
  title: RHS Advice Team — Hollyhock rust
  resource: https://www.rhs.org.uk/disease/hollyhock-rust
- id: rhs-common-mallow
  title: RHS — Malva sylvestris, plant profile 10799
  resource: https://www.rhs.org.uk/plants/10799/malva-sylvestris/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery
    kind: recommendation
    statement: NordGen sows in early April in tray substrate, covers seed 0.5–1 cm
      deep and keeps it in light at approximately 20–23°C.
    applicability:
      conditions: Nordic/Baltic propagation context; regional calendar, not a global
        sowing date.
    evidence:
    - source_id: nordgen-mallow-2022
      relation: supports
      locator: Cultivation
  - id: potting
    kind: recommendation
    statement: Pot seedlings individually when large enough to handle; move fully
      rooted plants to a sunny or semi-shaded field site.
    applicability:
      conditions: NordGen propagation route; final field spacing and pot size unspecified.
    evidence:
    - source_id: nordgen-mallow-2022
      relation: supports
      locator: Cultivation paragraphs
  - id: frost
    kind: recommendation
    statement: NordGen allows nursery pots in an unheated greenhouse, or outdoors
      after frost risk has passed.
    applicability:
      conditions: Nursery management in the manual’s regional context.
    evidence:
    - source_id: nordgen-mallow-2022
      relation: supports
      locator: Cultivation paragraph after language names
  - id: direct
    kind: recommendation
    statement: Jekka’s direct-sows in early summer into fertile, well-drained soil
      in sun or light shade and thins to 60 cm apart.
    applicability:
      conditions: UK supplier route; do not silently use as NordGen field-transplant
        spacing.
    evidence:
    - source_id: jekka-common-mallow
      relation: supports
      locator: Growing, Outdoor Sowing
  - id: rust-signs
    kind: descriptive
    statement: Hollyhock rust can affect Malva; upper-leaf yellow or orange spots
      with corresponding reddish-brown pustules beneath are inspection clues.
    applicability:
      conditions: Host-inclusive RHS disease guidance; symptoms prompt assessment,
        not certain diagnosis.
    evidence:
    - source_id: rhs-hollyhock-rust
      relation: supports
      locator: Quick facts and Symptoms
  - id: rust-response
    kind: recommendation
    statement: RHS advises regular checks, removal and disposal of affected leaves,
      and avoiding seed collection from affected plants.
    applicability:
      conditions: Rust-management guidance; no food-crop pesticide recommendation
        or cure guarantee.
    evidence:
    - source_id: rhs-hollyhock-rust
      relation: supports
      locator: Non-chemical control
  relations:
  - predicate: applies_to
    target: /crops/common-mallow.md
---

# Establish common mallow from labeled seed

Start with authenticated [M. sylvestris](../crops/common-mallow.md) intended for food growing. Have seed/lot records, nursery substrate and trays or a prepared bed, suitable water and local site advice. Choose a whole source branch; do not combine their missing inputs into a claimed tested method.

## Nordic/Baltic nursery branch

<a id="nursery"></a>
NordGen sows in early April in tray substrate, covers seed 0.5–1 cm deep and keeps it in light at approximately 20–23°C.[^nordgen-mallow-2022]

<a id="potting"></a>
Pot seedlings individually when large enough to handle; move fully rooted plants to a sunny or semi-shaded field site.[^nordgen-mallow-2022]

<a id="frost"></a>
NordGen allows nursery pots in an unheated greenhouse, or outdoors after frost risk has passed.[^nordgen-mallow-2022]

The manual suggests scarification can help but gives no operational method here; obtain a lot-specific treatment rather than inventing abrasion or soaking duration. It does not give germination days, water dose, tray dimensions, pot volume or transplant field spacing. Confirm these inputs with the seed provider and local growing conditions before sowing or planting out. A nursery pot photograph is not permanent container-production evidence.

## UK direct-sowing alternative

<a id="direct"></a>
Jekka’s direct-sows in early summer into fertile, well-drained soil in sun or light shade and thins to 60 cm apart.[^jekka-common-mallow]

This branch supplies final thinning distance, but not an explicit seed depth or emergence temperature. Resolve those with its supplier instead of presenting NordGen's tray settings as a validated direct-sown recipe. Irrigation and feeding depend on actual soil/site; no generic fertilizer dose is supplied here.

## Inspect and follow up

<a id="rust-signs"></a>
Hollyhock rust can affect Malva; upper-leaf yellow or orange spots with corresponding reddish-brown pustules beneath are inspection clues.[^rhs-hollyhock-rust]

<a id="rust-response"></a>
RHS advises regular checks, removal and disposal of affected leaves, and avoiding seed collection from affected plants.[^rhs-hollyhock-rust]

Inspect both leaf surfaces, record the spread and growing conditions, and seek diagnostic advice if symptoms do not fit. After removing affected material, check new growth separately; do not record the intervention as successful before an observed result. RHS identifies this species as susceptible to hollyhock rust.[^rhs-common-mallow] Generic nursery marketing or ornamental spray advice is not a food-crop treatment authorization.

Record establishment, failures and later development. Before picking for food, obtain the physical harvest/recovery and preparation method for the intended part. For propagation seed, use the separate [seed-purpose guide](../guides/common-mallow-seed-purpose.md). This task is an establishment reference with explicit input gaps, not a complete growing-to-food route.

[^nordgen-mallow-2022]: [NordGen — Malva sylvestris, Cultivation Manual 2022:01](https://publication.nordgen.org/Cultivation-Manual-Medicinal-and-Aromatic-Plants/malva-sylvestris.html).

[^jekka-common-mallow]: [Jekka’s — Malva sylvestris (Common Mallow); undated](https://www.jekkas.com/collections/jekkapedia-pollinating-herbs/products/common-mallow).

[^rhs-hollyhock-rust]: [RHS Advice Team — Hollyhock rust](https://www.rhs.org.uk/disease/hollyhock-rust).

[^rhs-common-mallow]: [RHS — Malva sylvestris, plant profile 10799](https://www.rhs.org.uk/plants/10799/malva-sylvestris/details).
