---
type: Procedure
title: 'Pollinate, Prune, and Troubleshoot Soursop'
description: Managing protogynous dichogamy with hand-pollination for symmetrical fruit set, canopy height control, and discriminating seed borers, anthracnose, mealybugs, and bronzing mites on Annona muricata.
status: draft
sources:
  - id: ctahr-fn22
    title: 'UH-CTAHR Cooperative Extension: Soursop (F&N-22, June 2011)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-hs1372
    title: 'UF/IFAS Extension EDIS HS1372: Hand Pruning and Training of Tropical and Subtropical Fruit Trees (2020)'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: nparks-muricata
    title: 'NParks Flora&FaunaWeb Singapore: Annona muricata L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/soursop.md
  claims:
    - id: pollinate-soursop-humidity
      kind: recommendation
      statement: Perform hand pollination with a soft brush during humid early-morning or cooler-evening female receptivity (around 21 to 26 °C and ~80% RH) rather than relying on scant beetles during hot dry spells (27 to 32 °C at 30% RH), because uniform carpel fertilization increases fruit weight and eliminates bent, lopsided fruit.
      applicability:
        conditions: Trees producing few or deformed fruit under natural open pollination.
      quantity:
        property: pollination-optimal-relative-humidity
        unit: '%'
        value: 80
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 pollination section comparing 70s °F / 80% RH vs 80-90 °F / 30% RH and paintbrush cross-pollination
        - source_id: ifas-eny834
          relation: supports
          locator: p. 1-2 nitidulid beetle behavior and poor fruit set when pollinators are low
    - id: pollinate-soursop-canopy-prune
      kind: recommendation
      statement: Maintain soursop canopy height at 1.8 to 3.7 m (6 to 12 ft) through annual selective thinning cuts and removal of roughly one-third of prior-year growth at spring bud break, leaving the branch collar intact and sanitizing tools between diseased cuts with 1 to 3 pine-oil disinfectant.
      applicability:
        conditions: Mature trees exceeding reach for hand pollination, fruit bagging, and anthracnose airflow.
      quantity:
        property: maintenance-tree-height
        unit: m
        min: 1.8
        max: 3.7
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 top trees at 6 ft (1.8 m) to ease spraying, pollination, and picking
        - source_id: ifas-hs1372
          relation: supports
          locator: p. 3-6 recommended 8-12 ft (2.4-3.7 m) height for soursop, branch collar preservation, 1:3 pine-oil disinfection
        - source_id: ifas-garden-annona
          relation: supports
          locator: Prune ~1/3 previous year growth in early March
    - id: diagnose-soursop-pests
      kind: descriptive
      statement: 'Distinguish soursop fruit and stem damage by inspecting key signs: circular 2 mm emergence tunnels surrounded by blackened internal decay indicate Annona seed borers (preventable by bagging fruitlets under 1.5 cm wide, though bags can increase mealybugs); blossom/tip blackening in rain indicates anthracnose; cottony clusters in crevices indicate pink hibiscus mealybug; and bronzed, fissured unripe skin indicates mite feeding (Brevipalpus phoenicis).'
      applicability:
        conditions: Field scouting from petal fall through fruit enlargement and dry-to-wet season transitions.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2-3 Bephrata maculicollis seed borer, Cerconota anonella moth, and anthracnose flower/fruit drop
        - source_id: ifas-eny834
          relation: supports
          locator: p. 2-4 B. cubensis 1.5-5.5 cm oviposition window, 2 mm exit tunnel, Maconellicoccus hirsutus, Brevipalpus phoenicis bronzing up to 85% surface
        - source_id: nparks-muricata
          relation: supports
          locator: Colletotrichum gloeosporioides anthracnose in wet humidity and Corticium brown stem rot sanitation
---

# Pollinate, Prune, and Troubleshoot Soursop

Return to crop overview: [Soursop crop profile](../crops/soursop.md).

## 1. Protogynous Dichogamy & Hand-Pollination Workflow

<a id="pollinate-soursop-humidity"></a>
Soursop bears plump yellow-green cauliflorous flowers along the trunk, heavy limbs, and shoots[^nparks-muricata]. Like all edible *Annona* species, flowers are hermaphroditic yet exhibit **protogynous dichogamy**: the sticky, glistening female stigmas open slightly and become receptive *first*, while the anthers dehisce pollen only later after petals loosen and shed[^ifas-eny834].

1. **Recognize the limiting conditions:** In warm dry weather (27–32 °C / 80–90 °F at ~30% RH), stigmatic fluid dries out before pollen arrives, causing severe blossom drop[^ctahr-fn22]. Cool-humid morning/evening periods (21–26 °C / 70s °F near 80% RH) extend receptivity and favor sap-beetle (*Nitidulidae*) visitation[^ctahr-fn22][^ifas-eny834].
2. **Collect male-stage pollen:** Gather maturing male-phase flowers (petals loosening and yellowing) in late afternoon/evening onto dry paper in an airy box overnight so stamens shed cleanly[^ifas-eny834].
3. **Pollinate female-stage blooms:** Next morning while air humidity remains elevated, pick pollen up with a fine soft paintbrush and swirl it thoroughly across the exposed central cone of slightly parted female-phase flowers[^ctahr-fn22]. Because each soursop carpel corresponds to an ovule, complete pollen coverage across the stigmatic dome prevents lopsided, curved, or undersized fruit[^ctahr-fn22].

## 2. Canopy Training & Sanitation Pruning

<a id="pollinate-soursop-canopy-prune"></a>
Unpruned trees climb toward 8–10 m, pushing flowers out of reach and shading out lower fruiting wood[^ifas-hs1372][^nparks-muricata].
- **Train height to 1.8–3.7 m:** Hawaii CTAHR notes topping around 1.8 m (6 ft) for effortless reach[^ctahr-fn22], whereas UF/IFAS EDIS recommends maintaining soursop at 2.4–3.7 m (8–12 ft)[^ifas-hs1372]. Because flowers arise on year-old wood, mature trunks, and current flushes, remove roughly one-third of prior-season extension growth at spring bud break while avoiding whole-branch stubs[^ifas-garden-annona][^ifas-hs1372].
- **Protect the branch collar & sanitize tools:** Use three-step thinning cuts on limbs thicker than 5 cm to avoid bark tearing, leave the swollen branch collar intact, and disinfect blades between diseased limbs using one part pine-oil disinfectant to three parts water[^ifas-hs1372].
- **Burn brown stem-rot wood:** Cut out and burn branches killed by dry-season brown stem rot (*Corticium* sp.) before monsoon rains return[^nparks-muricata].

## 3. Diagnostic Triage for Fruit & Canopy Damage

<a id="diagnose-soursop-pests"></a>
Inspect developing fruit weekly rather than spraying blindly:

- **2 mm clean emergence hole + blackened internal decay:** Likely *Annona* seed borer wasp (*Bephrata/Bephratelloides* spp.) or fruit-borer moth (*Cerconota anonella*)[^ctahr-fn22][^ifas-eny834]. Wasps target young fruit 1.5–5.5 cm wide (3–7 weeks post-bloom) while seeds are still soft[^ifas-eny834]. Bag individual set fruitlets early in perforated paper or mesh bags, checking inside occasionally because bagging excludes predators and can trigger mealybug flare-ups[^ifas-eny834].
- **Blackened blossoms, mummified fruitlets & tip rot in rainy weather:** Anthracnose (*Colletotrichum gloeosporioides*) thriving in stagnant wet foliage[^ctahr-fn22][^nparks-muricata]. Open the canopy by thinning crossed wood and clear fallen mummies promptly.
- **White cottony masses twisting shoot tips or stem ends:** Pink hibiscus mealybug (*Maconellicoccus hirsutus*)—a severe polyphagous pest on soursop—or honeydew sooty mold tended by ants[^ifas-eny834]. Control ant trails on trunks first so encyrtid wasps and ladybird beetles can work[^ifas-eny834].
- **Bronze, scaly, cracked unripe skin:** False spider mite (*Brevipalpus phoenicis*), capable of russeting up to 85% of the unripe fruit rind[^ifas-eny834].

## Footnotes

[^ctahr-fn22]: Love, K., & Paull, R. E. (2011), *Soursop (F&N-22)*, UH–CTAHR Cooperative Extension, [CTAHR PDF](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-hs1372]: Wasielewski, J., Crane, J. H., & Balerdi, C. (2020), *Hand Pruning and Training of Tropical and Subtropical Fruit Trees (HS1372)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/121890/124437).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^nparks-muricata]: NParks Flora&FaunaWeb Singapore, *Annona muricata* L., [NParks](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258).
