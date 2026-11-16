---
type: Procedure
title: 'Hand-Pollinate Atemoya Flowers (Annona x atemoya)'
description: 'Protogynous dichogamy flower reading, cultivar dependency (Gefner vs African Pride and Bradley), morning brushwork boosting set from 0-3% to ~50%, and nitidulid pheromone bait integration.'
status: draft
sources:
  - id: ifas-hs64
    title: 'UF/IFAS EDIS HS64: Atemoya Growing in the Florida Home Landscape'
    resource: https://journals.flvc.org/edis/en/article/download/116069/114252
  - id: ifas-eny834
    title: 'UF/IFAS EDIS ENY-834: Insect and Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: pmc-atemoya-chem
    title: 'Al Kazman et al. (2020): Phytochemistry, Esters, and Toxicity of Annona atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/atemoya.md
  claims:
    - id: atemoya-protogynous-dichogamy-note
      kind: descriptive
      statement: 'Atemoya flowers display protogynous dichogamy: flowers open on Day 1 morning through afternoon in a sticky receptive female stage before shifting into the male pollen-shedding stage during afternoon/evening of Day 2 (note: UF/IFAS HS64 prose contains an editorial slip printing "protandry" despite its own Table 3 and ENY-834 confirming Day 1 female -> Day 2 male sequence).'
      applicability:
        conditions: 'Subtropical spring-summer bloom waves (March-September in South Florida).'
      evidence:
        - source_id: ifas-hs64
          relation: qualifies
          locator: 'Table 3 Day 1 morning female vs Day 2 afternoon male timing (and p. 6 protandry prose typo)'
        - source_id: ifas-eny834
          relation: supports
          locator: 'Protogynous flower biology and beetle pollination'
    - id: atemoya-hand-set-rate
      kind: recommendation
      statement: 'For African Pride, Bradley, or low-beetle orchards where natural set runs 0 to 3%, collect fresh Day-2 afternoon pollen (or chill overnight in a clean dry container) and brush gently onto all faces of newly opened Day-1 female cones from sunrise to 11:00 AM, boosting fruit set to approximately 50%; Gefner typically does not require mandatory hand pollination in humid South Florida.'
      applicability:
        conditions: 'Orchards with scarce nitidulid beetles, except self-setting Gefner blocks in humid climates.'
      quantity:
        property: hand_pollinated_fruit_set
        unit: percent
        value: 50
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: '0-3% open set vs ~50% sunrise-11 AM hand-brush set; Gefner self-setting exception'
        - source_id: ifas-garden-annona
          relation: supports
          locator: 'Cultivar hand-pollination guidance'
    - id: atemoya-nitidulid-pheromone-baits
      kind: recommendation
      statement: 'Preserve resident sap beetles (Carpophilus mutilatus and allied Nitidulidae) by avoiding broad-spectrum canopy insecticides at bloom and excluding ants; Florida research shows nitidulid aggregation pheromone bait stations lift open fruit set from 5% to 10-38%.'
      applicability:
        conditions: 'Commercial and home orchards leveraging natural beetle pollinators.'
      quantity:
        property: nitidulid_baited_fruit_set
        unit: percent
        min: 10
        max: 38
      evidence:
        - source_id: ifas-eny834
          relation: supports
          locator: 'Carpophilus mutilatus biology and 5% -> 10-38% pheromone-baited fruit set'
---
# Hand-Pollinate Atemoya Flowers

Follow this cultivar-calibrated dichogamy and pollination protocol for [Atemoya](../crops/atemoya.md) to eliminate misshapen fruit and maximize symmetric carpel set.

<a id="atemoya-protogynous-dichogamy-note"></a>
## 1. Decode Protogynous Dichogamy (and Know Your Cultivar)

Like cherimoya and sugar apple, atemoya is **protogynous** — female stigma organs mature **before** male anthers shed pollen on each flower:[^ifas-hs64][^ifas-eny834]
- **Day 1 (Female Stage):** Thick green triangular outer petals crack open slightly in morning–afternoon, exposing a moist, glistening white central cone receptive to pollen.[^ifas-hs64]
- **Day 2 (Male Stage):** Petals flare wider (`~1.5–2.5 cm` gap) late afternoon through evening as powdery pollen falls from hundreds of anthers around the base.[^ifas-hs64] *(Editorial check: UF/IFAS `HS64` Table 3 accurately maps this female-then-male schedule even though one paragraph on p. 6 accidentally prints the word `"protandry"` — always follow the Table 3 female-Day-1 -> male-Day-2 sequence.)*[^ifas-hs64]
- **Cultivar exception:** In humid South Florida (`≥70% RH`, `22–32 °C`), **`'Gefner'`** sets consistent symmetrical yields **without mandatory hand pollination**, whereas **`'African Pride'` (`'Kaller'`), `'Bradley'`, and `'Pink's Mammoth'`** produce sparse (`0–3%`) or crooked set unless beetles or human brushes intervene.[^ifas-hs64][^pmc-atemoya-chem]

<a id="atemoya-hand-set-rate"></a>
## 2. Collect Male Pollen & Hand-Brush in Morning Coolth

1. **Evening pollen harvest (~16:00–18:00):** Pick partially opened Day-2 male-stage flowers just before or as anthers start releasing pollen onto a sheet of smooth paper or into a clean glass vial.[^ifas-hs64]
2. Hold pollen dry overnight in a cool room or lightly chilled refrigerator container (`~4–15 °C`, avoiding wet condensation droplets that burst pollen grains).[^ifas-hs64]
3. **Morning brushwork (sunrise to 11:00 AM):** Work while ambient humidity is still high (`>=70% RH` ideal) and before mid-day heat dries Day-1 female stigmas.[^ifas-hs64]
4. Dip a soft slender watercolor/camel-hair brush into fresh pollen, slide gently between partially ajar Day-1 petals, and **twirl lightly across all sides** of the stigmatic cone so every ovule ring sets symmetrically — unilateral pollen transfer yields small crooked fruit.[^ifas-hs64]
5. Repeat across major flush waves; UF/IFAS records morning hand brushwork jumping set from **0–3% up to ~50%**.[^ifas-hs64][^ifas-garden-annona] Thin double/excess fruit per twig down to one healthy specimen to prevent limb breakage.

<a id="atemoya-nitidulid-pheromone-baits"></a>
## 3. Conserve and Attract Nitidulid Sap Beetles

1. Tiny sap beetles (*Nitidulidae*, especially ***Carpophilus mutilatus***) shelter inside fleshy flowers and transfer sticky pollen while feeding on petal exudates.[^ifas-eny834]
2. Suspend broad-spectrum foliar insecticides during bloom and apply trunk sticky bands if ants patrol flowers.[^ifas-hs64][^ifas-eny834]
3. Commercial and homestead blocks may deploy **nitidulid aggregation pheromone bait stations** (`ENY-834`), which lifted open-pollinated set from **5% to 10–38%** in Florida trials alongside decaying fruit attractants.[^ifas-eny834]

## References

[^ifas-hs64]: Crane et al. (2005), UF/IFAS EDIS HS64 — Atemoya Growing in the Florida Home Landscape (https://journals.flvc.org/edis/en/article/download/116069/114252)
[^ifas-eny834]: UF/IFAS EDIS ENY-834 — Insect and Mite Management in *Annona* spp. (https://journals.flvc.org/edis/en/article/download/116101/114280/167090)
[^ifas-garden-annona]: UF/IFAS Gardening Solutions — Atemoya (https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/)
[^pmc-atemoya-chem]: Al Kazman et al. (2020), *Molecules* — Phytochemistry and Toxicity of *Annona atemoya* (https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/)
