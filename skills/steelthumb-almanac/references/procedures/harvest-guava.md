---
type: Procedure
title: 'Harvest and Diagnose Guava: Color-Change Maturity, Climacteric Variants, and Fly/Nutrient Checks'
description: 'How to harvest pink/red vs white-fleshed guavas around 5 months post-bloom using peel color break and light fragrance, account for non-climacteric selections, and diagnose fruit fly, mite, and boron defects.'
status: draft
sources:
- id: uf_guava
  title: 'Guava - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/'
- id: fshs_rafie_guava
  title: 'Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/87334/84115'
- id: frontiers_med
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
- id: fshs_pena_guava
  title: 'Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/91268/87467'
- id: tnau_guava
  title: 'Horticulture :: Fruits :: Guava (TNAU Agritech Portal)'
  resource: 'https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html'
- id: morton_guava
  title: 'Fruits of Warm Climates: Guava (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/guava.html'
- id: joarps_bagging
  title: 'Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)'
  resource: 'https://joarps.org/index.php/ojs/article/view/206'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/guava.md
  claims:
  - id: harvest-by-market-type-and-aroma
    kind: recommendation
    statement: 'Approximately 5 months after bloom, pick soft pink/red dessert and processing guavas at color break (light green shifting toward yellow with mild sweet musky aroma) and finish ripening at room temperature, whereas crunchy white dessert cultivars (Asian White, Crystal, Lotus) are harvested firm at green to yellowish-green.'
    applicability:
      conditions: 'Conventional climacteric pink/red cultivars vs crunchy white types; newer non-climacteric cultivars (King, Omri) require full on-tree flavor maturity'
    quantity:
      property: bloom_to_harvest_duration
      value: 5
      unit: month
    evidence:
    - source_id: fshs_rafie_guava
      relation: supports
      locator: 'Introduction & Results (~5 months bloom to harvest; yellowish-green white guava)'
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (pink light-green to yellow vs white green to light-green)'
    - source_id: frontiers_med
      relation: qualifies
      locator: 'Section 4.4 Guava (climacteric Ben Dov vs non-climacteric King and Omri)'
  - id: postharvest-refrigeration-window
    kind: recommendation
    statement: 'Refrigerate fully ripened guavas promptly after harvest or room-temp softening to hold table quality for up to about 7 days while checking protective bags before storage.'
    applicability:
      conditions: 'Intact unblemished dessert fruit'
    quantity:
      property: ripe_refrigerated_shelf_life
      value: 7
      unit: d
    evidence:
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (refrigerated storage up to 1 week)'
  - id: investigate
    kind: descriptive
    statement: 'Separate guava fruit and canopy disorders by lesion pattern: soft localized water-soaked punctures with larvae inside indicate late-bagged or unbagged tephritid fruit flies; pimpled epidermis followed by russet bronzing indicates Tegolophus or Brevipalpus mites (shiny brown cracked peel); leaf bronzing and hard cracked fruit point to Zn/Mg/Mn or boron deficiency; sunken coalescing lesions indicate anthracnose (Colletotrichum).'
    applicability:
      conditions: 'Fruiting canopy and packed harvest inspection'
    evidence:
    - source_id: fshs_pena_guava
      relation: supports
      locator: 'Table 1 & Results (Anastrepha suspensa, Tegolophus guavae pimpling, Brevipalpus cracking, Phenacoccus under calyx)'
    - source_id: tnau_guava
      relation: supports
      locator: 'Fertilizers & Deficiencies (0.3 percent borax for cracking/hardening; micronutrient spray for leaf bronzing)'
    - source_id: uf_guava
      relation: supports
      locator: 'Planting and Care (anthracnose and red alga)'
    - source_id: morton_guava
      relation: supports
      locator: 'Pests and Diseases (fruit fly larval breakdown)'
---

# Harvest and Diagnose Guava

Around 5 months after bloom, [guava](../crops/guava.md) fruit quality turns on picking each cultivar class at the right color-break window, adjusting expectations for newer non-climacteric releases, and inspecting inside bags for fly stings, mite russet, anthracnose, or boron cracking[^fshs_rafie_guava][^uf_guava][^frontiers_med].

## Step 1: Time Harvest by Cultivar Class & Ripening Behavior

1. <a id="harvest-by-market-type-and-aroma"></a>Track bloom flushes: fruit takes roughly **5 months from bloom to maturity**[^fshs_rafie_guava]. Check through breathable bags gently without bruising the peel:
   - **Soft pink / red cultivars** (`'Homestead'`, `'Barbi Pink'`, `'Patillo'`): harvest when the rind shifts from dark green to **light green or yellowing** with faint fragrant guava aroma, then finish softening for 1–3 days at room temperature[^uf_guava][^frontiers_med]. Most traditional cultivars (such as `'Ben Dov'`) are climacteric with strong ester aroma[^frontiers_med].
   - **Crunchy white-fleshed cultivars** (`'Crystal'`, `'Lotus'`, `'Asian White'`, `'Allahabad Safeda'`): pick **firm at green to yellowish-green** for crisp apple-like eating before softening[^uf_guava][^fshs_rafie_guava].
   - **Low-aroma / non-climacteric breeding lines** (`'King'`, `'Omri'`): leave fruit on the tree until eating sweetness peaks because post-pick climacteric ripening is suppressed[^frontiers_med].
2. <a id="postharvest-refrigeration-window"></a>Remove protective bags only at pick (inspect calyxes for mealybugs) and refrigerate ripe dessert guavas promptly to maintain fresh quality for **up to 1 week**[^uf_guava][^fshs_pena_guava]. Pick frequently so no overripe fruit drops to fuel fruit flies or feral seedlings[^morton_guava][^uf_guava].

## Diagnostics and Troubleshooting (`Investigate`)

<a id="investigate"></a>Slice suspect fruit open and check calyxes, skin texture, and older foliage before picking the next batch[^fshs_pena_guava][^tnau_guava]:

- **Pinprick stings followed by mushy collapsing flesh and legless larvae inside -> Tephritid fruit flies:** (*Anastrepha suspensa*, *Ceratitis capitata*, *Bactrocera zonata*/*B. dorsalis*). Occurs whenever bags went on after `55 mm` fruit diameter, bags tore against twigs, or bags were omitted. Strip and destroy all stung/fallen fruit rather than composting cold[^fshs_pena_guava][^morton_guava].
- **Epidermal "pimples" progressing to fruit/leaf bronzing or glossy brown cracked skin -> Guava mites (*Tegolophus guavae* / *Brevipalpus* spp.):** Look under a hand lens on young tender leaf flushes and fruitlets; mite damage russets and cracks fruit epidermis, especially in hot dry stretches[^fshs_pena_guava].
- **Small stunted leaves plus stony, hardened, cracked fruit (without bronzed mites) -> Boron (B) deficiency:** Corrected in orchard trials with `0.3%` borax foliar sprays during flowering and fruit set; purplish/bronze interveinal older leaf bronzing points to Zn/Mg/Mn/Fe multi-micronutrient deficit rather than mite scarring[^tnau_guava].
- **White cottony clusters tucked inside the calyx -> *Phenacoccus* mealybugs:** Brush calyx clean at harvest and improve canopy airflow via thinning cuts[^fshs_pena_guava].
- **Dark sunken water-soaked circular rot lesions (spreading rapidly postharvest) or velvety rust leaf spots -> Anthracnose (*Colletotrichum*) or red alga:** Prune out crowded shading inside the canopy, avoid trapping wet condensation in non-breathable bags, and dispose of infected mummies[^uf_guava][^tnau_guava][^joarps_bagging].

[^uf_guava]: [Guava - UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/guava/)
[^fshs_rafie_guava]: [Challenges for High Tunnel Production of White Guava in Southern Virginia (Proc. Fla. State Hort. Soc. 121:24-25)](https://journals.flvc.org/fshs/en/article/download/87334/84115)
[^frontiers_med]: [Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full)
[^fshs_pena_guava]: [Guava Arthropod Seasonality and Control of Fruit Flies in South Florida (Proc. Fla. State Hort. Soc. 112:206-209)](https://journals.flvc.org/fshs/en/article/download/91268/87467)
[^tnau_guava]: [Horticulture :: Fruits :: Guava (TNAU Agritech Portal)](https://agritech.tnau.ac.in/horticulture/horti_fruits_guava.html)
[^morton_guava]: [Fruits of Warm Climates: Guava (Julia F. Morton)](https://hort.purdue.edu/newcrop/morton/guava.html)
[^joarps_bagging]: [Fruit Bagging: An Approach for Control of Fruit Fly Infestation and Quality Improvement in Guava (JOARPS 2024)](https://joarps.org/index.php/ojs/article/view/206)
