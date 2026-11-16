---
type: Procedure
title: Establish and Maintain Bergamot Orange Trees
description: Grafted rootstock selection, Calabria-style or container planting, bud-union hygiene, split feeding, and overwintering care for bergamot orange.
status: draft
sources:
- id: ucr-fantastico
  title: 'UCR Givaudan Citrus Variety Collection: Bergamotto Fantastico (CRC 4267)'
  resource: https://citrusvariety.ucr.edu/crc4267
- id: cirad-gullo-2020
  title: 'Gullo et al. (2020), Rootstock effects on Bergamot growth and oil yield, Fruits 75(4):170-179'
  resource: https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ucipm-phytophthora
  title: 'UC IPM Home and Landscape: Phytophthora Gummosis of Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/phytophthora-gummosis-of-citrus/
- id: ucipm-fertilizing
  title: 'UC IPM Home and Landscape: Fertilizing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
- id: ucipm-pruning
  title: 'UC IPM Home and Landscape: Training, Pruning, and Thinning Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bergamot-orange.md
  claims:
  - id: select-certified-grafted-clone-and-rootstock
    kind: recommendation
    statement: Start only from certified virus-cleaned grafted trees ('Fantastico', 'Femminello', or 'Castagnaro'), pairing high-pH/CTV-exposed orchards with CTV-tolerant Volkamer lemon rather than sour orange rootstock, and never rely on uncertified citrus seed or imported budwood because of disease quarantine risks and up to a 10-year juvenile delay.
    evidence:
    - source_id: ucr-fantastico
      relation: supports
      locator: Shoot-tip grafting virus cleanup and Calabrian clone profiles
    - source_id: cirad-gullo-2020
      relation: supports
      locator: Volkamer lemon vs sour orange CTV and oil yield performance
    - source_id: rhs-citrus
      relation: supports
      locator: Seed-grown juvenile delay (~10 yr) and citrus biosecurity warning
  - id: site-planting-and-container-potting
    kind: recommendation
    statement: Plant field trees on well-drained soil (5 × 5 m orchard spacing for globe-trained canopies) with the bud union kept well above soil and mulch to prevent Phytophthora collar rot; for containers, pot in spring using free-draining peat-free citrus compost or loam compost mixed with ~20% horticultural grit or sharp sand, keeping containers only one size larger than the existing rootball.
    quantity:
      property: mineral grit fraction added to container loam mix
      value: 20
      unit: '%'
    evidence:
    - source_id: cirad-gullo-2020
      relation: supports
      locator: 5 × 5 m orchard spacing and globe canopy training
    - source_id: ucipm-phytophthora
      relation: supports
      locator: Raised planting and keeping soil, mulch, and sprinklers away from bud union
    - source_id: rhs-citrus
      relation: supports
      locator: Spring potting in slightly larger pot with ~20% sharp sand or grit
  - id: winter-shelter-and-watering-discipline
    kind: recommendation
    statement: Move container bergamot indoors before autumn frost into a bright frost-free space (general citrus winter holding 5–13 °C depending on variety, avoiding warm dry centrally heated rooms); water with rainwater so summer pots never dry out completely while winter surface compost is allowed to dry partially between waterings without standing in saucer water.
    quantity:
      property: winter indoor holding temperature (general citrus range)
      min: 5
      max: 13
      unit: °C
    applicability:
      conditions: Temperate container cultivation under RHS general citrus shelter guidance.
    evidence:
    - source_id: rhs-citrus
      relation: supports
      locator: Overwinter temperature window, rainwater irrigation, and wet-crown avoidance
  - id: bud-union-sucker-and-nutrient-maintenance
    kind: recommendation
    statement: Inspect below the graft union at every pruning session and snap or cut away all thorny rootstock suckers immediately; feed spring-summer growth with split nitrogen (January/February, May, June outdoors; March–October high-N liquid citrus feed in pots), pause nitrogen in late summer/autumn to harden wood, whitewash exposed main limbs with 50:50 latex/water paint, and thin overcrowded fruitlets so a ~1 m potted tree carries around 20 fruits.
    quantity:
      property: target fruit load on a 1 m container citrus tree
      value: 20
      unit: fruits
    applicability:
      conditions: General container fruit-load benchmark from RHS citrus guidance paired with UC IPM outdoor feeding and bark protection.
    evidence:
    - source_id: ucipm-pruning
      relation: supports
      locator: Rootstock sucker removal, avoiding late-season pruning, and 50:50 latex/water bark whitewash
    - source_id: ucipm-fertilizing
      relation: supports
      locator: Split Jan/Feb-May-June nitrogen schedule and stopping late-season N
    - source_id: rhs-citrus
      relation: supports
      locator: March–October feeding, winter feed transition, and ~20 fruits per 1 m tree thinning guide
---
This procedure establishes grafted [Bergamot Orange](../crops/bergamot-orange.md) trees in wind-sheltered warm-coastal beds or movable temperate containers while preventing graft-union rot and frost damage.

## 1. Select Certified Propagules and Rootstock

<a id="select-certified-grafted-clone-and-rootstock"></a>Order certified pathogen-tested budded trees of **'Fantastico'**, **'Femminello'**, or **'Castagnaro'** rather than starting from seed (which takes up to 10 years to bear, stays non-true-to-type in monoembryonic selections, and risks introducing vector-borne diseases if sourced outside certified schemes).[^rhs-citrus][^ucr-fantastico] Check the rootstock tag: where Citrus tristeza virus (CTV) is present or suspected, choose CTV-tolerant **Volkamer lemon** (*Citrus volkameriana*) rather than **sour orange** (*C. aurantium*), especially on high-lime soils where Volkamer lemon outperformed sour orange and Troyer citrange for tree growth and essential-oil yield per tree.[^cirad-gullo-2020][^ucr-fantastico]

## 2. Prepare Site or Container and Protect the Bud Union

<a id="site-planting-and-container-potting"></a>For frost-free coastal-Mediterranean plots, space globe-trained orchard trees at **5 × 5 m** (400 trees/ha) on deeply drained sandy loam; keep the graft union well above finished grade, form a watering ridge or place drip emitters outside the trunk collar so standing water and mulch never touch lower bark, and avoid low frost pockets exposed to cold northern winds.[^cirad-gullo-2020][^ucipm-phytophthora]

In frosty climates, pot trees in spring only one container size up from the rootball using a free-draining peat-free citrus compost (or John Innes No. 2/3 amended with **~20%** sharp sand or horticultural grit) with ample basal drainage holes.[^rhs-citrus]

## 3. Water, Overwinter, and Feed Seasonally

<a id="winter-shelter-and-watering-discipline"></a>- **Watering & humidity:** Water containers with rainwater rather than hard tap water where possible; check pots daily in hot weather, allow the top layer to dry slightly in winter, and never let the rootball stand in a flooded saucer. Boost summer indoor humidity with wet gravel/pebble trays.[^rhs-citrus]
- **Frost shelter:** Bring potted trees indoors before the first autumn frost into a bright conservatory, porch, or cool greenhouse held within the general citrus winter range of **5–13 °C** (cool enough to prevent dry-room leaf drop and pest flare-ups from central heating, yet strictly frost-free).[^rhs-citrus]
- **Feeding:** Outdoors in citrus zones, split annual nitrogen across **January/February, May, and June** (Year 1 roughly 1 tbsp fertilizer per application up to ~1 lb actual N/year by Year 5), and mist spring growth flush with chelated zinc and iron only if interveinal chlorosis appears.[^ucipm-fertilizing] In containers, switch from a high-nitrogen liquid citrus feed (**March–October**) to a winter citrus feed (**November–mid-March**).[^rhs-citrus]

## 4. Train Canopy, Remove Suckers, and Thin Fruitlets

<a id="bud-union-sucker-and-nutrient-maintenance"></a>1. **Remove rootstock suckers:** Check below the graft line monthly; prune or snap off vigorous, heavily thorned shoots rising from the rootstock before they outgrow the nearly thornless bergamot scion.[^ucipm-pruning][^ucr-fantastico]
2. **Prune minimally:** Lightly shape wayward shoots in February or summer, wear thick protective gloves against rootstock/residual thorns, and avoid autumn or late-winter heavy pruning that forces frost-tender shoots.[^rhs-citrus][^ucipm-pruning]
3. **Prevent sunburn:** After thinning an exposed limb on field trees, brush sun-facing trunk and scaffold bark with a **50:50 mix of white interior latex paint and water**.[^ucipm-pruning]
4. **Thin heavy sets:** On small potted trees (~1 m tall), thin overcrowded marble-sized fruitlets down to around **20 fruits** so the canopy avoids biennial exhaustion and limb breakage.[^rhs-citrus]
5. **Failure check (yellow foliage or gum oozing):** Inspect lower trunk bark at the crown for cracking and dark reddish-brown inner staining (*Phytophthora* gummosis) before adjusting irrigation or adding fertilizer, and inspect leaf undersides for sticky honeydew or webbing (scale, mealybugs, spider mites) whenever indoor winter air turns warm and dry.[^ucipm-phytophthora][^rhs-citrus]

---
[^ucr-fantastico]: University of California Riverside Givaudan Citrus Variety Collection. *Bergamotto Fantastico* (CRC 4267). https://citrusvariety.ucr.edu/crc4267
[^cirad-gullo-2020]: Gullo, G. et al. (2020). Rootstock effects on plant growth, yield, essential oil quality, and nutrient efficiency of 'Femminello' bergamot. *Fruits*, 75(4), 170–179. https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^ucipm-phytophthora]: University of California IPM. Phytophthora Gummosis of Citrus. https://ipm.ucanr.edu/home-and-landscape/phytophthora-gummosis-of-citrus/
[^ucipm-fertilizing]: University of California IPM. Fertilizing Citrus. https://ipm.ucanr.edu/home-and-landscape/fertilizing-citrus/
[^ucipm-pruning]: University of California IPM. Training, Pruning, and Thinning Citrus. https://ipm.ucanr.edu/home-and-landscape/training-pruning-and-thinning-citrus/
