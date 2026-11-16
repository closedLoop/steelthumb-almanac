---
type: Procedure
title: 'Manage and Contain Garlic Mustard (Alliaria petiolata)'
description: Non-planting North American biosecurity rule, 6–8 week pre-shatter spring pulling protocol, clean taproot extraction, and seed-safe bagging or solarization.
status: draft
sources:
  - id: psu_garlic_mustard
    title: 'Penn State Extension — Garlic Mustard'
    resource: 'https://extension.psu.edu/garlic-mustard'
  - id: umn_garlic_mustard
    title: 'University of Minnesota Extension — Garlic Mustard'
    resource: 'https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/garlic-mustard'
  - id: uiuc_garlic_mustard
    title: 'University of Illinois Extension — Garlic Mustard Land Manager Info Sheet'
    resource: 'https://extension.illinois.edu/sites/default/files/garlic_mustard_managers_infosheet.pdf'
  - id: vt_garlic_mustard
    title: 'Virginia Tech FREC — Exotic Invasive of the Quarter: Garlic Mustard (Gagnon 2012)'
    resource: 'https://forestupdate.frec.vt.edu/content/dam/forestupdate_frec_vt_edu/newsletter/archives/2012/garlicmustard.pdf'
  - id: ncsu_alliaria
    title: 'NC State Extension Plant Toolbox — Alliaria petiolata'
    resource: 'https://plants.ces.ncsu.edu/plants/alliaria-petiolata/'
  - id: rhs_alliaria
    title: 'RHS — Alliaria petiolata Plant Details (Native UK Pollinator Context)'
    resource: 'https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/garlic-mustard.md
  claims:
    - id: contain-garlic-mustard-no-sow-rule
      kind: recommendation
      statement: 'Do not intentionally sow seeds, transplant rosettes, or distribute living plants outdoors in North America (prohibited by noxious weed statutes in Minnesota and restricted across multiple states); cultivate deliberately only in statutory-compliant Eurasian native-range settings where local biological controls exist.'
      evidence:
        - source_id: umn_garlic_mustard
          relation: supports
        - source_id: ncsu_alliaria
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
        - source_id: rhs_alliaria
          relation: qualifies
    - id: contain-garlic-mustard-pull-window
      kind: recommendation
      statement: 'Target existing North American stands for 5–10 consecutive years at >=90% annual removal during the 6–8 week moist-soil spring window prior to green silique maturity, gripping low on stems to pull the entire kinked taproot, and halt pulling once summer pods dry and begin shattering.'
      quantity:
        property: seedbank_depletion_campaign
        unit: yr
        min: 5
        max: 10
      evidence:
        - source_id: uiuc_garlic_mustard
          relation: supports
        - source_id: psu_garlic_mustard
          relation: supports
        - source_id: umn_garlic_mustard
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
    - id: contain-garlic-mustard-bag-dispose
      kind: recommendation
      statement: 'Never leave uprooted bolted stems on the ground or add them to garden compost, because green pulled pods still mature viable seed; double-bag, solarize in sealed plastic bags, or burn/dispose per state statutory noxious-weed rules.'
      evidence:
        - source_id: psu_garlic_mustard
          relation: supports
        - source_id: uiuc_garlic_mustard
          relation: supports
        - source_id: ncsu_alliaria
          relation: supports
        - source_id: umn_garlic_mustard
          relation: qualifies
---

This containment and stewardship procedure replaces conventional "planting outdoors" instructions for [Garlic mustard](../crops/garlic-mustard.md) (*Alliaria petiolata*), aligning woodland harvest directly with invasive seedbank depletion.

## Purpose and Legal Scope

<a id="contain-garlic-mustard-no-sow-rule"></a>
- **North America (No Outdoor Sowing):** Never broadcast-sow or transplant garlic mustard into gardens, yard edges, or forest understories in North America. Several jurisdictions legally restrict propagation or transport (e.g., Minnesota's Restricted Noxious Weed ban[^umn_garlic_mustard], plus noxious listings across CT, MA, NH, OR, VT, WV, WA, AL, and NC[^vt_garlic_mustard][^ncsu_alliaria]). Replace shade groundcover intentions with native woodland species such as wild ginger, woodland violets, or native *Cryptotaenia canadensis*[^ncsu_alliaria][^umn_garlic_mustard].
- **Eurasian Native Range (Statutory Check):** Only gardeners within native UK/European ecosystems where specialist insects and pathogens regulate populations (`69` insects and `7` fungi documented[^vt_garlic_mustard]) and RHS recognizes hedge-garlic as a native pollinator border plant (`Anthocharis cardamines` orange-tip butterfly host) should intentionally maintain or sow *A. petiolata*[^rhs_alliaria]. Even in Eurasian borders, clip fading pods early if tight beds need control.

## Spring Containment & Pulling Protocol

<a id="contain-garlic-mustard-pull-window"></a>
1. **Verify ID before pulling:** Crush a single leaf for garlic scent and dig a test plant to confirm the white S-shaped kinked taproot rather than native toothworts, trilliums, or sweet cicely[^vt_garlic_mustard].
2. **Pull in the `6–8 week` moist-spring pre-shatter window:** Begin as soon as spring soils thaw enough to pull cleanly—ideally before white 4-petal racemes open or while pods remain soft and unformed[^uiuc_garlic_mustard][^psu_garlic_mustard]. Grasp second-year stems firmly at the soil crown and pull steadily upward to extract the upper crown and kinked taproot whole (garlic mustard does **not** regrow from stray broken root fragments left deep in soil, unlike rhizomatous weeds[^psu_garlic_mustard]). If pulled ground is hard or fragile native wildflowers interlace stems, cut flowering stalks cleanly at soil level or flush below the crown before bloom opens (`repeated re-cuts` if resprouting nodes appear)[^vt_garlic_mustard][^ncsu_alliaria].
3. **Respect the hard stop once pods turn tan/dry:** Once green siliques fade toward tan and dry out (`June+`), **stop pulling and walking through stands**; mechanical shaking triggers ballistic seed shatter and embeds seeds in boot treads[^uiuc_garlic_mustard][^vt_garlic_mustard]. Clean mud from boots, clothes, and tools before entering uninfested woods[^uiuc_garlic_mustard][^vt_garlic_mustard].
4. **Sustain `>= 90%` removal for `5–10 years`:** Because shed seed stays dormant through cold winter stratification (`>= 8 months`) and persists `5–10 years` in woodland humus, commit to annual spring follow-up removing at least `90%` of bolting plants every year until germination ceases[^uiuc_garlic_mustard][^umn_garlic_mustard][^psu_garlic_mustard].

## Post-Pulling Disposal & Biosecurity

<a id="contain-garlic-mustard-bag-dispose"></a>
5. **Never pile pulled plants on site or compost:** Penn State and Virginia Tech emphasize that pulled second-year stems retain enough moisture and sugars to finish ripening viable seeds inside attached green siliques even while lying uprooted on soil or compost heaps[^psu_garlic_mustard][^vt_garlic_mustard][^ncsu_alliaria].
6. **Follow legal local disposal rules:** Place pulled bolters into heavy contractor bags at the patch, seal tightly, and solarize bags in full sun for several days to cook seed viability[^uiuc_garlic_mustard]; then burn under permit or landfill-bag *only* where permitted by state statute (Minnesota specifically forbids putting garlic mustard in household garbage headed for landfills and requires permitted burning or approved noxious-weed disposal)[^umn_garlic_mustard].

---
[^psu_garlic_mustard]: [Penn State Extension — Garlic Mustard](https://extension.psu.edu/garlic-mustard)
[^umn_garlic_mustard]: [University of Minnesota Extension — Garlic Mustard](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/garlic-mustard)
[^uiuc_garlic_mustard]: [University of Illinois Extension — Garlic Mustard Land Manager Info Sheet PDF](https://extension.illinois.edu/sites/default/files/garlic_mustard_managers_infosheet.pdf)
[^vt_garlic_mustard]: [Virginia Tech FREC — Exotic Invasive of the Quarter: Garlic Mustard PDF](https://forestupdate.frec.vt.edu/content/dam/forestupdate_frec_vt_edu/newsletter/archives/2012/garlicmustard.pdf)
[^ncsu_alliaria]: [NC State Extension Plant Toolbox — *Alliaria petiolata*](https://plants.ces.ncsu.edu/plants/alliaria-petiolata/)
[^rhs_alliaria]: [RHS — *Alliaria petiolata* Plant Details](https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details)
