---
type: Procedure
title: 'Establish and Care for Sapodilla (Manilkara zapota)'
description: >-
  Propagule selection, invasiveness compliance, sandy/rockland/mound planting, August nitrogen
  cutoff, iron chlorosis correction, and wind-hardy canopy training for Manilkara zapota.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sapodilla.md
  claims:
    - id: establish-sapodilla-propagule-invasiveness
      kind: recommendation
      statement: >-
        Confirm local planting eligibility first (noting UF/IFAS classifies Manilkara zapota as
        invasive in Central and South Florida), select named grafted stock in 3-gal containers
        without circling taproots (veneer/cleft grafts in FL vs air-layers or Mimusops hexandra
        inarching in Asia), and include a compatible pollinizer when planting self-incompatible clones.
      evidence:
        - source_id: ifas_assessment_sapodilla
          relation: supports
          locator: Conclusions by Zone (Central & South Florida Invasive status)
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.1, p.3 (Invasive status, Propagation, Self-incompatibility, Container selection)
        - source_id: morton_sapodilla
          relation: qualifies
          locator: Section Propagation (India M. hexandra & Philippines marcotting vs FL grafting)
        - source_id: ctahr_fn49
          relation: qualifies
          locator: Table 1 (Broad propagation rating across tropical literature)
    - id: establish-sapodilla-site-planting-mound
      kind: recommendation
      statement: >-
        Site trees in full sun >=7.6 m (25 ft) from structures in yards (9-13.5 m in orchards)
        with grass cleared in a 0.9-3.1 m (3-10 ft) ring; dig holes 3-4x wider and 3x deeper than
        the pot (breaking calcareous bedrock or building a 0.6-0.9 m high mound on shallow water
        tables), set the media top level or slightly high, and maintain a 0.6-1.5 m mower-free ring.
      quantity:
        property: planting hole width multiplier relative to container
        min: 3.0
        max: 4.0
        unit: x container diameter
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.3-5 (Spacing, Planting in Sandy/Rockland/Mound soils, Lawn Care)
        - source_id: morton_sapodilla
          relation: supports
          locator: Section Culture (30-45 ft commercial spacing & drainage)
        - source_id: nparks_sapodilla
          relation: supports
          locator: Maintenance Remarks (Drainage required despite drought/salt tolerance)
    - id: establish-sapodilla-nutrition-n-cutoff
      kind: recommendation
      statement: >-
        Feed young trees 113-227 g (0.25-0.5 lb) of 6-6-6-2 or 8-3-9 with slow-release organic N
        4-6 times/yr scaling to 1.8-2.0 kg (4.0-4.5 lb) 2-3 times/yr by year 7+, stop all nitrogen
        applications after August to preserve spring flowering, apply soil FeSO4 on acid sand or Fe
        chelate drenches (June-September) on high-pH limestone, and water mature trees only during
        prolonged drought.
      quantity:
        property: mature tree NPK fertilization cessation month
        value: 8
        unit: month (August cutoff)
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.4-5 & Tables 2-3 (August N cutoff, Fe drench vs spray, irrigation taper)
        - source_id: morton_sapodilla
          relation: supports
          locator: Section Culture (FL 4-7-5-3 limestone & Indian N-P-K yield gains)
    - id: establish-sapodilla-training-height
      kind: recommendation
      statement: >-
        Head back leggy young trees and pinch 2.5-5 cm (1-2 in) from ~0.9 m (3 ft) shoots once or
        twice between spring and summer while removing narrow-angled crotches that split under fruit
        loads; selectively thin upper limbs back to crotches postharvest to cap height at
        3.7-4.6 m (12-15 ft) without stripping lower productive branches unless touching soil.
      quantity:
        property: maximum managed canopy height
        min: 3.7
        max: 4.6
        unit: m
      evidence:
        - source_id: edis_sapodilla
          relation: supports
          locator: HS1 p.2, p.5-6 (Wind Stress height limit & Tree training and pruning)
sources:
  - id: edis_sapodilla
    resource: https://journals.flvc.org/edis/en/article/download/116064/114247
  - id: ifas_assessment_sapodilla
    resource: https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
  - id: morton_sapodilla
    resource: https://hort.purdue.edu/newcrop/morton/sapodilla.html
  - id: nparks_sapodilla
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
---

# Establish and Care for Sapodilla (*Manilkara zapota*)

This procedure applies to [Sapodilla](../crops/sapodilla.md) (*Manilkara zapota*, Sapotaceae) site preparation, clonal propagation, progressive fertilization, and wind-resilient canopy training.

## 1. Eligibility Check, Clonal Stock & Pollination Pairing

<a id="establish-sapodilla-propagule-invasiveness"></a>
1. **Verify regional invasive regulations**: In Central and South Florida counties (including Miami-Dade, Broward, Palm Beach, Collier, Lee, and Monroe Keys), UF/IFAS classifies *Manilkara zapota* as **Invasive and not recommended for planting**; plant only where permitted and avoid seed escape into natural areas[^ifas_assessment_sapodilla][^edis_sapodilla].
2. **Choose grafted/layered clones rather than rootbound pots or random seed**:
   - Inspect `11 L` (`3 gal`) nursery stock (`0.9–1.2 m` tall) for uninjured bark and ensure the taproot has not spiraled along the pot wall (`root bound`); seedlings take `5–8+ yr` and yield variable fruit[^edis_sapodilla][^morton_sapodilla].
   - In humid subtropical Florida, use **late-summer/early-fall side-veneer grafting, cleft grafting, or chip budding** onto year-old sapodilla seedlings (wrapping the scion completely in grafting tape; Florida trials found air-layering ineffective)[^edis_sapodilla]. In India and the Philippines, nurseries routinely inarch onto *Mimusops hexandra* rootstocks or air-layer (`marcotting`), fruiting in `~2 yr`[^morton_sapodilla][^nparks_sapodilla][^ctahr_fn49].
3. **Provide cross-pollination where needed**: Because some sapodilla clones are self-incompatible and isolated trees drop bloom without setting, plant a second compatible cultivar or grafted limb nearby (`'Prolific'`, `'Brown Sugar'`, `'Tikal'`, `'Alano'`, `'Hasyá'`) unless a proven self-fertile selection is confirmed locally[^edis_sapodilla][^morton_sapodilla].

## 2. Site Preparation, Drainage Mounds & Early Watering

<a id="establish-sapodilla-site-planting-mound"></a>
1. **Site for full sun, cold protection, and coastal tolerance**: Select the warmest full-sun spot at least `7.6 m` (`25 ft`) from structures or neighboring trees (`9–13.5 m` commercial row spacing)[^edis_sapodilla][^morton_sapodilla]. Sapodilla tolerates sea-salt spray and soil salinity up to `ECe 14.20 dS/m`, yet young stems under `0 to -1 °C` (`30–32 °F`) require sand banking or burlap wrapping[^edis_sapodilla][^morton_sapodilla].
2. **Excavate wide and accommodate bedrock or high water tables**:
   - Strip a `0.9–3.1 m` (`3–10 ft`) sod ring and dig a hole `3–4×` the pot diameter and `3×` deep, breaking hard oolitic limestone with a pick/auger or blending optional compost/topsoil `<=1:1` with excavated soil (never layer pure compost below roots)[^edis_sapodilla].
   - Where the water table lies within `~2.1 m` (`7 ft`), build a `0.6–0.9 m` high × `1.2–3.1 m` (`2–3 × 4–10 ft`) wide mound of native soil before digging; set container media level with or slightly above grade[^edis_sapodilla].
   - Stake only loosely with cotton/natural twine (never wire or nylon) and water every other day for week 1, `1–2×/wk` for months `1–2`, then weekly during `>=5-day` dry spells through year 3[^edis_sapodilla].
3. **Protect trunks and roots from lawn care**: Keep a grass-free `0.6–1.5 m` (`2–5 ft`) clearance ring and keep `5–15 cm` (`2–6 in`) wood-chip mulch pulled `20–30 cm` (`8–12 in`) away from the bark; never bump trunks with trimmers or run timed turf sprinklers over mature roots[^edis_sapodilla].

## 3. Nutrition Scaling, August Nitrogen Cutoff & Iron Drenches

<a id="establish-sapodilla-nutrition-n-cutoff"></a>
1. **Scale N-P-K-Mg gradually and stop N after August**: Once newly planted shoots push, apply `113–227 g` (`0.25–0.5 lb`) of `6-6-6-2` or `8-3-9` (`20–30%` organic N) `4–6 times/yr` in year 1 (`0.7–1.4 kg/yr`), stepping up gradually to `1.8–2.0 kg` (`4.0–4.5 lb`) `2–3 times/yr` (`7.3–8.2 kg/yr`) from year 7 onward; apply `2–6` warm-season Zn/Mn/B/Mo foliar sprays (`April–September`)[^edis_sapodilla]. **Do not apply any nitrogen fertilizer after August**, because late N triggers winter vegetative growth that depresses spring flowering[^edis_sapodilla].
2. **Treat iron chlorosis via soil, not leaves**: Sapodilla resists limestone chlorosis better than many fruit trees, but if interveinal yellowing with green veins develops, apply dry ferrous sulfate (`7–28 g` / `0.25–1 oz`, `2–4×/yr`) watered into acid/neutral sand, or drench soil around the trunk with chelated iron (`June–September`; `14–113 g` / `0.5–4 oz/yr` scaling with age) on alkaline limestone—foliar iron sprays are ineffective[^edis_sapodilla].
3. **Taper irrigation after year 3**: From year 4 onward, water only during prolonged severe dry spells (flowering-to-harvest drought lowers fruit size, whereas frequent irrigation causes tree decline)[^edis_sapodilla][^morton_sapodilla].

## 4. Training Young Limbs & Capping Mature Height

<a id="establish-sapodilla-training-height"></a>
1. **Build wide, hurricane-strong crotches early**: Head back unbranched whips to force low lateral buds, pinch `2.5–5 cm` (`1–2 in`) off vigorous `~0.9 m` (`3 ft`) shoots once or twice between spring and summer to compact canopy spread, and prune off narrow V-crotch limbs prone to splitting under heavy crops[^edis_sapodilla].
2. **Maintain a `3.7–4.6 m` (`12–15 ft`) orchard ceiling**: After harvest, selectively cut tall upper branches back to lateral crotches to limit wind-throw risk and keep harvesting/scouting within reach, leaving lower fruiting skirts intact unless touching soil[^edis_sapodilla]. Top-working undesired bearing cultivars can be done by stumping to `~1 m` (`3 ft`), whitewashing the trunk, and veneer-grafting new `>=13 mm` (`0.5 in`) shoots[^edis_sapodilla][^morton_sapodilla].

[^edis_sapodilla]: Balerdi, C.F., Crane, J.H., & Maguire, I. (rev. Oct 2005), *Sapodilla Growing in the Florida Home Landscape*, UF/IFAS Extension HS1 (MG057), https://journals.flvc.org/edis/en/article/download/116064/114247
[^ifas_assessment_sapodilla]: UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas, *Manilkara zapota*, https://assessment.ifas.ufl.edu/assessments/manilkara-zapota/
[^morton_sapodilla]: Morton, J.F. (1987), *Sapodilla*, Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/sapodilla.html
[^nparks_sapodilla]: Singapore NParks Flora & Fauna Web, *Manilkara zapota*, https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3014
[^ctahr_fn49]: Love, K. et al. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
