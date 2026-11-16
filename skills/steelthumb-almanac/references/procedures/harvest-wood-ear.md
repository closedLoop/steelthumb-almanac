---
type: Procedure
title: 'Harvest, dehydrate, safely rehydrate, and cook wood ear mushrooms (Auricularia spp.)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/wood-ear.md
  claims:
    - id: harv-wea-fungi-nature-distinction
      kind: descriptive
      statement: 'Wood ear harvest handles saprotrophic basidiomycete Auricularia fungi fruiting bodies rather than true plants; fresh fruiting bodies lack a plant waxy cuticle and contain 85 to 95 percent water.'
      quantity:
        property: fresh_fruiting_body_water_content
        min: 85
        max: 95
        unit: percent
      evidence:
        - source_id: pmc_postharvest_spoilage
          relation: qualifies
    - id: harv-wea-emergence-yield
      kind: descriptive
      statement: 'After bag slitting, Auricularia primordia appear in 7 to 9 days at 22 to 28 degrees C and 85 to 90 percent RH, yielding around 131.7 g fresh weight per bag (53.1 percent biological efficiency in optimized supplemented sawdust).'
      quantity:
        property: pin_emergence_time
        min: 7
        max: 9
        unit: day
      evidence:
        - source_id: pmc_hybrid_auricularia
          relation: supports
        - source_id: pmc_cornea_bag
          relation: supports
    - id: harv-wea-cold-storage-window
      kind: descriptive
      statement: 'Freshly harvested edible mushroom fruiting bodies retain quality for roughly 5 to 7 days under refrigeration at 4 degrees C compared with 1 to 3 days at 20 to 25 degrees C ambient temperatures.'
      quantity:
        property: refrigerated_shelf_life
        min: 5
        max: 7
        unit: day
      evidence:
        - source_id: pmc_postharvest_spoilage
          relation: qualifies
    - id: harv-wea-dehydration-preservation
      kind: recommendation
      statement: 'Dry surplus fresh wood ears cleanly for 8 to 10 hours without pre-blanching; for freezing, dip and steam- or water-blanch for 5 to 9 minutes, and process unpickled low-acid mushrooms exclusively by pressure canning rather than boiling-water bath canning.'
      quantity:
        property: dehydration_duration
        min: 8
        max: 10
        unit: hour
      evidence:
        - source_id: psu_preserve
          relation: supports
    - id: harv-wea-bongkrekic-soak-prevention
      kind: recommendation
      statement: 'Never soak dried wood ear mushrooms longer than 24 hours or multi-day intervals at warm ambient temperatures, because Burkholderia gladioli pv. cocovenenans grows at 30 to 37 degrees C and produces heat-stable, potentially fatal bongkrekic acid (reported case fatality up to 50 to 60 percent) at 22 to 30 degrees C that normal boiling cannot destroy; soak briefly right before cooking or soak refrigerated at or below 4 degrees C and discard any slimy or off-smelling batch.'
      quantity:
        property: toxin_production_temperature_window
        min: 22
        max: 30
        unit: degC
      evidence:
        - source_id: cfs_bongkrekic_acid
          relation: supports
        - source_id: pmc_bongkrekic_case
          relation: supports
    - id: harv-wea-gyromitra-exclusion
      kind: recommendation
      statement: 'Keep cultivated laterally wood-anchored Auricularia ears distinct from wild spring brain-capped false morels (Gyromitra esculenta and G. venenata), which grow mostly on soil or duff atop hollow chambered stems, are not commercially wood-cultivated, and contain 909 to 11,237 mg/kg dry weight volatile gyromitrin hydrolyzed to neurotoxic/hepatotoxic monomethylhydrazine (MMH, ~6 hour onset, 2 to 4 percent acute fatality).'
      evidence:
        - source_id: fda_bad_bug_book
          relation: supports
        - source_id: pmc_gyromitra_als
          relation: supports
        - source_id: psu_preserve
          relation: qualifies
sources:
  - id: pmc_hybrid_auricularia
    title: 'PMC10643175: Interspecies hybridization between Auricularia cornea and Auricularia heimuer'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/'
  - id: pmc_cornea_bag
    title: 'PMC9942997: Modeling cultivation substrate of Auricularia cornea Native to Iran'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/'
  - id: pmc_postharvest_spoilage
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
  - id: cfs_bongkrekic_acid
    title: 'Hong Kong Centre for Food Safety (2024): Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods'
    resource: 'https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html'
  - id: pmc_bongkrekic_case
    title: 'PMC11661036: Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/'
  - id: fda_bad_bug_book
    title: 'US FDA Bad Bug Book (2nd Ed.): Gyromitrin and Mushroom Toxins'
    resource: 'https://www.fda.gov/media/83271/download'
  - id: pmc_gyromitra_als
    title: 'PMC11103407: False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/'
---

This harvest and preparation procedure applies to **[wood ear mushrooms (*Auricularia* spp.)](../crops/wood-ear.md)**, which are **cultivated basidiomycete fungi fruiting bodies rather than true plants**.<a id="harv-wea-fungi-nature-distinction"></a>[^pmc_postharvest_spoilage]

## 1. Harvest Timing & Clean Removal

<a id="harv-wea-emergence-yield"></a>
Under favorable fruiting conditions (`22–28 C` and `85–90% RH` after bag slitting), *Auricularia* primordia emerge in **`7–9 days`**[^pmc_hybrid_auricularia] and expand into pliable, translucent-brown or purplish-tan gelatinous ear clusters. Optimized beech-sawdust + wheat-bran bag trials (*A. cornea*) averaged **`131.7 g` fresh weight per bag** (**`53.1%` biological efficiency**).[^pmc_cornea_bag]

1. **Harvest window:** Pick clusters when ears reach full pliable expansion with smooth margins and before spores dust neighboring clusters whitish or dry margins curl inward.
2. **Clean removal:** Grip each ear or small cluster close to its lateral bark or bag-slit attachment and twist cleanly off—or trim flush with a sanitized blade—so zero torn stem stubs remain behind to invite secondary molds between flushes.
3. **Dry debris removal:** Brush away sawdust crumbs, bark flakes, or grit with a soft dry brush rather than wet-washing fresh harvests intended for chilled storage.

## 2. Fresh Storage, Dehydration & Freezing

<a id="harv-wea-cold-storage-window"></a>
<a id="harv-wea-dehydration-preservation"></a>
Because fresh fungal fruiting bodies lack a protective waxy plant cuticle and hold **`85–95%` water**, unrefrigerated harvests deteriorate quickly—remaining marketable only **`1–3 days` at `20–25 C`** versus **`5–7 days` at `4 C`** (`qualifies` general fresh mushroom guidance).[^pmc_postharvest_spoilage] Hold fresh ears dry-brushed in breathable paper bags or vented clamshells near `4 C`.

For long-term pantry preservation, thin wood ears excel at air/dehydrator drying and rehydrate cleanly when handled safely:

- **Dehydration:** Arrange cleaned single-layer ears on dehydrator trays **without blanching** and dry for **`8–10 hours`** until crisp and brittle throughout; cool completely before sealing in airtight glass jars away from light and humidity.[^psu_preserve]
- **Freezing (alternative for fresh harvest):** Dip cleaned slices briefly in mild citric-acid or lemon-juice water and **steam- or water-blanch `5–9 minutes`** (matching slice thickness) before cooling and freezing so oxidative enzymes do not degrade thawed texture.[^psu_preserve]
- **Canning constraint:** Mushrooms are low-acid foods; process unpickled mushrooms exclusively in a validated **pressure canner**—never in a boiling-water bath canner.[^psu_preserve]

## 3. Safe Rehydration (Bongkrekic Acid Prevention) & Cooking

<a id="harv-wea-bongkrekic-soak-prevention"></a>
Prolonged ambient soaking of dried wood ear mushrooms poses a lethal food-safety hazard. *Burkholderia gladioli* pv. *cocovenenans* grows rapidly at **`30–37 C`** and generates **bongkrekic acid** optimally at **`22–30 C`**; fatal human outbreaks with **up to `50–60%` case fatality** have resulted from dried black fungus (*Auricularia*) and snow fungus soaked **more than 24 hours to `2–5 days`** at room temperature.[^cfs_bongkrekic_acid][^pmc_bongkrekic_case] Critically, **bongkrekic acid is heat-stable**, so boiling, steaming, or high-heat stir-frying does **not** detoxify contaminated ears once toxin forms.[^cfs_bongkrekic_acid]

1. **Rinse briefly in clean water** in sanitized bowls right before soaking.
2. **Use quick soaking OR cold refrigeration (`<=4 C`):** Either hydrate briefly shortly before cooking or **soak overnight strictly inside a refrigerator (`<=4 C`)**; never soak wood ear on a warm kitchen counter overnight or beyond `24 hours`.[^cfs_bongkrekic_acid][^pmc_bongkrekic_case]
3. **Discard abnormal batches immediately:** Throw away any soaked batch showing sour, putrid odors or a slimy mucus film—do not attempt to rescue or boil it.[^cfs_bongkrekic_acid]
4. **Cook thoroughly:** Simmer in soups or high-heat stir-fry well past steaming hot before eating; use a vented splatter screen or stir attentively because trapped moisture pockets inside wood ears pop sharply in hot oil.

## 4. Toxic Lookalike Boundary: Wild *Gyromitra* False Morels

<a id="harv-wea-gyromitra-exclusion"></a>
Separate cultivated, laterally wood-anchored [wood ear](../crops/wood-ear.md) strictly from wild spring **false morels** (*Gyromitra esculenta*, *G. venenata*, and *Verpa bohemica*). Unlike smooth/veined rubbery wood-ear flaps growing out of inoculated hardwood logs or sawdust bags, false morels are uncultivated forest-soil/duff spring ascomycetes bearing **wrinkled, convoluted brain-like caps atop distinct hollow or chambered pale stems**, and **false morels are not commercially cultivated**.[^fda_bad_bug_book]

Analytical surveys measured **`909–2,444 mg/kg` DW gyromitrin** in *G. esculenta* and **`1,067–11,237 mg/kg` DW** in *G. venenata* (versus undetectable in sampled *G. gigas*).[^pmc_gyromitra_als] Ingested gyromitrin hydrolyzes into volatile **monomethylhydrazine (`MMH`)**, producing gastrointestinal illness, ataxia, hemolysis, hepatic necrosis, and seizures around **`~6 hours`** after eating (**`2–4%` acute mortality** in US FDA records), alongside pyridoxal 5-phosphate / GABA disruption and DNA genotoxicity risk in slow `NAT2` acetylators.[^fda_bad_bug_book][^pmc_gyromitra_als] Home drying or casual cooking cannot reliably render toxic wild mushrooms safe—never eat unverified wild-foraged "ears" or brain-capped spring fungi.[^psu_preserve]

## Footnotes

[^pmc_hybrid_auricularia]: Qian et al. (2023) — *Interspecies hybridization between Auricularia cornea and Auricularia heimuer* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/`).
[^pmc_cornea_bag]: Jahedi et al. (2023) — *Modeling cultivation substrate of Auricularia cornea Native to Iran* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/`).
[^pmc_postharvest_spoilage]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
[^cfs_bongkrekic_acid]: Hong Kong Centre for Food Safety (2024) — *Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods* (`https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html`).
[^pmc_bongkrekic_case]: Shi et al. (2024) — *Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/`).
[^fda_bad_bug_book]: US FDA *Bad Bug Book* (2nd Ed.) — *Gyromitrin and Mushroom Toxins* (`https://www.fda.gov/media/83271/download`).
[^pmc_gyromitra_als]: Lagrange et al. (2024) — *False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/`).
