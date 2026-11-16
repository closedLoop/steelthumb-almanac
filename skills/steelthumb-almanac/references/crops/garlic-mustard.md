---
type: Crop
title: 'Garlic Mustard (Alliaria petiolata)'
description: Cool-shade Eurasian biennial brassica prized historically as pre-bolt garlic greens and horseradish-like roots, but strictly regulated and discouraged from outdoor sowing in North America due to severe forest-understory invasion and allelopathic mycorrhizal disruption.
status: draft
sources:
  - id: grin_alliaria
    title: 'USDA ARS GRIN-Global — Alliaria petiolata (M. Bieb.) Cavara & Grande'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2210'
  - id: ncsu_alliaria
    title: 'NC State Extension Plant Toolbox — Alliaria petiolata'
    resource: 'https://plants.ces.ncsu.edu/plants/alliaria-petiolata/'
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
  - id: cornell_garlic_mustard
    title: 'Cornell Cooperative Extension Erie County — Garlic Mustard'
    resource: 'https://erie.cce.cornell.edu/invasive-species/garlic-mustard'
  - id: usda_ars_sinigrin
    title: 'USDA ARS — Edaphic Controls on Phytochemistry of Alliaria petiolata (Abts et al. 2006)'
    resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=202543'
  - id: nyisri_decline
    title: 'New York Invasive Species Research Institute — Garlic Mustard Populations Decline Over Time'
    resource: 'https://www.nyisri.org/2016/06/garlic-mustard-populations-decline-time/'
  - id: natgeo_garlic_mustard
    title: 'National Geographic — Invasive Garlic Mustard Hurts Native Species—And Has Cyanide'
    resource: 'https://www.nationalgeographic.com/environment/article/garlic-mustard-toxic-invader-power-waning-edible-cyanide'
  - id: rhs_alliaria
    title: 'RHS — Alliaria petiolata Plant Details (Native UK Pollinator Context)'
    resource: 'https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  claims:
    - id: garlic-mustard-taxon-biennial
      kind: descriptive
      statement: 'Alliaria petiolata is a shade-tolerant biennial in Brassicaceae native to Europe, western/central Asia, and North Africa: year-1 seedlings form overwintering basal rosettes (<20 cm tall) followed in year 2 by 0.5–1.0 m (2–3.5 ft) bolted stems bearing 4-petaled white flowers and 20–70 mm shattering siliques.'
      quantity:
        property: bolted_plant_height
        unit: m
        min: 0.5
        max: 1.0
      evidence:
        - source_id: grin_alliaria
          relation: supports
        - source_id: rhs_alliaria
          relation: supports
        - source_id: psu_garlic_mustard
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
    - id: garlic-mustard-north-america-invasive
      kind: descriptive
      statement: 'In North America, Alliaria petiolata is an aggressive, often legally restricted invasive species (banned from planting/propagation in Minnesota and regulated across multiple states) whose root glucosinolates disrupt native mycorrhizae, exclude spring wildflowers, kill native Pieris butterfly larvae, and maintain 5–10 year soil seedbanks (up to 7,900–10,000 seeds per plant).'
      quantity:
        property: soil_seedbank_viability
        unit: yr
        min: 5
        max: 10
      evidence:
        - source_id: umn_garlic_mustard
          relation: supports
        - source_id: uiuc_garlic_mustard
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
        - source_id: cornell_garlic_mustard
          relation: supports
        - source_id: usda_ars_sinigrin
          relation: supports
        - source_id: nyisri_decline
          relation: qualifies
        - source_id: rhs_alliaria
          relation: qualifies
    - id: garlic-mustard-diagnostics-lookalikes
      kind: descriptive
      statement: 'Verify true garlic mustard by crushing leaves for sharp garlic scent, checking scallop-toothed heart-shaped year-1 leaves turning triangular on year-2 stems, and digging the characteristic S-shaped kinked white taproot before uprooting mixed-woodland native lookalikes (wild ginger, violets, toothworts, sweet cicely) or mint-scented square-stemmed creeping Charlie.'
      evidence:
        - source_id: psu_garlic_mustard
          relation: supports
        - source_id: umn_garlic_mustard
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
        - source_id: ncsu_alliaria
          relation: supports
    - id: garlic-mustard-chemistry-cyanide-caution
      kind: descriptive
      statement: 'Crushed or chewed Alliaria petiolata tissues generate pungent sulfur compounds from glucosinolates (sinigrin, glucotropaeolin) alongside hydrogen cyanide (HCN) peaking in young spring leaves; avoid frequent raw excess, check sites for herbicide spraying, and chop/rest or cook greens to volatilize HCN.'
      evidence:
        - source_id: natgeo_garlic_mustard
          relation: supports
        - source_id: usda_ars_sinigrin
          relation: supports
        - source_id: vt_garlic_mustard
          relation: supports
        - source_id: ncsu_alliaria
          relation: qualifies
---

**Garlic mustard** (*Alliaria petiolata* (M. Bieb.) Cavara & Grande) is a cool-shade Eurasian biennial herb traditionally used as a mild garlic-flavored spring potherb ("sauce-alone") and horseradish-pungent root condiment, **yet in North America it is an aggressive regulated forest invader that should be harvested and contained—never broadcast-sown.**

> [!WARNING]
> **Ecological & Legal Alert (North America):** Do **NOT** sow, transplant, propagate, sell, or share *Alliaria petiolata* outdoors in invaded North American regions. Minnesota lists it as a **Restricted Noxious Weed** (illegal to plant, propagate, or dispose in municipal landfills), and Connecticut, Massachusetts, Vermont, New Hampshire, Oregon, Washington, West Virginia, Alabama, and North Carolina maintain noxious/invasive restrictions[^umn_garlic_mustard][^vt_garlic_mustard][^ncsu_alliaria]. Manage existing North American stands strictly as **foraged containment harvests** (bagging reproductive stems before seed shatter), keeping outdoor planting strictly limited to statutory-compliant European/Asian native-range habitats where natural enemies check spread[^rhs_alliaria][^vt_garlic_mustard].

## Botanical Lifecycle and Regional Ecology

<a id="garlic-mustard-taxon-biennial"></a>
USDA GRIN places *Alliaria petiolata* (Brassicaceae; native to Europe, western and central Asia, and North Africa) as a shade-tolerant biennial producing compact, kidney-to-heart-shaped (`cordate`) dark evergreen basal rosettes (`< 20 cm` / `< 8 in` tall, leaves up to `18 cm` wide) in year 1, followed in spring of year 2 by `0.5–1.0 m` (`2–3.5 ft`) bolted racemes bearing button clusters of `~6 mm` 4-petaled white cross flowers (`March–May`)[^grin_alliaria][^psu_garlic_mustard][^vt_garlic_mustard][^rhs_alliaria]. Elongated `20–70 mm` 4-sided seed pods (`siliques`) pack two rows of shiny black seeds that catapult several feet outward when pods dry and shatter in summer (`June+`)[^ncsu_alliaria][^psu_garlic_mustard][^vt_garlic_mustard]. *(Note: NC State's generic template lists division/seed propagation alongside a clear instruction to plant native substitutes instead; Penn State clarifies garlic mustard reproduces solely by seed and does **not** regenerate from detached root tips.[^ncsu_alliaria][^psu_garlic_mustard])*

<a id="garlic-mustard-north-america-invasive"></a>
Why outdoor sowing is hazardous outside Eurasia: whereas 69 specialist insect herbivores and 7 fungi check *Alliaria petiolata* in Europe (where RHS recommends it for native orange-tip butterflies)[^vt_garlic_mustard][^rhs_alliaria], North American woods lack these controls. Plants produce `~360` seeds on average and up to `7,900–10,000` seeds per vigorous stem, tolerate dense deciduous shade and wide soil pH (`acid` to `alkaline`), exude allelopathic glucosinolates (`sinigrin`, `glucotropaeolin`) that degrade ectomycorrhizal and arbuscular mycorrhizal fungi needed by native oaks, trilliums, toothworts, and spring ephemerals, and fatally lure endangered West Virginia white butterflies (*Pieris virginiensis*) to lay eggs whose larvae die on garlic mustard foliage[^vt_garlic_mustard][^umn_garlic_mustard][^uiuc_garlic_mustard][^usda_ars_sinigrin][^cornell_garlic_mustard]. While Illinois/NYISRI studies document natural negative soil feedbacks and lower *sinigrin* investment after `20–30 years` in older invaded sites, preventing new dispersal and protecting uninvaded woodland understories remains universal ecological consensus[^nyisri_decline][^natgeo_garlic_mustard].

## Quick Reference

| Topic | Operational Summary | Authoritative Claim / Guide |
| --- | --- | --- |
| **Material & Legal Status** | *Alliaria petiolata*; **do NOT sow outdoors in North America** (banned/restricted noxious invader in multiple states). Native-range Eurasian sites only where permitted. | [`#garlic-mustard-north-america-invasive`](#garlic-mustard-north-america-invasive), [Manage & Contain](../procedures/manage-and-contain-garlic-mustard.md) |
| **Site, Soil & pH** | Deep to partial shade in moist to damp woodlands, roadsides, and hedgerows; tolerates clay, loam, or sand across `acid (<6.0)` to `alkaline (>8.0)` pH. | [`#garlic-mustard-taxon-biennial`](#garlic-mustard-taxon-biennial), [`#garlic-mustard-north-america-invasive`](#garlic-mustard-north-america-invasive) |
| **Containment vs Sowing** | Never broadcast outdoors in invaded regions; deplete `5–10 yr` soil seedbank by pulling `6–8 wk` moist-spring window *before* dry summer silique shatter (`>=90%` removal `5–10 yr`). | [Manage & Contain](../procedures/manage-and-contain-garlic-mustard.md) |
| **Disposal & Sanitation** | **Never compost** pulled bolters (green siliques still finish viable seeds off the root); bag and solarize or follow local noxious-weed disposal law. | [Manage & Contain](../procedures/manage-and-contain-garlic-mustard.md) |
| **Diagnostics / Lookalikes** | Confirm **garlic smell + simple toothed heart/triangular leaf + S-kinked taproot** vs toothworts (compound), violets/wild ginger (no garlic smell), or creeping Charlie (square stem, mint odor). | [`#garlic-mustard-diagnostics-lookalikes`](#garlic-mustard-diagnostics-lookalikes) |
| **Harvest & Culinary Prep** | Mild pre-bolt yr-1 rosettes & tender flower buds contrast with bitter summer stalks; S-kinked clean taproots offer horseradish heat; harvest only herbicide-free patches. | [Harvest Garlic Mustard](../procedures/harvest-garlic-mustard.md) |
| **Safety & Chemistry** | Fresh leaves release volatile hydrogen cyanide (`HCN`) plus glucosinolates when cut; chop and rest briefly or cook thoroughly (blanch/sauté) and avoid frequent raw excess. | [`#garlic-mustard-chemistry-cyanide-caution`](#garlic-mustard-chemistry-cyanide-caution), [Harvest Garlic Mustard](../procedures/harvest-garlic-mustard.md) |
| **Sources & Gaps** | 11 fetched sources across GRIN, PSU, UMN, UIUC, VT, Cornell, NC State, USDA ARS, NYISRI, NatGeo, RHS; gaps documented in dossier. | [Research Dossier](../sources/garlic-mustard-research.md) |

## Lookalike Diagnostics and Phytochemical Food Safety

<a id="garlic-mustard-diagnostics-lookalikes"></a>
Before pulling patches or harvesting leaves, confirm three interlocking traits to avoid damaging native spring flora:
1. **Garlic scent on bruising:** Crush any leaf—year-1 or year-2 garlic mustard gives an unmistakable garlic-mustard odor (strongest fresh in spring; fades slightly later in summer)[^ncsu_alliaria][^natgeo_garlic_mustard].
2. **Leaf & stem architecture:** Year-1 basal leaves are simple, rounded-kidney (`cordate`), net-veined, with wavy-scallop (`crenate-dentate`) teeth (`up to 18 cm` wide); year-2 bolting leaves turn smaller (`~6–8 cm`), triangular-pointed, alternating up an upright rounded stem (`0.5–1.0 m`)[^vt_garlic_mustard][^ncsu_alliaria]. Distinguish cleanly from:
   - *Toothworts (`Cardamine` spp.):* deeply divided palmately compound leaflets[^psu_garlic_mustard][^vt_garlic_mustard].
   - *Wild ginger (`Asarum`) & woodland violets (`Viola`):* unsplit kidney leaves lacking any garlic smell[^umn_garlic_mustard].
   - *Creeping Charlie (`Glechoma hederacea`):* square Lamiaceae stems, opposite leaves, lavender-blue flowers, and minty/earthy scent[^umn_garlic_mustard].
3. **S-shaped kinked white taproot:** Dig or lift a root to see the signature right-angle bend or `S`-kink right beneath the crown before clearing contested understory stands alongside native trilliums or sweet cicely[^vt_garlic_mustard][^psu_garlic_mustard].

<a id="garlic-mustard-chemistry-cyanide-caution"></a>
Cell disruption in *Alliaria petiolata* hydrolyzes glucosinolates (`sinigrin`, `glucotropaeolin`) into pungent sulfur mustard oils while also releasing volatile **hydrogen cyanide (`HCN`)**, whose concentration peaks in young spring foliage[^usda_ars_sinigrin][^natgeo_garlic_mustard]. Nutritional/chemical researcher Don Cipollini notes (via National Geographic coverage) that garlic mustard holds less cyanide than unprocessed cassava or lima beans and that **chopping greens finely and resting several minutes, soaking, or cooking** drops HCN to negligible levels and softens bitterness; keep occasional raw salad/pesto portions modest rather than consuming heavy daily raw quantities[^natgeo_garlic_mustard]. Never forage patches exposed to spring or fall non-selective glyphosate sprays or roadside runoff[^vt_garlic_mustard][^natgeo_garlic_mustard].

---
[^grin_alliaria]: [USDA ARS GRIN-Global — *Alliaria petiolata* Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2210)
[^ncsu_alliaria]: [NC State Extension Plant Toolbox — *Alliaria petiolata*](https://plants.ces.ncsu.edu/plants/alliaria-petiolata/)
[^psu_garlic_mustard]: [Penn State Extension — Garlic Mustard](https://extension.psu.edu/garlic-mustard)
[^umn_garlic_mustard]: [University of Minnesota Extension — Garlic Mustard](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/garlic-mustard)
[^uiuc_garlic_mustard]: [University of Illinois Extension — Garlic Mustard Land Manager Info Sheet PDF](https://extension.illinois.edu/sites/default/files/garlic_mustard_managers_infosheet.pdf)
[^vt_garlic_mustard]: [Virginia Tech FREC — Exotic Invasive of the Quarter: Garlic Mustard PDF](https://forestupdate.frec.vt.edu/content/dam/forestupdate_frec_vt_edu/newsletter/archives/2012/garlicmustard.pdf)
[^cornell_garlic_mustard]: [Cornell CCE Erie County — Garlic Mustard](https://erie.cce.cornell.edu/invasive-species/garlic-mustard)
[^usda_ars_sinigrin]: [USDA ARS — Edaphic Controls on Phytochemistry of *Alliaria petiolata*](https://www.ars.usda.gov/research/publications/publication/?seqNo115=202543)
[^nyisri_decline]: [NYISRI — Garlic Mustard Populations Likely to Decline](https://www.nyisri.org/2016/06/garlic-mustard-populations-decline-time/)
[^natgeo_garlic_mustard]: [National Geographic — Invasive Garlic Mustard & Cyanide](https://www.nationalgeographic.com/environment/article/garlic-mustard-toxic-invader-power-waning-edible-cyanide)
[^rhs_alliaria]: [RHS — *Alliaria petiolata* Plant Details](https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details)
