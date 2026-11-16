---
type: Procedure
title: "Thin, Protect, and Harvest Olive Crops"
status: draft
sources:
  - id: uc_ipm_thinning
    title: "UC IPM Agriculture: Olive Fruit Spray Thinning"
    resource: https://ipm.ucanr.edu/agriculture/olive/fruit-spray-thinning/
  - id: uc_ipm_off
    title: "UC IPM Agriculture: Olive Fruit Fly"
    resource: https://ipm.ucanr.edu/agriculture/olive/olive-fruit-fly/
  - id: uc_ipm_verticillium
    title: "UC IPM Agriculture: Olive Verticillium Wilt"
    resource: https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/
  - id: az_verticillium
    title: "University of Arizona Cooperative Extension AZ1034: Verticillium Wilt"
    resource: https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf
  - id: uc_ipm_phytophthora
    title: "UC IPM Agriculture: Phytophthora Root and Crown Rot on Olive"
    resource: https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/
  - id: ucanr_8267_curing
    title: "UC ANR Publication 8267: Olives - Safe Methods for Home Pickling"
    resource: https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ
  - id: ucanr_el_dorado_olive
    title: "UCCE El Dorado County: Olives - Growing and Preserving"
    resource: https://ucanr.edu/sites/default/files/2017-10/272285.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: harvest
  relations:
    - predicate: applies_to
      target: /crops/olive.md
  claims:
    - id: harvest-olive-thinning-alternate
      kind: recommendation
      statement: On heavily loaded ON-year olive trees, apply registered commercial thinning (NAA 12 to 18 days after full bloom at 1/8 to 3/16 in fruit diameter under moderate weather, never >100 F) or strip surplus early fruitlets manually before June 1 where practical to boost table-olive size, flesh-to-pit ratio, and return bloom.
      quantity:
        property: NAA thinning window after full bloom
        min: 12
        max: 18
        unit: days
      evidence:
        - source_id: uc_ipm_thinning
          relation: supports
          locator: 12-18 day bloom window, 1/8-3/16 in size target, 100 F caution
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: Alternate bearing management in garden olives
    - id: harvest-olive-fruit-fly-control
      kind: recommendation
      statement: Protect large table cultivars (such as Sevillano and Manzanillo) from olive fruit fly (Bactrocera oleae) with monitoring traps, timely bait/organic controls, and thorough cleanup of every remaining and fallen fruit after harvest.
      evidence:
        - source_id: uc_ipm_off
          relation: supports
          locator: Trapping, bait monitoring, and postharvest sanitation
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: Exit holes, larger-fruit vulnerability, 20-day emergence
    - id: harvest-olive-wilt-vs-root-rot-check
      kind: recommendation
      statement: Before treating sudden branch dieback, expose the root crown with a hand tool and slice into wilted sapwood to distinguish Verticillium wilt (unilateral wilt + vascular brown flecking + white healthy root crown) from Phytophthora root rot (dark rotted roots and sharp dark-to-white crown bark margin).
      evidence:
        - source_id: az_verticillium
          relation: supports
          locator: Vascular flecking and absence of root rot in Verticillium wilt
        - source_id: uc_ipm_phytophthora
          relation: supports
          locator: Dark crown bark boundary check against healthy whitish bark
        - source_id: uc_ipm_verticillium
          relation: supports
          locator: Verticillium symptoms on olives
    - id: harvest-olive-maturity-stages
      kind: recommendation
      statement: Hand-pick olives gently without bruising at the ripeness stage matched to end use—green-ripe (yellow-green to straw, yielding creamy white juice when squeezed, e.g., September in California) for Spanish/green lye and cracked styles, or naturally black-ripe (3 to 4 months later, yielding reddish-black liquid, before frost) for dry-salt, Kalamata, Greek brine, and oil pressing.
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: Squeeze juice tests and green-ripe vs black-ripe harvest timing
    - id: harvest-olive-fresh-cold-hold
      kind: recommendation
      statement: Process freshly picked olives within a few days or store briefly in shallow ventilated crates at 41 to 50 F (5 to 10 C), avoiding 32 to 36 F storage beyond 2 weeks that causes internal chilling browning (especially severe in Sevillano) and >6 weeks at 50 F that causes surface pitting.
      quantity:
        property: fresh olive holding temperature
        min: 41
        max: 50
        unit: F
      evidence:
        - source_id: ucanr_8267_curing
          relation: supports
          locator: 41-50 F shallow crate holding vs 32-36 F chill injury by cultivar
---

# Thin, Protect, and Harvest Olive Crops

Applies to [Olive](../crops/olive.md).

## Curbing alternate bearing and managing olive fruit fly

<a id="harvest-olive-thinning-alternate"></a>Prevent heavy "ON-year" crops of undersized fruit and next-year crop failure by thinning early: in commercial orchards, registered NAA thinning sprays are applied 12 to 18 days after full bloom (when fruitlets average 1/8 to 3/16 inch diameter) under well-watered conditions below 90–100°F, whereas backyard growers should remove surplus fruitlets manually before summer pit hardening [^uc_ipm_thinning] [^ucanr_el_dorado_olive].

<a id="harvest-olive-fruit-fly-control"></a>Because olive fruit fly (*Bactrocera oleae*) adults can cycle from egg to adult in ~20 days during warm summers and target large table varieties preferentially, hang monitoring traps, maintain targeted organic bait protection from pit hardening to harvest, and strip 100% of leftover mummies and ground drops after picking (even on ornamental trees) [^uc_ipm_off] [^ucanr_el_dorado_olive] [^uc_ipm_thinning].

## Pre-harvest canopy diagnostic check

<a id="harvest-olive-wilt-vs-root-rot-check"></a>Whenever leaves yellow, curl, or die on isolated limbs during spring or fall, avoid blind fungicides or over-watering until confirming the cause: nick symptomatic sapwood for brown vascular flecking and check root health—if roots remain firm and white at the crown, suspect *Verticillium dahliae* wilt (active at 70–85°F soil temperatures, quiescent above 90°F), whereas dark rotted feeder roots and a dark crown-bark lesion border indicate *Phytophthora* root and crown rot needing immediate berm drainage and irrigation cutbacks [^az_verticillium] [^uc_ipm_phytophthora] [^uc_ipm_verticillium].

## Ripeness cues and fresh holding

<a id="harvest-olive-maturity-stages"></a>Sort fruit by size and ripeness at picking and handle carefully to avoid bruising (bruised olives turn defective in lye and brine cures) [^ucanr_8267_curing]:

- **Green-ripe (straw-green, still firm):** Squeezes out a **creamy white juice**; pick for Spanish-style fermented, green lye-cured, dark-ripe oxidized, Sicilian brine, or Mediterranean cracked styles (note: Sevillano olives showing rose/red blush soften if used for Sicilian cure) [^ucanr_8267_curing].
- **Naturally black-ripe (3–4 months later, pre-frost):** Squeezes out a **reddish-black liquid** with nearly full flesh pigmentation; harvest firm before hard frosts for Kalamata water curing, Greek brine, dry-salt curing, or oil extraction (bruises very easily) [^ucanr_8267_curing].

<a id="harvest-olive-fresh-cold-hold"></a>Start curing or milling within a few days; if short holding is unavoidable, keep unwashed fruit in shallow ventilated crates between **41 and 50°F**—never below **32 to 36°F** for 2 weeks or more (causes severe internal and skin browning, worst in `Sevillano` > `Ascolano` > `Manzanillo` > `Mission`) and never beyond 6 weeks at 50°F [^ucanr_8267_curing]. Continue immediately to [Cure and safely preserve table olives](../procedures/cure-olive.md).

[^uc_ipm_thinning]: UC IPM Agriculture: *Olive Fruit Spray Thinning* (https://ipm.ucanr.edu/agriculture/olive/fruit-spray-thinning/)
[^uc_ipm_off]: UC IPM Agriculture: *Olive Fruit Fly* (https://ipm.ucanr.edu/agriculture/olive/olive-fruit-fly/)
[^uc_ipm_verticillium]: UC IPM Agriculture: *Olive Verticillium Wilt* (https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/)
[^az_verticillium]: University of Arizona Cooperative Extension AZ1034: *Verticillium Wilt* (https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf)
[^uc_ipm_phytophthora]: UC IPM Agriculture: *Phytophthora Root and Crown Rot on Olive* (https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/)
[^ucanr_8267_curing]: UC ANR Publication 8267: *Olives: Safe Methods for Home Pickling* (https://my.ucanr.edu/repository/fileaccess.cfm?article=54319&p=%20IWWAOQ)
[^ucanr_el_dorado_olive]: UCCE El Dorado County: *Olives - Growing and Preserving* (https://ucanr.edu/sites/default/files/2017-10/272285.pdf)
