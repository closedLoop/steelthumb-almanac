---
type: Procedure
title: Harvest, Store, and Safely Handle Bergamot Orange Peel
description: Harvest timing, short-stem clipping, cool fruit storage, low-light cold zesting, and UVA bergapten phytophotodermatitis prevention for bergamot orange.
status: draft
sources:
- id: ucr-fantastico
  title: 'UCR Givaudan Citrus Variety Collection: Bergamotto Fantastico (CRC 4267)'
  resource: https://citrusvariety.ucr.edu/crc4267
- id: cirad-gullo-2020
  title: 'Gullo et al. (2020), Rootstock effects on Bergamot growth and oil yield, Fruits 75(4):170-179'
  resource: https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
- id: ejfa-gioffre-2020
  title: 'Gioffre et al. (2020), Peel essential oil of Reggio Calabria bergamot review, Emir. J. Food Agric. 32(11):835-845'
  resource: https://ejfa.me/index.php/journal/article/download/2197/1401
- id: rhs-citrus
  title: 'RHS: How to grow citrus'
  resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
- id: ema-hmpc-2012
  title: 'EMA HMPC Assessment Report on Citrus bergamia aetheroleum (EMA/HMPC/56155/2011)'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-citrus-bergamia-risso-et-poiteau-aetheroleum_en.pdf
- id: pmc-phytophotodermatitis
  title: 'Phytophotodermatitis from Rutaceae furanocoumarins review (PMC11355232)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bergamot-orange.md
  claims:
  - id: clip-fruit-at-peak-flavedo-aroma
    kind: recommendation
    statement: Clip bergamot fruits cleanly with clean secateurs leaving a short attached stem button during the November–March harvest window (around 260 days after full bloom in Calabria, or 9–12 months after flowering in home culture) as skin shifts from green toward yellow-green, and sort out bruised fruit for immediate kitchen zesting while storing intact fruit in a cool, airy spot for several weeks.
    quantity:
      property: post-bloom harvest interval in Calabria
      value: 260
      unit: days
    evidence:
    - source_id: cirad-gullo-2020
      relation: supports
      locator: Harvest at 260 days after full bloom (DAFB)
    - source_id: ejfa-gioffre-2020
      relation: supports
      locator: November–March harvest window in Reggio Calabria
    - source_id: ucr-fantastico
      relation: supports
      locator: December–January maturity and ~130 g typical fruit size
    - source_id: rhs-citrus
      relation: supports
      locator: Clipping short stem at 9–12 months and cool well-ventilated storage
  - id: protect-peel-oil-volatiles-from-light
    kind: recommendation
    statement: Keep cold peel grating, zesting, and aqueous peel washing away from bright sunlight and elevated heat; industrial Calabrian processors work in low light using cold peel rasping with water sprays and centrifugation to limit oxidation of delicate monoterpene esters such as linalyl acetate.
    evidence:
    - source_id: ejfa-gioffre-2020
      relation: supports
      locator: Modern cold-peel rasping with water shower and centrifugation in low light to reduce oxidation
  - id: prevent-uva-bergapten-phytophotodermatitis
    kind: recommendation
    statement: Wear waterproof nitrile gloves when expressing peel oils, microplaning flavedo, or rubbing fragrant leaves, and wash any exposed skin promptly with soap and water before entering daylight; unrectified expressed bergamot peel oil holds ~0.2% bergapten (5-MOP), which reacts under UVA light (320–380 nm) to trigger painful blistering phytophotodermatitis and persistent brown hyperpigmentation.
    quantity:
      property: IFRA cold-pressed BEO limit in sun-exposed leave-on cosmetics
      min: 0
      max: 0.4
      unit: '%'
    applicability:
      conditions: Cold-expressed peel oil and fresh rind contact; bergapten-free / furocoumarin-free (FCF) vacuum-distilled oil avoids UVA phototoxicity.
    evidence:
    - source_id: ema-hmpc-2012
      relation: supports
      locator: ~0.2% 5-MOP, berloque dermatitis / second-degree burns, IFRA 0.4% / <=15 ppm bergapten cap, and BEO-BF note
    - source_id: pmc-phytophotodermatitis
      relation: supports
      locator: UVA 320–380 nm furanocoumarin skin reaction mechanism and washing/avoidance steps
---
This procedure covers harvesting, storing, and safely expressing the aromatic rind of [Bergamot Orange](../crops/bergamot-orange.md) while preventing severe UV-activated skin burns.

## 1. Time and Execute the Clip Harvest

<a id="clip-fruit-at-peak-flavedo-aroma"></a>- **Check maturity:** Harvest main-crop fruit between **November and March** (in Calabria, around **260 days after full bloom**, and on 'Bergamotto Fantastico' peaking **December–January** at ~**130 g** per fruit; in temperate glasshouses, **9–12 months** after blossom) as the ribbed peel transitions from deep green toward pale yellow-green with intense volatile scent.[^cirad-gullo-2020][^ejfa-gioffre-2020][^ucr-fantastico][^rhs-citrus]
- **Clip cleanly:** Cut just above the calyx with clean secateurs leaving a **short stem button** so the peel button does not tear and invite postharvest rot.[^rhs-citrus]
- **Sort for storage:** Set aside punctured or bruised fruits for same-day zesting/juicing; keep firm unblemished fruit in single layers in a cool, dark, well-ventilated spot for up to several weeks.[^rhs-citrus]

## 2. Express Rind or Zest Under Low Light

<a id="protect-peel-oil-volatiles-from-light"></a>1. Wash and dry whole fruit thoroughly before zesting.
2. Shave only the colored outer flavedo (avoiding thick bitter white albedo) into cool food bases, sugar, loose black tea leaves, or closed glass jars.
3. Work indoors out of direct sun and away from heat: Calabrian cold-extraction lines specifically rasp peel under cool water sprays and centrifuge in **low light** to protect esters such as linalyl acetate from oxidative degradation.[^ejfa-gioffre-2020]
4. Do not confuse bergamot kitchen zesting with homemade leave-on skin perfumes or topical oils: industrial cosmetic perfumery caps unrectified BEO in sun-exposed leave-on formulas at **0.4%** (**<=15 ppm bergapten**) or switches to **bergapten-free (FCF / BEO-BF)** vacuum-distilled fractions.[^ema-hmpc-2012]

## 3. Prevent UVA-Activated Phytophotodermatitis (Mandatory PPE)

<a id="prevent-uva-bergapten-phytophotodermatitis"></a>1. **Before handling:** Put on waterproof nitrile gloves and keep arms covered if harvesting damp foliage or cold-expressing oil from fresh peel.
2. **Keep sap/oil off bare skin outdoors:** Fresh bergamot flavedo droplets and squirted peel spray contain **4–7%** non-volatile coumarins/furanocoumarins including **~0.2% bergapten (5-methoxypsoralen)**.[^ema-hmpc-2012]
3. **Wash immediately & block UVA:** Any skin touched by fresh peel oil or crushed leaf sap must be washed thoroughly with soap and water **before stepping into daylight** — UVA wavelengths (**320–380 nm**) pass through clouds and untinted glass to trigger delayed erythema, fluid blisters/second-degree burns ("berloque dermatitis"), and lingering dark hyperpigmentation that can appear 24–72 hours after sun exposure.[^ema-hmpc-2012][^pmc-phytophotodermatitis]
4. **If accidental splatter happens outdoors:** Wash skin at once, cover completely from sunlight for at least 48 hours, and treat cool wet peel droplets with the same caution as lime juice.[^pmc-phytophotodermatitis]

---
[^ucr-fantastico]: University of California Riverside Givaudan Citrus Variety Collection. *Bergamotto Fantastico* (CRC 4267). https://citrusvariety.ucr.edu/crc4267
[^cirad-gullo-2020]: Gullo, G. et al. (2020). Rootstock effects on plant growth, yield, essential oil quality, and nutrient efficiency of 'Femminello' bergamot. *Fruits*, 75(4), 170–179. https://revues.cirad.fr/index.php/fruits/article/download/37341/37331/44480
[^ejfa-gioffre-2020]: Gioffrè, G. et al. (2020). The peel essential oil composition of bergamot fruit (*Citrus bergamia*, Risso) of Reggio Calabria (Italy): a review. *Emirates Journal of Food and Agriculture*, 32(11), 835–845. https://ejfa.me/index.php/journal/article/download/2197/1401
[^rhs-citrus]: Royal Horticultural Society (RHS). How to grow citrus. https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^ema-hmpc-2012]: European Medicines Agency (EMA/HMPC/56155/2011). Assessment report on *Citrus bergamia* Risso et Poiteau, aetheroleum. https://www.ema.europa.eu/en/documents/herbal-report/final-assessment-report-citrus-bergamia-risso-et-poiteau-aetheroleum_en.pdf
[^pmc-phytophotodermatitis]: Phytophotodermatitis review of Rutaceae furanocoumarins and cutaneous UVA injury (PMC11355232). https://pmc.ncbi.nlm.nih.gov/articles/PMC11355232/
