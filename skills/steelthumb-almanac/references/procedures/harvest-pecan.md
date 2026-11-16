---
title: 'Harvest, Cure, and Store Pecans'
type: Procedure
status: draft
summary: 'Postharvest workflow for Carya illinoinensis pecans covering shuck-split timing, rapid ground recovery, forced-air kernel curing to ~4% moisture, odor/ammonia isolation, and 0 F freezer storage to prevent lipid rancidity.'
tags:
  - harvest
  - postharvest
  - storage
  - pecan
  - lipid-rancidity
sources:
  - id: mu_af1002
    title: 'Growing Pecans in Missouri (AF1002-2022)'
    resource: 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf'
    publisher: University of Missouri Center for Agroforestry
    year: 2022
  - id: nmsu_h620
    title: 'Storing Pecans (Guide H-620)'
    resource: 'https://pubs.nmsu.edu/_h/H620/index.html'
    publisher: New Mexico State University Extension
    year: 2005
  - id: ucfs_8406
    title: 'Nuts: Safe Methods for Consumers to Handle, Store, and Enjoy (ANR Publication 8406)'
    resource: 'https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2010
  - id: uga_b1332
    title: 'Nutritional, Environmental, and Cultural Disorders of Pecan (Bulletin 1332)'
    resource: 'https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/'
    publisher: University of Georgia Cooperative Extension
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pecan.md
  claims:
    - id: harvest-pecan-shuck-split-and-pickup
      kind: recommendation
      statement: 'Initiate pecan shaking and collection as soon as green shucks split brownish-black, curl back from shells, and first nuts drop naturally in late September to October, picking nuts promptly off bare or tarp-covered orchard floors.'
      evidence:
        - source_id: mu_af1002
          relation: supports
        - source_id: uga_b1332
          relation: qualifies
          note: 'Early humid-warm premature vivipary sprouting can occur inside unsplit green shucks before normal drop'
    - id: harvest-pecan-dry-to-4-percent
      kind: recommendation
      statement: 'Dry freshly harvested pecans rapidly from 25 to 30% early-harvest kernel moisture down to ~4% moisture using circulated dry air rather than slow 3 to 4 week outdoor piles, and avoid washing in-shell nuts before storage.'
      quantity:
        property: cured_kernel_moisture
        value: 4
        unit: percent
      evidence:
        - source_id: nmsu_h620
          relation: supports
        - source_id: ucfs_8406
          relation: supports
    - id: harvest-pecan-freezer-storage
      kind: recommendation
      statement: 'Because pecan kernels contain 73 to 75% mostly unsaturated oils (oleic and linoleic acids), keep cured in-shell or shelled pecans at 32 to 36 F (65-70% RH) for 12 to 18 months or sealed airtight at 0 F (-18 C) for 2 to 5 years, isolated from odors and ammonia leaks.'
      quantity:
        property: freezer_storage_temperature
        value: 0
        unit: degF
      evidence:
        - source_id: nmsu_h620
          relation: supports
        - source_id: mu_af1002
          relation: supports
        - source_id: ucfs_8406
          relation: supports
---

# Harvest, Cure, and Store Pecans

This procedure applies to [Pecan (*Carya illinoinensis*)](../crops/pecan.md) from autumn shuck split through shelling and long-term lipid-preserving cold storage.

## 1. Track Shuck-Split & Shake Promptly

1. **Watch for brownish-black shuck separation:** <a id="harvest-pecan-shuck-split-and-pickup"></a>Starting in late September–early October (later for long-season southern cultivars), inspect sutures of the four-part green shucks[^mu_af1002]. Mature nuts transition out of the "green" kernel-fill stage as shucks split, darken brownish-black, and curl backward to expose the striped brown shell[^mu_af1002].
2. **Mow close and gather rapidly:** Mow cover vegetation short or spread tarps under reachable canopies before knocking/shaking limbs with poles or mechanical trunk shakers once first nuts begin natural drop[^mu_af1002]. Collect nuts swiftly off wet ground with wire nut-roller baskets or clean harvesters to limit mold, wildlife predation, and soil-borne contamination[^mu_af1002][^ucfs_8406].
3. **Inspect stick-tights & vivipary:** Discard scab-fused stick-tights (incomplete fill / bitter tannins)[^uga_b1332]; note that warm humid pre-split conditions can trigger premature sprouting (*vivipary*) inside closed shucks, while excessive autumn heat without moisture triggers shuck decline[^uga_b1332].

## 2. Cure Down Rapidly to ~4% Moisture

1. **Dry early nuts immediately:** <a id="harvest-pecan-dry-to-4-percent"></a>Early-shaken pecans often carry **`25–30%` kernel moisture**, whereas stable storage requires **`~4%` moisture**[^nmsu_h620]. Slow ambient outdoor sun-drying takes `3–4 weeks` and frequently causes molding and shell-lining tannic darkening of kernels; spread nuts in shallow single layers on ventilated screens with ambient forced-air fans (moderate airflow without excess heat) until kernels snap crisply instead of bending[^nmsu_h620].
2. **Do not wash in-shell nuts prior to storage:** Added moisture on dry porous shells promotes mold and bacterial proliferation[^ucfs_8406]. Clean hands and cracking surfaces when shelling.

## 3. Package & Cold/Freeze Against Lipid Rancidity

1. **Guard `73–75%` unsaturated lipids from warmth and oxygen:** <a id="harvest-pecan-freezer-storage"></a>Because roughly `93%` of pecan oil is unsaturated (rich in oxidation-prone linoleic acid), room-temperature (`70 °F`) storage yields acceptable quality for only **`~3 months` shelled / `4 months` in-shell** before stale off-flavors develop[^nmsu_h620][^mu_af1002]:
   - **Refrigeration (`32–40 °F` / `0–4 °C`, ideally `32–36 °F` at `65–70%` RH):** Holds **in-shell pecans ~`12–18 months`** and **shelled halves ~`12 months`** (broken pieces spoil within `1–2 months` due to exposed surface oil films — freeze pieces immediately!)[^nmsu_h620][^ucfs_8406].
   - **Freezer (`0 °F` / `-18 °C`):** Seal intact halves or clean in-shell nuts in oil- and vapor-impermeable airtight containers (heavy freezer bags, tempered glass jars, metal/foil/vacuum films; RH control unnecessary under freezing) to keep fresh flavor **`24 to 60 months` (`2–5 years`)**[^nmsu_h620][^mu_af1002][^ucfs_8406].
2. **Isolate from odors, ammonia & condensation:** Never store pecans with aromatic foods (onions, apples, paint/wood) because kernel oils absorb ambient odors readily[^nmsu_h620]. Keep away from industrial **ammonia** refrigeration leaks — trace ammonia gas permanently turns pecan kernels black[^nmsu_h620]. When pulling jars/bags out of `0 °F` storage, **temper gradually (`45–50 °F` intermediate step)** before opening in a warm room so airborne moisture does not condense directly onto cold kernels[^nmsu_h620].

[^mu_af1002]: University of Missouri Center for Agroforestry, AF1002-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1002.pdf>
[^nmsu_h620]: NMSU Extension Guide H-620: <https://pubs.nmsu.edu/_h/H620/index.html>
[^ucfs_8406]: UC ANR Publication 8406: <https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf>
[^uga_b1332]: UGA Cooperative Extension Bulletin 1332: <https://fieldreport.caes.uga.edu/publications/B1332/nutritional-environmental-and-cultural-disorders-of-pecan/>
