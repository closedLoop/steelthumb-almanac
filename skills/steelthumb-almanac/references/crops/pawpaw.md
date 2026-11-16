---
type: Crop
title: Pawpaw
status: draft
sources:
  - id: grin_pawpaw
    title: 'USDA ARS GRIN-Global Taxon: Asimina triloba (L.) Dunal'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4485
  - id: kysu_garden
    title: 'Kentucky State University / PawPaw Foundation: Pawpaws in the Garden'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
  - id: kysu_organic
    title: 'Kentucky State University Extension: Organic Pawpaw Production'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
  - id: purdue_pawpaw
    title: 'Purdue University Extension HO-220: Growing Pawpaws'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
  - id: cornell_pawpaw
    title: 'Cornell Small Farms / NCAT: Pawpaw - A Tropical Fruit for Temperate Climates'
    resource: https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
  - id: osu_pawpaw
    title: 'Ohio State University Extension ANR-0187: Pawpaws - An Alternative Fruit Crop for the Midwest'
    resource: https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
  - id: ncsu_asimina
    title: 'NC State Extension Gardener Plant Toolbox: Asimina triloba'
    resource: https://plants.ces.ncsu.edu/plants/asimina-triloba/
  - id: ekosfop_acetogenin
    title: 'Nam et al. (2025): Acetogenin content of Asimina triloba extracts (Food Science and Preservation)'
    resource: https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pawpaw-temperate-identity-hardiness
      kind: descriptive
      statement: Asimina triloba is the sole temperate-adapted fruit crop genus in the largely tropical Annonaceae family, thriving in USDA Zones 5 to 8 (-15°F/-25°C winter hardiness) with at least 32 in (80 cm) annual rainfall, 400 chill hours below 45°F, and 160 frost-free days.
      quantity:
        property: winter chilling requirement
        unit: h
        value: 400
      evidence:
        - source_id: grin_pawpaw
          relation: supports
          locator: Taxon Asimina triloba (L.) Dunal
        - source_id: purdue_pawpaw
          relation: supports
          locator: Climate section
        - source_id: cornell_pawpaw
          relation: supports
          locator: Introduction & Culture Zones 5-8
        - source_id: osu_pawpaw
          relation: supports
          locator: Chilling requirement <45°F
    - id: pawpaw-shade-to-sun-transition
      kind: recommendation
      statement: "Shade young pawpaw seedlings and transplants during their first 1 to 2 years using tree shelters (removed if exceeding 35°C) or partial shade frames because emerging shoots suffer severe sunscald, then transition established trees into full sun and wind shelter for maximum fruit production."
      quantity:
        property: juvenile partial shade duration
        unit: yr
        min: 1
        max: 2
      evidence:
        - source_id: kysu_garden
          relation: supports
          locator: Site and seedling sun sensitivity
        - source_id: kysu_organic
          relation: supports
          locator: Establishment and translucent tree-tubes
        - source_id: purdue_pawpaw
          relation: supports
          locator: Site, Soils, and Plant Habit
        - source_id: cornell_pawpaw
          relation: supports
          locator: Culture juvenile shading
    - id: pawpaw-two-clone-pollination-and-brush
      kind: recommendation
      statement: "Plant at least two genetically distinct pawpaw clones (grafted cultivars such as 'KSU-Atwood', 'Sunflower', 'Overleese', 'Susquehanna', or 'Shenandoah') spaced 8 ft in-row by 12 to 18 ft between rows because flowers are protogynous and self-incompatible; supplement erratic native fly and beetle pollination with an artist's brush from crumbly brown anthers to glossy green stigmas."
      quantity:
        property: orchard in-row tree spacing
        unit: ft
        value: 8
      evidence:
        - source_id: kysu_organic
          relation: supports
          locator: Cultivars and 8 x 12-18 ft spacing
        - source_id: kysu_garden
          relation: supports
          locator: Protogynous flowers & hand pollination
        - source_id: purdue_pawpaw
          relation: supports
          locator: Pollination and Fruit Set
    - id: pawpaw-spring-budbreak-transplant
      kind: recommendation
      statement: "Plant container-grown or bare-root pawpaws in spring right as new growth breaks rather than digging wild root suckers: pawpaw roots are fleshy, brittle, and slow to regenerate, and root suckers typically lack secondary roots needed for transplant survival."
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Transplanting and propagation rules
        - source_id: kysu_garden
          relation: supports
          locator: Spring transplant & root sucker failure
        - source_id: cornell_pawpaw
          relation: supports
          locator: Seedlings vs Grafted Trees
    - id: pawpaw-diagnostics-pests-and-fruit-crack
      kind: descriptive
      statement: "Monitor blossoms for Talponia plummeriana (peduncle borer) hollowing flowers, leaves for Asimina webworm webs or Zebra Swallowtail caterpillars (harmless native specialist), and humid canopies for Phyllosticta spot that cracks expanding fruit; never stack firewood near pawpaws due to Asian ambrosia beetle and Fusarium dieback."
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Pests peduncle borer and Zebra Swallowtail
        - source_id: cornell_pawpaw
          relation: supports
          locator: Pests and Diseases Phyllosticta and Asimina webworm
        - source_id: kysu_organic
          relation: supports
          locator: Ambrosia beetle wood-pile caution and Phyllosticta
    - id: pawpaw-custard-ripeness-and-short-shelf-life
      kind: descriptive
      statement: "Harvest pawpaws when flesh softens gently like a ripe avocado or peach and detaches cleanly with a light twist—green-to-yellow skin shifts are unreliable alone—and expect extremely rapid spoilage at room temperature (2 to 4 days per Cornell/Purdue, or up to 5 to 7 days per KSU) versus 1 to 3 weeks refrigerated strictly at 40 to 45°F (below 40°F damages flavor)."
      quantity:
        property: minimum safe cold-storage temperature
        unit: degF
        value: 40
      evidence:
        - source_id: cornell_pawpaw
          relation: supports
          locator: Harvest and Postharvest Handling 2-4 d / 3 wk
        - source_id: purdue_pawpaw
          relation: qualifies
          locator: Ripeness, Storage, and <40°F off-flavor cutoff
        - source_id: kysu_organic
          relation: qualifies
          locator: 5-7 d room temp and 3 wk chilled range
        - source_id: osu_pawpaw
          relation: qualifies
          locator: 3-5 d room temperature shelf life
    - id: pawpaw-acetogenin-dermatitis-seed-skin-caution
      kind: recommendation
      statement: "Wear gloves when harvesting or pruning pawpaw trees because foliage and handling can trigger contact dermatitis; discard peel, the 6 to 15 large seeds, bark, and twigs completely, consume only fresh or frozen raw pulp in moderation, and avoid concentrated pawpaw twig/bark extracts because tissues contain cytotoxic and neurotoxic annonaceous acetogenins including annonacin and asimicin (inhibitors of mitochondrial complex I)."
      evidence:
        - source_id: ncsu_asimina
          relation: supports
          locator: Contact Dermatitis Yes and seed/skin GI warning
        - source_id: osu_pawpaw
          relation: supports
          locator: Acetogenins annonacin/asimicin & Potts et al. 2012 caution
        - source_id: ekosfop_acetogenin
          relation: supports
          locator: Root/twig/leaf annonacin HPLC quantification & Complex I inhibition
        - source_id: kysu_organic
          relation: supports
          locator: Bark acetogenins deterring voles
---

# Pawpaw

Pawpaw (*Asimina triloba* (L.) Dunal) is the sole temperate fruit crop in the otherwise tropical Annonaceae (custard-apple) family[^grin_pawpaw][^purdue_pawpaw]. <a id="pawpaw-temperate-identity-hardiness"></a>Hardy across USDA Zones 5–8 (surviving -15°F/-25°C winters with roughly 400 chill hours below 45°F, >=32 in annual rainfall, and >=160 frost-free days), pawpaws produce large custard-textured fruits weighing 5 oz to 1 lb with tropical banana-mango-pineapple aromas[^purdue_pawpaw][^cornell_pawpaw][^osu_pawpaw].

## Key cultivation, pollination, diagnostic, harvest, and safety guidance

- **Shade-to-sun establishment:** <a id="pawpaw-shade-to-sun-transition"></a>Wild pawpaws regenerate in forest understory because newly emerged shoots and thin leaves suffer severe sunscald; provide partial shade—such as vented open-weave shading or translucent tree-tubes (for trees <=45 cm tall, opened or removed if internal heat passes 35°C)—for the first 1 to 2 years, then transition established trees to full sun and wind protection so flower bud density and yields peak[^kysu_garden][^kysu_organic][^purdue_pawpaw][^cornell_pawpaw].
- **Spring transplant & root caution:** <a id="pawpaw-spring-budbreak-transplant"></a>Establish container-grown grafted trees in deep root-pruning pots in spring as budbreak begins; pawpaw roots are fleshy, brittle, and hair-poor, shoot cuttings almost never root, and wild root suckers lack secondary roots and nearly always die if dug[^purdue_pawpaw][^kysu_garden][^cornell_pawpaw]. See [Establish Pawpaw](../procedures/establish-pawpaw.md).
- **Two-clone pollination & hand pollination:** <a id="pawpaw-two-clone-pollination-and-brush"></a>Plant at least two unrelated clones (e.g., `'KSU-Atwood'`, `'Sunflower'`, `'Overleese'`, `'Susquehanna'`, `'Potomac'`, `'Wabash'`, `'Shenandoah'`) spaced ~8 ft in-row by 12–18 ft between rows (or 8–15 ft in garden groves): flowers are protogynous and self-incompatible, and natural fly and beetle pollinators are erratic, making gentle artist's-brush hand pollination highly effective[^kysu_organic][^kysu_garden][^purdue_pawpaw][^cornell_pawpaw]. See [Pollinate Pawpaw](../procedures/pollinate-pawpaw.md).
- **Diagnostics:** <a id="pawpaw-diagnostics-pests-and-fruit-crack"></a>Inspect wilting blossoms for tiny ~5 mm larvae of the pawpaw peduncle borer (*Talponia plummeriana*)[^purdue_pawpaw]; check webbed rolled leaves in warm summers for *Asimina* webworm (*Omphalocera munroei*)[^cornell_pawpaw] while sparing occasional native Zebra Swallowtail larvae (*Eurytides marcellus*)[^purdue_pawpaw]; thin dense canopies in wet climates where *Phyllosticta* black spots can crack expanding fruit[^kysu_organic][^cornell_pawpaw]; and keep stacked firewood or deadwood away from the orchard because Asian ambrosia beetle carries *Fusarium* dieback[^kysu_organic].
- **Custard softness, harvest, and chilling:** <a id="pawpaw-custard-ripeness-and-short-shelf-life"></a>Color change alone is unreliable—pick fruit when it yields gently like a ripe peach or avocado and pulls off easily, cushioning harvest totes no more than two layers deep[^cornell_pawpaw][^kysu_organic][^purdue_pawpaw]. Ripe fruit spoils quickly at room temperature (2–4 days per Purdue/Cornell; 3–5 days per OSU; 5–7 days per KSU) and stores 1–3 weeks refrigerated—strictly at **40–45°F**, never below 40°F where off-flavors develop—and eat/freeze raw rather than cooking, which ruins volatile aromatics[^purdue_pawpaw][^cornell_pawpaw][^kysu_organic][^osu_pawpaw]. See [Harvest Pawpaw](../procedures/harvest-pawpaw.md).
- **Seed, skin, acetogenin, and dermatitis safety:** <a id="pawpaw-acetogenin-dermatitis-seed-skin-caution"></a>NC State classifies *A. triloba* as a contact dermatitis trigger (`Causes Contact Dermatitis: Yes`), so wear gloves when picking or handling foliage[^ncsu_asimina]. Discard skin and the 6–15 seeds cleanly (ingestion causes stomach/intestinal pain)[^ncsu_asimina][^osu_pawpaw], never eat leaves, twigs, bark, or herbal twig extracts, and eat ripe pulp in moderation: U.S. extension and analytical studies identify lipophilic annonaceous acetogenins including **annonacin** and **asimicin**—potent mitochondrial Complex I inhibitors linked to neurotoxicity—in *A. triloba* roots, bark, twigs, leaves, unripe fruit, and seeds[^osu_pawpaw][^ekosfop_acetogenin][^kysu_organic].

See full annotated evidence at [Pawpaw Research Sources](../sources/pawpaw-research.md).

## Quick reference

| Field | Guidance |
| :--- | :--- |
| Material | Named grafted cultivars in >=2 unrelated clones (`'KSU-Atwood'`, `'KSU-Benson'`, `'Sunflower'`, `'Overleese'`, `'Susquehanna'`, `'Potomac'`, `'Wabash'`, `'Shenandoah'`); avoid random seedlings unless for rootstock/breeding[^kysu_organic][^cornell_pawpaw] |
| Site / Soil / pH | Mature full sun + windbreak; deep, fertile, well-drained pH 5.5–7.0 soil (never waterlogged); Zone 5–8, ~400 chill hours <45°F, >=160 frost-free days; avoid frost pockets[^purdue_pawpaw][^cornell_pawpaw][^osu_pawpaw] |
| Planting / Spacing / Propagules | Plant container-grown trees at spring budbreak (do NOT dig root suckers); space 8 ft in-row x 12–18 ft between rows (or 8–15 ft home orchard); graft/chip-bud in warm late spring (never T-bud or cuttings); never dry/freeze seed (stratify moist 90–120 d at 32–40°F)[^kysu_organic][^purdue_pawpaw][^cornell_pawpaw] |
| Care / Pruning / Training & Sanitation | Shade young trees year 1–2 (shelter/cloth, watch heat >35°C) then uncover to full sun; 6–8 in mulch (cultivate <4 in deep); do not overcrop hand-pollinated limbs; keep wood piles clear to deter ambrosia beetles[^kysu_organic][^purdue_pawpaw] |
| Diagnostics / Investigate | Bored, drooping flowers = peduncle borer (*Talponia plummeriana*) vs. webbed twig/leaf clusters = *Asimina* webworm (*Omphalocera munroei*) vs. hard black fruit spots cracking skin = humid-canopy *Phyllosticta* (thin branches); voles avoid bark due to acetogenins[^purdue_pawpaw][^cornell_pawpaw][^kysu_organic] |
| Harvest & Postharvest / Preparation | Pick on gentle peach/avocado softness + easy stem twist (skin color unreliable); cushion totes <=2 fruits deep; ambient 2–7 d, fridge 1–3 wk at 40–45°F (avoid <40°F chilling injury); scoop/freeze raw custard pulp (cooking spoils volatile flavor)[^cornell_pawpaw][^purdue_pawpaw][^kysu_organic] |
| Safety / Toxins / Lookalikes | Wear gloves (`Contact Dermatitis: Yes`); discard skin & 6–15 seeds (GI pain) and never ingest twigs/leaves/bark/unripe fruit or concentrated acetogenin extracts (annonacin/asimicin mitochondrial Complex I neurotoxins); moderate ripe-pulp intake[^ncsu_asimina][^osu_pawpaw][^ekosfop_acetogenin] |
| Sources / Gaps | Verified across GRIN, KSU, Purdue, Cornell Small Farms, OSU, NC State, and *Food Sci. Preserv.* 2025. Gap: quantified ripe-pulp annonacin intake thresholds across cultivars and harvest maturity stages remain unstandardized in extension tables. |

## References

[^grin_pawpaw]: USDA ARS GRIN-Global Taxon: *Asimina triloba* (L.) Dunal, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4485
[^kysu_garden]: Kentucky State University / PawPaw Foundation: *Pawpaws in the Garden*, https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
[^kysu_organic]: Kentucky State University Extension: *Organic Pawpaw Production* (2019), https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
[^purdue_pawpaw]: Purdue University Extension HO-220: *Growing Pawpaws*, https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
[^cornell_pawpaw]: Cornell Small Farms / NCAT: *Pawpaw – A "Tropical" Fruit for Temperate Climates*, https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
[^osu_pawpaw]: Ohio State University Extension ANR-0187 (2025): *Pawpaws: An Alternative Fruit Crop for the Midwest*, https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
[^ncsu_asimina]: NC State Extension Gardener Plant Toolbox: *Asimina triloba*, https://plants.ces.ncsu.edu/plants/asimina-triloba/
[^ekosfop_acetogenin]: Nam et al. (2025), *Food Science and Preservation*, 32(3):509–519, https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
