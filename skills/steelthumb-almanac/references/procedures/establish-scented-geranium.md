---
type: Procedure
title: 'Propagate, Pot, and Overwinter Scented Geraniums (Pelargonium spp.)'
description: 'Sanitized softwood tip cuttings, fast-draining container potting, frost-free overwintering routes (cuttings vs. cool cut-back glasshouse vs. bare-root caveat), and zero non-food systemic pesticide quarantine for culinary Pelargonium.'
status: draft
sources:
  - id: iowa_cuttings
    title: 'Iowa State University Extension — How Do I Take Geranium Cuttings?'
    resource: 'https://yardandgarden.extension.iastate.edu/faq/how-do-i-take-geranium-cuttings'
  - id: cornell_geraniums
    title: 'Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics'
    resource: 'https://ccenassau.org/resources/-geraniums'
  - id: rhs_pelargonium_guide
    title: 'Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)'
    resource: 'https://www.rhs.org.uk/plants/pelargonium/growing-guide'
  - id: iowa_geraniums
    title: 'Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)'
    resource: 'https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums'
  - id: illinois_scented
    title: 'University of Illinois Extension — Scented Geranium'
    resource: 'https://extension.illinois.edu/herbs/scented-geranium'
  - id: wisc_overwinter
    title: 'University of Wisconsin-Madison Extension — Overwintering Tender Geraniums'
    resource: 'https://hort.extension.wisc.edu/overwintering-tender-geraniums/'
  - id: csu_overwinter
    title: 'Colorado State University Extension — Overwintering Geraniums'
    resource: 'https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf'
  - id: rhs_viruses
    title: 'Royal Horticultural Society — Pelargonium Viruses'
    resource: 'https://www.rhs.org.uk/problems/pelargonium-viruses'
  - id: rhs_rust
    title: 'Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)'
    resource: 'https://www.rhs.org.uk/disease/pelargonium-rust'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: ncsu_pelargonium
    title: 'NC State Extension Gardener Plant Toolbox — Pelargonium'
    resource: 'https://plants.ces.ncsu.edu/plants/pelargonium/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: establish-clean-pesticide-quarantine
      kind: recommendation
      statement: 'Enforce a zero non-food systemic ornamental pesticide boundary on newly purchased nursery stock by holding plants spray-free for at least 90 days (plus 2 weeks isolation for latent rust/viral disease inspection) and propagating fresh culinary cuttings.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero pesticide boundary and >=3-month clean-growth quarantine on ornamental nursery stock'
        - source_id: rhs_rust
          relation: supports
          locator: '2-week quarantine of incoming Pelargonium stock for latent rust pustules'
        - source_id: rhs_viruses
          relation: supports
          locator: 'Tool-borne and insect vector hygiene for masked summer viruses'
    - id: take-softwood-tip-cuttings
      kind: recommendation
      statement: 'Propagate named scented cultivars from 7.5–12.5 cm non-flowering terminal softwood cuttings using sterilized tools in open perlite/vermiculite/sand mix with drainage holes, rooting in 4–8 weeks under bright indirect light.'
      quantity:
        property: cutting_length
        unit: cm
        min: 7.5
        max: 12.5
      evidence:
        - source_id: iowa_cuttings
          relation: supports
          locator: '3–4 in (7.5–10 cm) tip cuttings, lower-leaf removal, 6–8 wk rooting'
        - source_id: cornell_geraniums
          relation: supports
          locator: '4–5 in (10–12.5 cm) briefly calloused cuttings rooting 4–6 wk in coarse perlite/sand'
        - source_id: iowa_geraniums
          relation: supports
          locator: 'Destruction of Xanthomonas-blighted mother plants rather than saving cuttings'
    - id: pot-drainage-sun-setup
      kind: recommendation
      statement: 'Transplant into fast-draining pots or mineral neutral-to-alkaline beds once spring frost danger ends, siting P. graveolens/P. crispum in full sun (P. tomentosum in part shade) and letting top soil dry slightly between waterings.'
      evidence:
        - source_id: rhs_pelargonium_guide
          relation: supports
          locator: 'Late May–early June post-frost planting and dry-slightly-between-waterings drainage'
        - source_id: illinois_scented
          relation: supports
          locator: 'Container drainage-hole discipline and drying between irrigations'
        - source_id: ncsu_pelargonium
          relation: qualifies
          locator: 'Shade tolerance for velvety-leaved species like P. tomentosum vs. full sun norm'
    - id: frost-free-winter-storage-cutback
      kind: recommendation
      statement: 'Move scented geraniums frost-free indoors before autumn freezing via rooted windowsill cuttings or cut-back containers (10 cm / 1/3–1/2 trim) held ventilated at 7–10 °C with minimal winter watering rather than relying on dry bare-root dormancy.'
      quantity:
        property: cutback_height
        unit: cm
        value: 10
      evidence:
        - source_id: rhs_pelargonium_guide
          relation: supports
          locator: 'Cut back to 10 cm (4 in) at 7–10 °C or raise windowsill cuttings; bare-root least reliable'
        - source_id: iowa_geraniums
          relation: supports
          locator: 'Cut 1/3–1/2 indoors at 65–70 °F day / 60–65 °F night'
        - source_id: wisc_overwinter
          relation: supports
          locator: 'Three-option overwintering comparison before frost'
        - source_id: csu_overwinter
          relation: qualifies
          locator: 'High desiccation failure rate in dry bare-root storage of thinner-stemmed types'
  relations:
    - predicate: applies_to
      target: /crops/scented-geranium.md
---

# Procedure: Propagate, Pot, and Overwinter Scented Geraniums

This procedure maintains clean, frost-free, disease-reset culinary plants for [Scented Geranium](../crops/scented-geranium.md) (*Pelargonium graveolens*, *P. crispum*, *P. tomentosum*) across outdoor summers and indoor winters.

## Step 1: Quarantine incoming stock & enforce zero systemic pesticide boundary

<a id="establish-clean-pesticide-quarantine"></a>Maintain a strict **zero non-food systemic ornamental pesticide boundary**: treat all conventional bedding nursery *Pelargonium* purchases as sprayed until proven otherwise, isolating them under a **`>= 90-day`** pesticide-free hold and discarding early blooms/leaves so only unsprayed fresh new stems enter culinary use.[^rhs_edible_flowers] Also quarantine incoming nursery plants for `>= 2 weeks` away from existing indoor stock to reveal latent concentric **rust** pustules (`rhs_rust`), and rogue/discard any plant showing black stem rot or water-soaked V-shaped spots (**bacterial blight**, no chemical cure) rather than taking cuttings from it.[^rhs_rust][^iowa_geraniums]

## Step 2: Take clean softwood tip cuttings (`7.5–12.5 cm`)

<a id="take-softwood-tip-cuttings"></a>Between late summer (for compact winter propagation) and spring, sanitize a sharp knife or shears between every mother plant to prevent spreading sap-borne *Pelargonium* viruses (`rhs_viruses`).[^rhs_viruses] Cut **`7.5–12.5 cm` (`3–5 in`)** crisp, non-flowering terminal stems cleanly below a node, pinch off lower leaves and any stipules or buds, allow sappy cut bases to dry cleanly on paper for a few hours (`cornell_geraniums`), and stick into aerated sterile perlite, vermiculite, or perlite-coarse-sand pots with bottom drainage holes.[^iowa_cuttings][^cornell_geraniums] Hold in bright indirect light (never soggy) — firm roots develop in **`4–8 weeks`**.[^cornell_geraniums][^iowa_cuttings]

## Step 3: Pot for sharp drainage & harden off after frost

<a id="pot-drainage-sun-setup"></a>Pot rooted cuttings into permeable clay or multi-holed containers filled with open neutral-to-alkaline potting mix (John Innes No. 2 or gritty peat-free multipurpose).[^rhs_pelargonium_guide][^illinois_scented] Move plants outdoors only after late spring frost ends (`rhs_pelargonium_guide`), placing rose and lemon types in full sun and giving soft velvety peppermint (*P. tomentosum*) partial shade during fierce afternoon heat (`ncsu_pelargonium`).[^rhs_pelargonium_guide][^ncsu_pelargonium] Always allow the top layer of mix to dry slightly between waterings to defeat root rot and corky **oedema**.[^illinois_scented][^iowa_geraniums]

## Step 4: Overwinter frost-free before autumn freezing

<a id="frost-free-winter-storage-cutback"></a>Bring *Pelargonium* inside before first frost (`illinois_scented`, `wisc_overwinter`), choosing the most reliable method for available space (`rhs_pelargonium_guide`):[^illinois_scented][^wisc_overwinter][^rhs_pelargonium_guide]

- **Bright windowsill cuttings (best space/hygiene option):** Overwinter young late-summer rooted pots in sunny indoor light (`rhs_pelargonium_guide`).[^rhs_pelargonium_guide]
- **Cut-back frost-free containers:** Trim woody outdoor tops back to roughly **`10 cm` (`4 in`)** (or by `1/3–1/2`) and house either cool and airy at **`7–10 °C`** watering only monthly/sparingly against shriveling (`rhs_pelargonium_guide`), or in a bright `16–21 °C` (`60–70 °F`) room omitting winter fertilizer (`iowa_geraniums`, `illinois_scented`).[^rhs_pelargonium_guide][^iowa_geraniums][^illinois_scented]
- **Avoid bare-root dry hanging for scented types when possible:** Unlike chunky ornamental zonals, thinner woody *Pelargonium* stems frequently dry out beyond recovery in bare-root paper-bag storage (`rhs_pelargonium_guide`, `csu_overwinter`).[^rhs_pelargonium_guide][^csu_overwinter]

---

## References

[^iowa_cuttings]: [Iowa State University Extension — How Do I Take Geranium Cuttings?](https://yardandgarden.extension.iastate.edu/faq/how-do-i-take-geranium-cuttings)
[^cornell_geraniums]: [Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics](https://ccenassau.org/resources/-geraniums)
[^rhs_pelargonium_guide]: [Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)](https://www.rhs.org.uk/plants/pelargonium/growing-guide)
[^iowa_geraniums]: [Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)](https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums)
[^illinois_scented]: [University of Illinois Extension — Scented Geranium](https://extension.illinois.edu/herbs/scented-geranium)
[^wisc_overwinter]: [University of Wisconsin-Madison Extension — Overwintering Tender Geraniums](https://hort.extension.wisc.edu/overwintering-tender-geraniums/)
[^csu_overwinter]: [Colorado State University Extension — Overwintering Geraniums](https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf)
[^rhs_viruses]: [Royal Horticultural Society — Pelargonium Viruses](https://www.rhs.org.uk/problems/pelargonium-viruses)
[^rhs_rust]: [Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)](https://www.rhs.org.uk/disease/pelargonium-rust)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)
[^ncsu_pelargonium]: [NC State Extension Gardener Plant Toolbox — Pelargonium](https://plants.ces.ncsu.edu/plants/pelargonium/)
