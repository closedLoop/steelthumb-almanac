---
type: Procedure
title: 'Hand-Pollinate Cherimoya Flowers (Annona cherimola)'
description: 'Protogynous dichogamy timing, afternoon pre-dehiscence pollen harvest, chilled or paper-bag overnight pollen holding, and morning paintbrush cross-pollination for symmetrical cherimoya set.'
status: draft
sources:
  - id: pmc-cherimoya-progamic
    title: 'Lora et al. (2010): Timing of Protogynous Dichogamy and Hand Pollination in Annona cherimola'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/
  - id: pmc-cherimoya-pollen
    title: 'Lora et al. (2009): Pollen Tetrads, Synchronous Dichogamy, and Flower Biology in Annona cherimola'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2774696/
  - id: ucanr-cherimoya
    title: 'UC ANR Cooperative Extension Ventura County: Cherimoya'
    resource: https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya
  - id: icraf-cherimola
    title: 'ICRAF Agroforestree Database 4.0: Annona cherimola'
    resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cherimoya.md
  claims:
    - id: cherimoya-synchronous-dichogamy
      kind: descriptive
      statement: 'Each cherimoya flower carries roughly 100 fused carpels and up to 200 stamens shedding pollen as tetrads, opening in the female stage around midday on Day 1 and transitioning synchronously within a cultivar to male pollen release roughly 30 hours later around 17:00 to 18:00 on Day 2.'
      applicability:
        conditions: 'Spanish CSIC Malaga field kinetics (cv. Campas) under Mediterranean coastal bloom.'
      quantity:
        property: fused_carpels_per_flower
        unit: count
        value: 100
      evidence:
        - source_id: pmc-cherimoya-pollen
          relation: supports
          locator: 'Carpel (~100), stamen (~200), tetrad, and synchronous dichogamy metrics'
        - source_id: pmc-cherimoya-progamic
          relation: supports
          locator: 'Day 1 midday female opening to Day 2 17:00-18:00 anther dehiscence'
    - id: cherimoya-overnight-pollen-storage
      kind: recommendation
      statement: 'Collect afternoon male-stage or just-opening flowers before anthers scatter, allow anthers to dehisce in paper bags or vials, and store collected pollen overnight (at 4 degrees C in laboratory/commercial protocol, or cool humidified paper-lined vials) for morning pollination at roughly 09:00; warm dry highland days can narrow peak sticky white female receptivity to 6 to 8 hours.'
      applicability:
        conditions: 'Hand pollination whenever natural nitidulid or staphylinid beetle activity is low.'
      quantity:
        property: cold_overnight_pollen_storage_temp
        unit: degC
        value: 4
      evidence:
        - source_id: pmc-cherimoya-progamic
          relation: supports
          locator: 'Afternoon anther collection, 4 C overnight storage, 09:00 hand pollination'
        - source_id: icraf-cherimola
          relation: qualifies
          locator: '6-8 h warm-day white sticky stigma window and moist-paper vial method'
    - id: cherimoya-brush-technique
      kind: recommendation
      statement: 'Coat all sides of the sticky white central female cone gently using a fine soft artist brush every 4 to 5 days through bloom because each carpel fertilizes only one ovule and missed sides yield misshapen lopsided fruit; avoid Annona squamosa pollen on cherimoya, which ICRAF notes gives unsatisfactory set compared with self-cultivar/A. cherimola pollen.'
      applicability:
        conditions: 'Morning hand pollination across successive bloom waves.'
      quantity:
        property: pollination_round_interval
        unit: days
        min: 4
        max: 5
      evidence:
        - source_id: icraf-cherimola
          relation: supports
          locator: '4-5 d pollination interval, multi-side cone brushing, A. squamosa incompatibility note'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'Staphylinid beetle option vs manual morning brushwork'
---
# Hand-Pollinate Cherimoya Flowers

Use this protogynous-dichogamy workflow for [Cherimoya](../crops/cherimoya.md) wherever natural beetle pollinators are sparse or lopsided low-set fruit shows partial carpel fertilization.

<a id="cherimoya-synchronous-dichogamy"></a>
## 1. Read the Two-Day Protogynous Flower Cycle

Each flower holds **~100 fused carpels** surrounded by up to **200 stamens** releasing pollen in sticky **tetrads**, yet male and female phases rarely overlap cleanly on the same clone:[^pmc-cherimoya-pollen]
- **Day 1 — Female stage:** Greenish-cream fleshy petals crack slightly ajar around midday (earlier/tighter in cool coastal air), exposing a glistening, sticky white conical stigma gynoecium for roughly **30 hours** overall in cool coastal Spain — though **peak white sticky receptivity narrows to ~6–8 hours** on warm dry days before browning.[^pmc-cherimoya-progamic][^icraf-cherimola]
- **Day 2 — Male stage:** Petals flare wide and turn creamy white before anthers dehisce roughly **17:00–18:00**, dusting loose pollen onto petals and drying out overnight.[^pmc-cherimoya-progamic][^ucanr-cherimoya]

Notice how California Santa Barbara coastal growers sometimes rely on introduced **rove/trash beetles (*Staphylinidae*)** alongside ant-free trunks, whereas outside native beetle habitats manual brushwork remains the dependable yield driver.[^ucanr-cherimoya]

<a id="cherimoya-overnight-pollen-storage"></a>
## 2. Harvest and Hold Pollen Overnight

1. Pick mature **Day-2 afternoon flowers** whose petals have spread wide just before or at anther dehiscence (approximately **16:30–18:00**).[^pmc-cherimoya-progamic][^ucanr-cherimoya]
2. Place detached flowers in a breathably closed **paper bag** overnight, or shake shedding anthers into a small glass vial/film canister; in commercial Spanish practice, dehiscing anthers are held overnight at **4 °C** (`~15 hours`), while ICRAF field notes add a small strip of damp paper towel in a vial without touching wet droplets to preserve pollen viability.[^pmc-cherimoya-progamic][^icraf-cherimola]
3. Use pollen **the next morning** — cherimoya pollen loses viability quickly above one day at ambient temperatures.[^icraf-cherimola][^pmc-cherimoya-progamic] Avoid using *Annona squamosa* pollen directly onto *A. cherimola*, which ICRAF reports yields unsatisfactory set (though some cross-pollen from *A. cherimola* cultivars works well).[^icraf-cherimola]

<a id="cherimoya-brush-technique"></a>
## 3. Pollinate in Cool Morning Hours

1. Work around **07:00–10:00 (09:00 benchmark)** before afternoon heat dries stigmas.[^pmc-cherimoya-progamic][^icraf-cherimola]
2. Select newly opened **Day-1 female flowers** (petals parted enough to admit a brush tip, central cone glistening sticky white, petals not yet flared flat).[^ucanr-cherimoya][^icraf-cherimola]
3. Dip a clean **No. 2–4 soft camel-hair or sable artist brush** into pollen and rotate gently all the way around every facet of the stigmatic cone: because each fertilized carpel enlarges locally around one seed, brushing only one face creates crooked, stunted fruit.[^icraf-cherimola]
4. Repeat pollination rounds every **4 to 5 days** during main bloom so staggered fruit loads stay evenly distributed without overloading single weak twigs.[^icraf-cherimola]

## References

[^pmc-cherimoya-progamic]: Lora et al. (2010), *Annals of Botany* — Timing of protogynous dichogamy and hand pollination (https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/)
[^pmc-cherimoya-pollen]: Lora et al. (2009), *Annals of Botany* — Flower biology and pollen tetrads (https://pmc.ncbi.nlm.nih.gov/articles/PMC2774696/)
[^ucanr-cherimoya]: UC ANR Cooperative Extension Ventura County — Cherimoya (https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya)
[^icraf-cherimola]: ICRAF Agroforestree Database 4.0 — *Annona cherimola* (https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF)
