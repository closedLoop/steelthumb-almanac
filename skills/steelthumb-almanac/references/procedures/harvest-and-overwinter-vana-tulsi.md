---
type: Procedure
title: 'Harvest and Overwinter Vana Tulsi (Ocimum gratissimum)'
description: Multi-cut tropical perennial vs seasonal temperate leaf harvests, eugenol-rich drying and Thai culinary preparation, and pre-frost container overwintering indoors.
status: draft
sources:
  - id: icraf_vana
    title: 'CIFOR-ICRAF Agroforestree Database 4.0 — Ocimum gratissimum (Orwa et al. 2009)'
    resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF'
  - id: nparks_gardenwise
    title: 'NParks Gardenwise Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)'
    resource: 'https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf'
  - id: strictly_vana
    title: 'Strictly Medicinal Seeds — Tulsi, Vana (Ocimum gratissimum) Organic'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/'
  - id: rutgers_bdm
    title: 'Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse'
    resource: 'https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/vana-tulsi.md
  claims:
    - id: harvest-vana-foliage-cadence
      kind: recommendation
      statement: 'Harvest healthy leaves selectively during temperate summers or execute 2–5 clean whole-shoot cuts per year in perennial tropical stands (cutting when up to ~75% of branches initiate bloom if distilling peak essential oil).'
      quantity:
        property: perennial_annual_cuts
        unit: cut/yr
        min: 2
        max: 5
      evidence:
        - source_id: icraf_vana
          relation: supports
        - source_id: strictly_vana
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
    - id: overwinter-vana-container
      kind: recommendation
      statement: 'Outside freeze-free USDA Zones 10–12, lift or grow Vana tulsi in at least 4 L (1 gal) fast-draining containers before autumn frost, move indoors to bright direct window light, rotate pots periodically, reduce winter watering, and quarantine away from susceptible basils while monitoring sap-feeding pests.'
      quantity:
        property: overwinter_container_volume
        unit: L
        min: 4
        max: 12
      evidence:
        - source_id: strictly_vana
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: rutgers_bdm
          relation: qualifies
---

This procedure guides foliar harvesting, preparation, and frost-avoidant container overwintering for [Vana tulsi](../crops/vana-tulsi.md) (*Ocimum gratissimum*).

## Purpose and Context

Because Vana tulsi acts as a long-lived perennial in warm frost-free climates (`5–10 years` productive stand life in tropical Vietnam per ICRAF) yet dies back in freezing winters[^icraf_vana][^strictly_vana], temperate growers maximize yields by stripping or lightly tipping aromatic leaves summer-long while moving woody crowns indoors ahead of cold snaps[^strictly_vana].

## Harvest & Utilization

<a id="harvest-vana-foliage-cadence"></a>
1. **Tailor cut intensity to your climate (`2–5 cuts/yr` perennial vs light summer picking):**
   - *Tropical / greenhouse perennials:* ICRAF documents `2–3` field cuts annually in northern seasonal tropics and `4–5 cuts/yr` in warmer southern regions, timing full essential-oil cuts when roughly `75%` of branches show bloom (while warning very frequent `10–12 day` shearing sharply cuts annual green yield compared with fuller-recovery cutting cycles)[^icraf_vana].
   - *Temperate summer gardens:* Harvest clean, mature broad leaves and selective side shoots incrementally rather than hard-coppicing young outdoor plants mid-summer so the shrub maintains vigor and woody overwintering structure[^strictly_vana].
2. **Kitchen and tea preparation:** Dry shade-cured leaves in thin layers with brisk air flow for bold, warming clove-tea infusions (or blend sparingly with sweeter [Kapoor / Temperate tulsi](../crops/kapoor-temperate-tulsi.md)). Fresh broad leaves are traditionally flash-fried in Thai savory cooking alongside garlic, chiles, and meat, or steeped in coastal/West African broths[^nparks_gardenwise]. Use light initial portions when testing an unfamiliar seed line until clove vs herbal notes confirm true eugenol flavor[^icraf_vana].

## Indoor Overwintering Protocol

<a id="overwinter-vana-container"></a>
3. **Pot and house in `>= 4 L` (`1 gal`) pots before first frost:** Outside USDA Zones `10–12` (note isolated anecdotal southern US reports of heavy mulch saving crowns through mild freezes are unreliable in colder climates), dig outdoor crowns with an intact soil ball or maintain flagship plants year-round in well-drained `1–3 gal` (`~4–12 L`) containers blended with grit/LECA and compost[^strictly_vana][^nparks_gardenwise]. Bring pots indoors before night temperatures drop to frost.
4. **Winter light, rotation, water, and pest quarantine:** Place overwintered plants in your brightest direct sunny window or under supplemental full-spectrum lighting (`>= 6 hr` effective light), rotating pots every few days if light enters from one side[^strictly_vana][^nparks_gardenwise]. Cut back water sharply during slow winter days—never leave roots wet or chilled—and quarantine incoming fall plants for at least `10 days` away from indoor sweet basils while inspecting undersides for latent *Peronospora belbahrii*, aphids, mealybugs, and spider mites (wash foliage or treat heavy flare-ups cleanly with dilute castile soap or neem oil)[^nparks_gardenwise][^rutgers_bdm]. In spring after frost passes, root fresh stem cuttings from the overwintered shrub to multiply clean outdoor clones[^nparks_gardenwise].

---
[^icraf_vana]: [CIFOR-ICRAF Agroforestree Database 4.0 — *Ocimum gratissimum* PDF](https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF)
[^nparks_gardenwise]: [NParks *Gardenwise* Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)](https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf)
[^strictly_vana]: [Strictly Medicinal Seeds — Tulsi, Vana (*Ocimum gratissimum*)](https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/)
[^rutgers_bdm]: [Rutgers Plant & Pest Advisory — Controlling Basil Downy Mildew in the Greenhouse](https://plant-pest-advisory.rutgers.edu/controlling-basil-downy-mildew-in-the-greenhouse/)
