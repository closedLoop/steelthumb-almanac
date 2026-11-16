---
type: Procedure
title: 'Establish Kapoor / Temperate Tulsi (Ocimum × africanum)'
description: Light-dependent surface sowing, warm frost-free transplanting, field spacing, drip irrigation, and early vegetative pinching for fast-bolting Temperate tulsi.
status: draft
sources:
  - id: strictly_temperate
    title: 'Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (O. africanum)'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/'
  - id: strictly_blog
    title: 'Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons'
    resource: 'https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/'
  - id: nparks_africanum
    title: 'NParks Flora & Fauna Web — Ocimum × africanum'
    resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782'
  - id: ut_sp810c
    title: 'UT Extension SP 810-C — Producing Basils in Tennessee'
    resource: 'https://solutions.tennessee.edu/?view_pub_pdf=2284'
  - id: uw_pddc
    title: 'UW-Madison Plant Disease Diagnostics Clinic — Basil Downy Mildew (D0015)'
    resource: 'https://hort.extension.wisc.edu/articles/basil-downy-mildew/'
  - id: rutgers_bdm
    title: 'Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse'
    resource: 'https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kapoor-temperate-tulsi.md
  claims:
    - id: establish-kapoor-warm-sow
      kind: recommendation
      statement: 'Surface-sow seeds pressed firmly into evenly moist, warm propagation medium without deep burial so light reaches seed, expecting emergence in 2–10 days; set transplants or direct-sow outdoors only after all frost danger has passed.'
      quantity:
        property: germination_duration
        unit: d
        min: 2
        max: 10
      evidence:
        - source_id: strictly_temperate
          relation: supports
        - source_id: nparks_africanum
          relation: supports
        - source_id: ut_sp810c
          relation: supports
    - id: establish-kapoor-site-spacing
      kind: recommendation
      statement: 'Site Kapoor tulsi in full sun (at least 6–8 hours direct sunlight, or light afternoon container shade in extreme Southern heat) on fertile, well-drained soil and space plants 20–45 cm (8–18 in) apart to preserve canopy airflow.'
      quantity:
        property: plant_spacing
        unit: cm
        min: 20
        max: 45
      evidence:
        - source_id: nparks_africanum
          relation: supports
        - source_id: strictly_temperate
          relation: supports
        - source_id: ut_sp810c
          relation: supports
        - source_id: uw_pddc
          relation: supports
    - id: establish-kapoor-moisture-pinch
      kind: recommendation
      statement: 'Water at the soil line rather than overhead to keep foliage dry, and pinch stem tips back just above a lower node pair once young plants reach 15–20 cm (6–8 in) tall to force two branching shoots and delay flowering.'
      quantity:
        property: initial_pinch_height
        unit: cm
        min: 15
        max: 20
      evidence:
        - source_id: ut_sp810c
          relation: supports
        - source_id: uw_pddc
          relation: supports
        - source_id: rutgers_bdm
          relation: qualifies
        - source_id: strictly_blog
          relation: supports
---

This procedure covers seed starting, outdoor siting, spacing, irrigation, and early vegetative pinching for [Kapoor / Temperate tulsi](../crops/kapoor-temperate-tulsi.md) (*Ocimum × africanum*). See [Holy basil](../crops/holy-basil.md) when establishing true Rama or Krishna *O. tenuiflorum* types.

## Purpose and Prerequisites

Kapoor / Temperate tulsi establishes fastest in warm spring soils and cannot tolerate frost. Decide whether you are growing an annual tea patch (pinched early for branching leaf yield) or an isolated 12-plant block for seed production before spacing plants[^strictly_temperate][^ut_sp810c].

- **Propagule check:** Confirm seed packets are true *O. × africanum* rather than mislabeled lemon basil, and check whether commercial lots were steam-treated if downy mildew pressure is high in your region[^strictly_blog][^uw_pddc].
- **Bed readiness:** Prepare a well-drained, fertile loamy bed or medium-sized container (`1+ gal`) receiving `6–8 hours` of sun daily; avoid low wet pockets because basils decline quickly in waterlogged roots[^ut_sp810c][^nparks_africanum].

## Step-by-Step Establishment

<a id="establish-kapoor-warm-sow"></a>
1. **Surface-sow warm seed (`2–10 d` emergence):** Press seed firmly onto the surface of a damp, aerated potting mix or warm post-frost seedbed without burying deeply, because Kapoor seed relies on light exposure to break strongly[^strictly_temperate]. Hold soil warm and uniformly moist (roughly daytime basil optimum near `27°C` / `80°F`, using bottom heat or a warm sunny window indoors); seedlings emerge in `2–10 days`[^nparks_africanum][^ut_sp810c]. Wait until night frost risk is completely past before hardening off and transplanting seedlings outdoors, or direct-sow once spring soils warm[^ut_sp810c][^strictly_blog].

<a id="establish-kapoor-site-spacing"></a>
2. **Space for sun and airflow (`20–45 cm`):** Plant in open sun (`6–8 hr` direct light; in hot Southern summers, container plantings tolerate light afternoon shade to reduce midday scorch)[^ut_sp810c][^nparks_africanum]. Space seedlings or thin direct stands to `20–45 cm` (`8–18 in`) apart—`20 cm` (`8 in`) fits tight Singapore or bed borders[^nparks_africanum], `30 cm` (`12 in`) is Strictly Medicinal's standard for `1–2 ft` Temperate globes[^strictly_temperate], and `30–45 cm` (`12–18 in`) aligned with prevailing summer winds provides maximum foliar drying against *Peronospora belbahrii*[^ut_sp810c][^uw_pddc].

<a id="establish-kapoor-moisture-pinch"></a>
3. **Irrigate at the crown and execute the first structural pinch (`15–20 cm`):** Water consistently so soil stays moist without standing water, delivering water through drip or soaker lines in the morning rather than overhead sprinklers; greenhouse and extension trials show basil downy mildew sporulation surges when leaf wetness exceeds `4 hr` under `>95%` relative humidity[^ut_sp810c][^uw_pddc][^rutgers_bdm]. When stems reach `15–20 cm` (`6–8 in`) tall with several true-leaf nodes, pinch out the apical growing tip just above a healthy opposite leaf pair: each pinch prompts two opposing lateral shoots, building a fuller dome and slowing rapid transition into floral spikes[^ut_sp810c][^strictly_blog].

## Follow-up Checks and Regional Limits

- **Late-season direct sow option:** Because Kapoor tulsi flowers rapidly compared with perennial *O. tenuiflorum*, a second warm-soil direct sowing in early summer provides young, un-lignified vegetative foliage after spring transplants go woody[^strictly_blog].
- **Container warning:** Potted plants dry out far faster than field beds; inspect container moisture daily in summer heat while keeping pot saucers drained[^ut_sp810c][^nparks_africanum].

---
[^strictly_temperate]: [Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (*O. africanum*)](https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/)
[^strictly_blog]: [Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons](https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/)
[^nparks_africanum]: [NParks Flora & Fauna Web — *Ocimum × africanum*](https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782)
[^ut_sp810c]: [UT Extension SP 810-C — Producing Basils in Tennessee](https://solutions.tennessee.edu/?view_pub_pdf=2284)
[^uw_pddc]: [UW-Madison PDDC — Basil Downy Mildew (D0015)](https://hort.extension.wisc.edu/articles/basil-downy-mildew/)
[^rutgers_bdm]: [Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse](https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/)
