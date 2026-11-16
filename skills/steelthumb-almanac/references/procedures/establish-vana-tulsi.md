---
type: Procedure
title: 'Establish Vana Tulsi (Ocimum gratissimum)'
description: Light-dependent indoor seed starting, fast water rooting of stem cuttings, wide shrub spacing after frost, and structural pruning restraint for perennial clove basil.
status: draft
sources:
  - id: strictly_vana
    title: 'Strictly Medicinal Seeds — Tulsi, Vana (Ocimum gratissimum) Organic'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/'
  - id: icraf_vana
    title: 'CIFOR-ICRAF Agroforestree Database 4.0 — Ocimum gratissimum (Orwa et al. 2009)'
    resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF'
  - id: nparks_gardenwise
    title: 'NParks Gardenwise Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)'
    resource: 'https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf'
  - id: rhs_gratissimum
    title: 'RHS — Ocimum gratissimum Plant Details'
    resource: 'https://www.rhs.org.uk/plants/122358/ocimum-gratissimum/details'
  - id: ut_sp810c
    title: 'UT Extension SP 810-C — Producing Basils in Tennessee'
    resource: 'https://solutions.tennessee.edu/?view_pub_pdf=2284'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/vana-tulsi.md
  claims:
    - id: establish-vana-warm-sow-cuttings
      kind: recommendation
      statement: 'Propagate Vana tulsi indoors ahead of last frost either by pressing seed onto evenly moist, warm, well-drained surface mix without deep covering (light-dependent germination) or by rooting soft stem-tip cuttings in clean water in roughly 7 days.'
      quantity:
        property: cutting_rooting_duration
        unit: d
        value: 7
      evidence:
        - source_id: strictly_vana
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: ut_sp810c
          relation: supports
    - id: establish-vana-spacing-site
      kind: recommendation
      statement: 'Transplant outdoors after frost into full sun (6+ hr daily) and friable, slightly acidic, sharply drained soil rich in compost, spacing plants 40–90 cm (16–36 in) apart according to expected single-season vs multi-year shrub canopy size.'
      quantity:
        property: plant_spacing
        unit: cm
        min: 40
        max: 90
      evidence:
        - source_id: icraf_vana
          relation: supports
        - source_id: strictly_vana
          relation: supports
        - source_id: nparks_gardenwise
          relation: supports
        - source_id: rhs_gratissimum
          relation: qualifies
    - id: establish-vana-minimal-pinching
      kind: recommendation
      statement: 'Allow young Vana tulsi plants to develop strong woody branching architecture naturally rather than pinching heavily early in short temperate seasons, because excessive late pinching further delays slow flower initiation.'
      evidence:
        - source_id: strictly_vana
          relation: supports
---

This procedure covers seed starting, stem-cutting cloning, frost-free field siting, spacing, and early branch management for [Vana tulsi](../crops/vana-tulsi.md) (*Ocimum gratissimum*). For contrasting annual/holy-basil protocols, see [Holy basil](../crops/holy-basil.md) and [Kapoor / Temperate tulsi](../crops/kapoor-temperate-tulsi.md).

## Purpose and Prerequisites

Because *O. gratissimum* builds a much larger perennial woody shrub than annual basils and requires long warm seasons (`136+ days`) even to flower[^icraf_vana], cool-climate gardeners gain the largest leaf harvests by starting transplants indoors early or overwintering rooted cuttings[^strictly_vana][^nparks_gardenwise].

- **Rootzone prep:** Blend rich compost with coarse mineral grit or LECA/perlite (`1:1` compost plus draining aggregate in Singapore container media) into fertile, slightly acidic, moisture-retentive yet sharply drained beds or large pots; never plant into stagnant wet hollows[^nparks_gardenwise].

## Establishment Steps

<a id="establish-vana-warm-sow-cuttings"></a>
1. **Surface-sow seed early or root stem-tip cuttings (~`7 d`):** Scatter and gently press *O. gratissimum* seed onto damp potting medium without burying, keeping seed lightly exposed to light, warm, and consistently moist until germination (`~6–8` weeks ahead of last frost indoors)[^strictly_vana][^ut_sp810c]. When vegetative stock plants are already available, snip non-flowering soft stem tips and place lower stripped nodes in clean water—Wilson Wong reports *Ocimum* stem-tip cuttings strike clean white roots in roughly a week (`~7 d`) before potting on into friable mix[^nparks_gardenwise].

<a id="establish-vana-spacing-site"></a>
2. **Transplant post-frost with shrub spacing (`40–90 cm`):** Set hardened transplants into the garden only once frost danger ends and nights stabilize warm[^ut_sp810c]. Site in full sun (`>= 6 hr` daily) and allocate wide elbow room: `40 × 50 cm` (`16 × 20 in`) works for intensively cut essential-oil plots in Vietnam[^icraf_vana], while Strictly Medicinal recommends `60–90 cm` (`2–3 ft`) spacing in gardens to accommodate `1.2–1.5 m` (`4–5 ft`) annual spreads (up to `1.5–2.5 m` × `1–1.5 m` in tropical/RHS multi-year shrubs)[^strictly_vana][^rhs_gratissimum][^nparks_gardenwise]. Wide spacing also speeds morning dew drying across broad, slightly hairy leaves[^nparks_gardenwise].

<a id="establish-vana-minimal-pinching"></a>
3. **Favor natural woody framing over aggressive pinching:** Unlike fast-bolting *O. × africanum*, Vana tulsi benefits from looser pruning restraint during its first summer. Richo Cech specifically observes that Vana grows larger, healthier foliage and becomes remarkably productive when *not* pinched back constantly like sweet basil, and notes that heavy pruning delays flowering even further where summers are brief[^strictly_vana]. Water regularly during dry spells without leaving pots standing in saturated saucers[^nparks_gardenwise].

## Follow-up Checks

- **Wind exposure:** Taller first-year shrubs (`1.2–1.5 m`) top-heavy with broad leaves can lean in thunderstorms; choose wind-sheltered sunny exposures or plant along sunlit hedges[^icraf_vana][^strictly_vana].

---
[^strictly_vana]: [Strictly Medicinal Seeds — Tulsi, Vana (*Ocimum gratissimum*)](https://strictlymedicinalseeds.com/product/tulsi-vana-ocimum-gratissimum-seeds-organic/)
[^icraf_vana]: [CIFOR-ICRAF Agroforestree Database 4.0 — *Ocimum gratissimum* PDF](https://apps.worldagroforestry.org/treedb/AFTPDFS/Ocimum_gratissimum.PDF)
[^nparks_gardenwise]: [NParks *Gardenwise* Vol. 51 (Aug 2018) — Wilson Wong: Basil Basics (pp. 32–33)](https://www.nparks.gov.sg/sbg/research/publications/-/media/sbg/gardenwise/gw_pdf_2010-2019/gw_2018_vol_51_08aug.pdf)
[^rhs_gratissimum]: [RHS — *Ocimum gratissimum* Plant Details](https://www.rhs.org.uk/plants/122358/ocimum-gratissimum/details)
[^ut_sp810c]: [UT Extension SP 810-C — Producing Basils in Tennessee](https://solutions.tennessee.edu/?view_pub_pdf=2284)
