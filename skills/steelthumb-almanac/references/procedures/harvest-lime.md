---
type: Procedure
title: 'Harvest, Store, and Troubleshoot Persian and Key Lime'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/lime.md
  claims:
    - id: harvest-lime-tahiti-pick
      kind: recommendation
      statement: >-
        Harvest Persian/Tahiti limes vivid dark green across 8–12 picks per year (70% peaking
        May–fall) once fruit meets at least 42% juice volume and before over-maturity causes rapid
        tree yellowing and postharvest stylar-end breakdown.
      quantity:
        property: Tahiti lime minimum harvest juice content
        value: 42
        unit: percent
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: pmc_tahiti_fly
          relation: supports
    - id: harvest-lime-key-pick
      kind: recommendation
      statement: >-
        Pick fresh-market Key/Mexican limes light-green and slightly yielding to reduce dark rind
        scald, or gather fallen tree-ripened yellow limes twice weekly when processing for maximum
        aromatic juice and lime oil recovery.
      evidence:
        - source_id: morton_key
          relation: supports
    - id: harvest-lime-stylar-oleocellosis-prevention
      kind: recommendation
      statement: >-
        Avoid harvesting wet turgid limes early in the morning (especially oversize Tahiti limes
        over 6.25 cm / 2.5 in), keep picked fruit out of hot sun, and precool Tahiti harvests for
        24 hours to suppress stylar-end breakdown and oleocellosis oil spotting.
      quantity:
        property: Tahiti lime precooling duration
        value: 24
        unit: h
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
    - id: harvest-lime-storage-diagnostics-safety
      kind: recommendation
      statement: >-
        Refrigerate Tahiti limes at 10 °C (50 °F) for 6–8 weeks and Key limes strictly near 9 °C
        (48.2 °F) at 85–90% RH (avoiding chilling injury below 7 °C); inspect rust mite, scab,
        canker, and withertip separately, wash off furocoumarin juice/peel oil before sunlight,
        and bottle-acidify home preserves cleanly.
      quantity:
        property: Key lime optimal storage temperature
        value: 9.0
        unit: °C
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: pmc_tahiti_fly
          relation: supports
        - source_id: pmc_canker
          relation: supports
        - source_id: clemson_pests
          relation: supports
        - source_id: pmc_furo
          relation: supports
        - source_id: nchfp_acid
          relation: supports
sources:
  - id: morton_tahiti
    resource: https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
  - id: morton_key
    resource: https://hort.purdue.edu/newcrop/morton/mexican_lime.html
  - id: pmc_tahiti_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: clemson_pests
    resource: https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
---

# Harvest, Store, and Troubleshoot Persian and Key Lime

This procedure applies to [Lime](../crops/lime.md) harvest timing, postharvest disorders, disease diagnostics, and kitchen handling safety.

## 1. Branching Green vs Yellow Harvest Timing

<a id="harvest-lime-tahiti-pick"></a>
1. **Persian / Tahiti (`Citrus × latifolia`) — pick green at `>=42%` juice**: Spot-pick fruit `8–12` times per year (`70%` from May into autumn) while peels are deep green and juice reaches at least `42%` by volume/weight[^morton_tahiti]. Do not wait for yellow color on Tahiti limes: off-tree fruit greens-to-yellows within days at room temperature, and over-mature fruit left on the tree turns yellow rapidly and breaks down in heat[^morton_tahiti][^pmc_tahiti_fly].
<a id="harvest-lime-key-pick"></a>
2. **Key / Mexican (`Citrus × aurantiifolia`) — stage depends on fresh vs juice use**: Because flowers take `5–6 months` to mature, pick fresh culinary fruit **light-green and slightly soft to the squeeze** to minimize dark brown peel scald after picking; conversely, when harvesting specifically for Key lime pie juice or oil extraction, gather naturally abscised pale-yellow fruit twice weekly from clean mulch beneath the tree (though do not consume dropped rotten fruit in moldy wet conditions)[^morton_key][^uf_citrus].

## 2. Preventing Stylar-End Breakdown & Oleocellosis

<a id="harvest-lime-stylar-oleocellosis-prevention"></a>
1. **Wait until morning dew dries**: Both Tahiti and Key limes develop sunken brown oil-gland blemishes (**oleocellosis**) if squeezed or bumped when peels are wet with dew or rain[^morton_tahiti].
2. **Eliminate hot field-box delays on oversize Tahiti limes**: **Stylar-end breakdown** destroys up to `40%` of summer Tahiti harvests—within `2 hours` to several days of picking, juice vesicles rupture internally and form a soft brown rot-like collapse at the blossom apex (and occasionally stem end)[^morton_tahiti]. Risk spikes in oversized fruit (`>6.25 cm` / `2.5 in`) picked early in the morning at high internal turgor and left in hot sun; harvest mid-day once dry, shade field crates immediately, and precool fruit for `24 hours` before warm packing[^morton_tahiti].

## 3. Cold Storage Split & Diagnostic Triage

<a id="harvest-lime-storage-diagnostics-safety"></a>
1. **Follow species-specific cold thresholds**:
   - *Tahiti*: Requires no curing; store unwashed clean fruit around `10 °C` (`50 °F`) for `6–8 weeks` (`pmc_tahiti_fly`, `morton_tahiti`, `uf_citrus`)[^morton_tahiti][^pmc_tahiti_fly][^uf_citrus].
   - *Key*: More cold-sensitive—chilling injury pitting sets in at `7 °C` (`44.6 °F`), so store near `9 °C` (`48.2 °F`) at `85–90%` RH[^morton_key].
2. **Separate physiological rot from infectious disease and mites**:
   - *Stylar-end breakdown* hits clean blossom tips of large turgid Tahiti fruit rapidly after hot field holding[^morton_tahiti].
   - *Withertip* (*Gloeosporium limetticolum*) kills young tender shoots and scars young Key lime fruit in rainy weather (Tahiti is immune)[^morton_tahiti][^morton_key].
   - *Citrus canker* (*Xanthomonas citri* subsp. *citri*) forms raised corky crater lesions with oily water-soaked halos, hitting Mexican/Key lime severely[^morton_key][^pmc_canker], while raised corky warts on young flush/fruit without oily water-soaked halos mark *Elsinoë fawcettii* citrus scab[^pmc_scab].
   - *Rust mite vs red alga*: Silvery "sharkskin" or dark brown "bronzing" on lime skin comes from tiny citrus rust mites (`clemson_pests`), whereas crusty red-orange velvety bark patches splitting Tahiti lime branches are *Cephaleuros* red alga controlled via copper sprays[^morton_tahiti][^clemson_pests]. Spray `1–2%` horticultural oil (`7–29 °C` / `45–85 °F`) only when dry and pest pressure warrants[^clemson_pests].

## 4. Skin Phototoxicity, Thorns & Canning Safety

1. **Prevent lime-juice sun blisters**: Protect bare arms and hands with gloves/long sleeves against stiff `1 cm` Key lime thorns and peel/juice furocoumarins[^morton_key][^pmc_furo]. Wash all citrus sap or fresh squeezed lime juice cleanly with soap and water and stay out of direct UVA sunlight to prevent blistering phytophotodermatitis[^pmc_furo].
2. **Standardize acid for canning**: When acidifying canned tomatoes or salsas, always use **commercially bottled lemon or lime juice from concentrate** (`1 Tbsp/pint`, `2 Tbsp/quart`) rather than home-squeezed fresh limes whose acid concentration fluctuates and whose rind may carry contaminants[^nchfp_acid][^umn_canning].

[^morton_tahiti]: Morton, J.F. (1987), *Tahiti Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
[^morton_key]: Morton, J.F. (1987), *Mexican Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/mexican_lime.html
[^pmc_tahiti_fly]: Follett et al. (PMC11508662), Green Persian lime (*Citrus latifolia*) storage and nonhost testing, https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* susceptibility in Mexican lime vs kumquat/calamondin (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_scab]: Hyun et al. (PMC8200574), *Elsinoë fawcettii* citrus scab lesion timing, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^uf_citrus]: UF/IFAS Gardening Solutions, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^clemson_pests]: Clemson HGIC 2221 (May 2025), *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^pmc_furo]: Citrus furocoumarin UVA phytophotodermatitis (PMC12503638), https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^nchfp_acid]: National Center for Home Food Preservation (NCHFP), *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: University of Minnesota Extension, *Canning Tomatoes*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
