---
type: Procedure
title: 'Harvest, Store, and Ripen Fuzzy Kiwi (Actinidia deliciosa and Actinidia chinensis)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/fuzzy-kiwi.md
  claims:
    - id: hrv-fk-brix-dm-threshold
      kind: recommendation
      statement: >-
        Harvest 'Hayward' kiwifruit hard-firm once black seeds are fully dark, soluble solids
        reach at least 6.2 to 6.5% Brix (minimum 6.2% required to prevent cold-storage flesh
        breakdown), and dry matter hits at least 15.1% (for low-acid lots <1.2% ripe titratable
        acidity) or >=16.1% (when ripe titratable acidity is >=1.2%); pick before autumn freezes.
      quantity:
        property: harvest_minimum_dry_matter
        unit: '%'
        min: 15.1
        max: 16.1
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: ucanr-calag-2012
          relation: supports
    - id: hrv-fk-cold-storage-ethylene-free
      kind: recommendation
      statement: >-
        Snap stems cleanly at the fruit abscission collar to avoid stem punctures, then store
        fuzzy kiwifruit at 0 C (32 F) and 90 to 95% relative humidity in strictly ethylene-free
        cold storage (<0.03 ppm; isolated from apples and pears) for 3 to 6 months before off-vine
        ripening.
      quantity:
        property: cold_storage_duration
        unit: month
        min: 3
        max: 6
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: rhs-kiwi
          relation: qualifies
    - id: hrv-fk-starch-to-sugar
      kind: recommendation
      statement: >-
        Soften stored firm kiwifruit off-vine at room temperature (~20 C) with a mild ethylene
        source (such as an apple or banana inside a loosely closed bag or vented box) until flesh
        yields gently to thumb pressure and starch converts to 12 to 18% soluble solids (Brix).
      quantity:
        property: ripe_soluble_solids
        unit: Brix
        min: 12
        max: 18
      evidence:
        - source_id: osu-pnw507
          relation: supports
        - source_id: ucanr-calag-2012
          relation: supports
        - source_id: rhs-kiwi
          relation: supports
sources:
  - id: osu-pnw507
    title: 'Growing Kiwifruit (PNW 507)'
    resource: 'https://ir.library.oregonstate.edu/downloads/0p096724p'
  - id: ucanr-calag-2012
    title: 'California Agriculture (2012): Consumer-based dry matter and acidity quality standards for Hayward kiwifruit'
    resource: 'https://my.ucanr.edu/repository/fileaccess.cfm?article=93540&p=TJSLNJ'
  - id: auburn-kiwi-flyer
    title: 'Auburn University Green and Golden Kiwifruit Cultivars Release Flyer'
    resource: 'https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf'
  - id: rhs-kiwi
    title: 'How to grow kiwi fruit — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/fruit/kiwi/grow-your-own'
---

Unlike tree-ripened pome or stone fruit, [fuzzy kiwi](../crops/fuzzy-kiwi.md) (*Actinidia deliciosa* and *A. chinensis*) is harvested **firm** once starch reserves and dry matter reach critical thresholds, then converted postharvest to sweet, aromatic 12–18% °Brix eating quality.

## Maturity indexing before autumn frost

1. **Monitor cultivar harvest window:** `'Hayward'` normally reaches harvest readiness in late October to November after 225–240 frost-free days (whereas earlier Auburn golden releases `'AU Golden Dragon'` and `'AU Golden Sunshine'` harvest late August to mid-September in Alabama, and `'AU Gulf Coast Gold'` harvests mid-September to early October—note `'AU Golden Sunshine'` can experience preharvest drop).[^osu-pnw507][^auburn-kiwi-flyer] Always pick before hard freezes injure firm fruit on the vine.[^osu-pnw507]
2. **Test Brix and dry matter (%DMC):** <a id="hrv-fk-brix-dm-threshold"></a>Slice sample fruits across sunlit and shaded vines to verify fully black seeds, and measure juice with a refractometer and flesh dry matter via oven/dehydrator weight loss:
   - Minimum soluble solids: **>=6.2 to 6.5% SSC (°Brix)** before picking; fruit picked below 6.2% SSC fails to sweeten properly and develops internal chilling/flesh breakdown in cold storage.[^osu-pnw507]
   - Dry matter standard (`'Hayward'`, California consumer quality studies): **>=15.1% dry matter** when ripe titratable acidity (RTA) is <1.2%, increasing to **>=16.1% dry matter** when RTA is >=1.2% so starch-to-sugar conversion yields high consumer acceptability.[^ucanr-calag-2012]

## Harvest technique and ethylene-free cold storage

1. **Snap cleanly at the collar:** Twist or snap each firm fruit cleanly at its basal abscission zone so the woody pedicel stays on the vine rather than leaving sharp woody stubs that puncture neighboring fruits in picking buckets or bins.[^osu-pnw507]
2. **Chill promptly in ethylene-free air:** <a id="hrv-fk-cold-storage-ethylene-free"></a>Hold sorted unbruised fruit at **0 °C (32 °F)** and **90 to 95% RH** (line perforated containers with polyethylene liners to curb moisture loss) strictly isolated from apples, pears, or ripening gas (<0.03 ppm ethylene) for **3 to 6 months**.[^osu-pnw507][^rhs-kiwi] Home growers without humidity-controlled coolers can store firm picked fruit in perforated plastic bags inside a clean 0–4 °C refrigerator drawer away from ethylene-producing fruit.[^osu-pnw507][^rhs-kiwi]

## Postharvest starch-to-sugar ripening

<a id="hrv-fk-starch-to-sugar"></a>Bring firm stored kiwifruit to room temperature (~20 °C) in small batches when ready to consume:
- Enclose fruit loosely in a paper or vented poly bag with a ripe apple or banana for 2–4 days (natural ethylene trigger) or leave at room temperature 5–10 days until the flesh yields gently to thumb pressure at the stem shoulder.[^osu-pnw507][^rhs-kiwi]
- During off-vine softening, stored starch hydrolyzes into sugars, elevating soluble solids from ~6.5% at harvest to **12 to 18% °Brix** at prime eating ripeness.[^osu-pnw507][^ucanr-calag-2012] Move softened ripe fruit back to the refrigerator and use within ~1–2 weeks before over-ripening.[^osu-pnw507]

[^osu-pnw507]: Strike, B.C. (2005). Growing Kiwifruit (PNW 507). Oregon State University Extension. https://ir.library.oregonstate.edu/downloads/0p096724p
[^ucanr-calag-2012]: Crisosto, C.H. et al. (2012). Consumer-based quality standards for California kiwifruit (California Agriculture). https://my.ucanr.edu/repository/fileaccess.cfm?article=93540&p=TJSLNJ
[^auburn-kiwi-flyer]: Auburn University Horticulture. Gold and Green Kiwi Fruit Cultivars. https://cws.auburn.edu/shared/files?id=159&filename=Gold-Green-Kiwi-Fruit-Cultivars-IAC-Flyer.pdf
[^rhs-kiwi]: Royal Horticultural Society. How to grow kiwi fruit. https://www.rhs.org.uk/fruit/kiwi/grow-your-own
