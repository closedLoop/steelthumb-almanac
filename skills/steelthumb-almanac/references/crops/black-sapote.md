---
type: Crop
title: 'Black Sapote: Tropical Persimmon and Chocolate Pudding Fruit (Diospyros nigra)'
description: >-
  Cultivation, dioecious pollination, clonal propagation, freeze/flood tolerances, olive-green
  calyx-lift harvesting, off-tree pudding ripening, and unripe/lookalike toxicity guidance for
  black sapote (Diospyros nigra, syn. D. digyna, Ebenaceae).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Diospyros nigra (J. F. Gmel.) Perr. (syn. Diospyros digyna Jacq., Sapota nigra J. F. Gmel.),
    Ebenaceae
  classification: Fruit and nut trees (tropical-to-warm-subtropical evergreen berry tree; chocolate persimmon relative)
  cultivar_note: >-
    Named selections include 'Merida'/'Reineke' (Florida; 7-10 cm, 190-440 g, mean 290 g,
    60-120 kg/tree), 'Bernicker', 'Mossman', 'Cocktail', 'Maher', 'Superb', and 'Ricks Late' (NSW,
    Australia); floral sex expression varies across clones (male-only, hermaphrodite/polygamous,
    and self-incompatible female types).
  claims:
    - id: black-sapote-family-persimmon-contrast
      kind: descriptive
      statement: >-
        Black sapote (Diospyros nigra) belongs to Ebenaceae (true persimmon and velvet apple
        family) rather than Sapotaceae (milky-latex sapodilla and canistel) or Rutaceae
        (non-latex citrus-relative white sapote), producing oblate dark chocolate-brown pudding
        pulp when ripe instead of sticky chicle latex or yellow custard flesh.
      evidence:
        - source_id: grin_black_sapote
          relation: supports
          locator: 'GRIN Taxon 495707: Diospyros nigra (J. F. Gmel.) Perr., syn. D. digyna, Ebenaceae'
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.1-2 (Ebenaceae classification, dark brown ripe pulp, persimmon affinity)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Description & Related Species (Ebenaceae; chocolate-pudding fruit)'
    - id: black-sapote-floral-sex-and-clones
      kind: recommendation
      statement: >-
        Propagate named grafted, shield-budded, or air-layered female/self-fertile clones rather
        than seedlings because seed-grown trees take 5-6 years to fruit, segregate unpredictably,
        and include male-only trees bearing 3-7 clustered gardenia-scented tubular white flowers
        with throat black specks that set no fruit; plant a male or bisexual pollinizer where
        self-incompatible clones are grown.
      quantity:
        property: seedling juvenile phase duration
        min: 5.0
        max: 6.0
        unit: yr
      applicability:
        conditions: >-
          Home-landscape and orchard plantings; 'Merida'/'Reineke' is documented in Florida with
          heavy winter yields (Nov-Jan), while seed retains germination viability several months
          dry and emerges in ~30 days.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.1-3 (Polygamous/dioecious clusters, 3-7 male flowers, shield-budding, 5-6 yr seedlings)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Sections Pollination & Propagation (Self-incompatible clones; dry seed viability & 30 d germ)'
    - id: black-sapote-cold-flood-drought-profile
      kind: descriptive
      statement: >-
        Young black sapote trees are injured or killed below -1 °C (30 °F) and mature trees below
        -2 °C (28 °F), yet the species reaches 1,500-1,800 m (6,000 ft) in frost-sheltered Mexican
        valleys and fruits into June in subtropical Sicily; trees tolerate temporary riverine
        flooding but are moderately drought-sensitive and require regular irrigation during dry
        spells and fruit growth.
      quantity:
        property: mature tree freeze injury threshold
        value: -2.0
        unit: °C
      applicability:
        conditions: >-
          Young trees fail below -1 °C (30 °F) and Southern California coastal frosts kill unsheltered
          seedlings; thrives in 22 °C / 1,100 mm Michoacán agroforestry zones and warm coastal microclimates.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.2 (Cold -1/-2 °C, flood tolerance, moderate drought sensitivity)'
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Sections Climate & Culture (1,500-1,800 m Mexico; SoCal frost injury; stream-bank soils)'
        - source_id: nparks_black_sapote
          relation: supports
          locator: 'NParks Flora 7090 (Moderate moisture demand / drought sensitivity)'
        - source_id: pmc_black_sapote_nsc
          relation: supports
          locator: 'Taretan Michoacán site context (1,100 masl, 22 °C, 1,100 mm rainfall)'
        - source_id: pmc_black_sapote_regeneration
          relation: supports
          locator: 'Sec. 2.1 (Milazzo Sicily cultivation, June harvest)'
    - id: black-sapote-calyx-olive-harvest
      kind: recommendation
      statement: >-
        Harvest full-sized black sapotes with a cutting pole and cloth catch sack only when shiny
        bright green skin shifts to dull, muddy olive-green and the persistent four-lobed calyx
        sepals reflex upward from the fruit shoulder; clip gently to prevent drop bruising, then
        ripen off-tree at ambient room temperature (3-14 days per UF/IFAS; 2-6 days for
        olive-green vs 10 days for bright-green full-size picks per Morton; 3 days documented in
        Sicily) until soft like chocolate pudding.
      quantity:
        property: off-tree ambient ripening window
        min: 3.0
        max: 14.0
        unit: d
      applicability:
        conditions: >-
          Refrigerate fully softened fruit only briefly (a few days) because ripe pulp is too
          soft to ship without bursting; bright-green immature picks turn rubbery and never develop
          sweet chocolate flavor.
      evidence:
        - source_id: edis_black_sapote
          relation: supports
          locator: 'HS1055 p.5-6 (Olive-green color, calyx lifting, pole/sack clip, 3-14 d ripening, 191.7 mg/100 g vit C)'
        - source_id: morton_black_sapote
          relation: qualifies
          locator: 'Section Harvesting & Ripening (2-6 d olive-green vs 10 d bright-green full-size)'
        - source_id: pmc_black_sapote_regeneration
          relation: supports
          locator: 'Sec. 2.1 (Sicily June harvest ripened 3 d at ambient temperature; peel/pulp/seed acids & proanthocyanidins)'
    - id: black-sapote-caustic-unripe-lookalike-risk
      kind: descriptive
      statement: >-
        Never eat unripe black sapote fruits, which are severely astringent, bitter, irritant, and
        caustic enough to serve historically as a Philippine fish poison, while crushed bark and
        leaves act as a blistering skin poultice; also distinguish true D. nigra from the wild
        poisonous Caribbean lookalike Diospyros revoluta (smaller thicker leaves, smaller fruit
        with a square calyx, confused historically under D. ebenaster).
      evidence:
        - source_id: morton_black_sapote
          relation: supports
          locator: 'Sections Related Species & Toxicity (Unripe caustic fish poison, blistering bark/leaf poultice, D. revoluta square-calyx lookalike)'
        - source_id: pmc_black_sapote_metabolites
          relation: qualifies
          locator: 'PMC6918230 (Diospyros digyna leaf esculetin antioxidant & moderate antibacterial activity)'
sources:
  - id: grin_black_sapote
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=495707
  - id: edis_black_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116176/114345
  - id: morton_black_sapote
    resource: https://hort.purdue.edu/newcrop/morton/black_sapote.html
  - id: nparks_black_sapote
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
  - id: pmc_black_sapote_nsc
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
  - id: pmc_black_sapote_metabolites
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
  - id: pmc_black_sapote_regeneration
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
---

# Black Sapote (*Diospyros nigra*)

## Botanical Identity and the Three-Family "Sapote" Distinction

<a id="black-sapote-family-persimmon-contrast"></a>
Black sapote (*Diospyros nigra*, syn. *Diospyros digyna*) is a glossy evergreen tropical persimmon in **Ebenaceae**, not a member of Sapotaceae or Rutaceae[^grin_black_sapote][^edis_black_sapote]. Growers managing mixed "sapote" orchards must treat the four major Almanac sapote crops by botanical family rather than shared common name:

- **Ebenaceae (this crop — chocolate persimmon, no chicle/citrus oils)**: [Black sapote](../crops/black-sapote.md) (*D. nigra*) bears dioecious/polygamous white tubular persimmon-type flowers and large oblate tomato-shaped berries with persistent 4-lobed calyxes that soften into dark brown, custard-pudding pulp; unripe astringency is tannin/caustic-driven rather than chicle latex[^edis_black_sapote][^morton_black_sapote].
- **Sapotaceae (milky-latex trees)**: [Sapodilla](../crops/sapodilla.md) (*Manilkara zapota*) and [canistel](../crops/canistel.md) (*Pouteria campechiana*) ooze sticky white resinous latex from twigs and unripe skins and rely on brown-peel scratch or yellow-orange color cues instead of upward calyx reflexing.
- **Rutaceae (non-latex citrus relative)**: [White sapote](../crops/white-sapote.md) (*Casimiroa edulis*) lacks milky latex altogether, contains aromatic oil glands, handles sharper subtropical chills (`-5 to -6 °C`), and harvests as sweet cream-fleshed drupaceous/pomelike fruits whose peel often turns bitter.

## Quick Reference

| Attribute | Guidance |
| :--- | :--- |
| **Material** | *Diospyros nigra* (syn. *D. digyna*), Ebenaceae[^grin_black_sapote]. Grafted, shield-budded, or air-layered female/self-fertile cultivars (`'Merida'`/`'Reineke'`, `'Bernicker'`, `'Mossman'`, `'Cocktail'`, `'Maher'`, `'Superb'`, `'Ricks Late'`); keep male/bisexual pollinizer if planting self-incompatible clones[^edis_black_sapote][^morton_black_sapote]. |
| **Site / Soil / Climate** | Mature trees tolerate brief freezes only to `-2 °C` (`28 °F`), young trees to `-1 °C` (`30 °F`); thrives from humid lowlands up to `1,500–1,800 m` frost-free Mexican highlands (`1,100 masl`, `22 °C`, `1,100 mm` in Michoacán) and coastal Sicily[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_nsc][^pmc_black_sapote_regeneration]. Tolerates temporary flooding along stream banks, yet needs well-drained mounds on high-water-table rockland and supplemental irrigation in dry spells[^edis_black_sapote][^nparks_black_sapote]. |
| **Planting / Spacing** | Florida yards space grafted trees `7.6–9.1 m` (`25–30 ft`) apart; Morton recommends `>=12 m` (`40 ft`) for unpruned wide canopies[^edis_black_sapote][^morton_black_sapote]. Dig hole `3–4x` rootball diameter or build a `0.6–0.9 m` (`2–3 ft`) mound in flood-prone sites. |
| **Care / Pruning / Fertility** | Feed `6-6-6-2` incrementally from `0.25–0.5 lb` (`4–6x/yr`) young up to `4.0–4.5 lb` (`2–3x/yr`, `16–18 lb/yr`, or `1.4–2.3 kg` `2–3x/yr`) at year 7+, with foliar Zn/Mn/B sprays Apr–Sept and soil `FeSO4` (`7–28 g`) or chelated Fe (`57–113 g`) Jun–Sept[^edis_black_sapote]. Prune lightly after frost danger passes to hold height at `3.6–4.6 m` (`12–15 ft`); avoid heavy pruning (delays fruiting 1–several seasons) and hire arborists above `9.1 m` (`30 ft`)[^edis_black_sapote]. |
| **Diagnostics / Investigate** | **Zero fruit despite heavy bloom** -> inspect flower clusters: `3–7` clustered white flowers with black throat specks = unfruitful male tree (requires topworking or nearby bearing tree), whereas solitary female/bisexual flowers signal self-incompatibility or pollination deficit[^edis_black_sapote][^morton_black_sapote]. **Drought leaf drop / fruit stress** -> unlike sapodilla, `D. nigra` has moderate drought sensitivity and fails to swell fruit without dry-season water[^edis_black_sapote][^nparks_black_sapote]. **Florida pests/diseases** -> virtually free of major pests/diseases in UF/IFAS extension observation[^edis_black_sapote]. |
| **Harvest & Postharvest** | Pick full-size fruit with cutting pole + cloth sack once shiny bright green dulls to **muddy olive-green** and **4-lobed calyx sepals reflex upward**; ripen ambient **`3–14 days`** (`HS1055`) / `2–6 d` olive-green (`Morton`) / `3 d` in Sicily until yielding and dark-chocolate soft inside[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_regeneration]. High ascorbic acid (`~191.7 mg/100 g`, ~`2x` orange) and rich peel/pulp organic acids & proanthocyanidins[^edis_black_sapote][^pmc_black_sapote_regeneration]. Refrigerate ripe fruit only a few days; never ship soft ripe fruit[^edis_black_sapote]. |
| **Safety / Toxins / Lookalikes** | **Do not eat unripe fruit**—intensely astringent, bitter, irritant, and caustic (Philippine fish poison); **crushed bark/leaves act as a blistering poultice**[^morton_black_sapote]. Distinguish true `D. nigra` from poisonous Caribbean ***Diospyros revoluta*** (smaller thicker leaves, smaller fruit with a **square calyx**, also used as fish poison and historically confused as `D. ebenaster`)[^morton_black_sapote]. Leaf extracts (`D. digyna`) contain bioactive esculetin with antioxidant/moderate antibacterial properties[^pmc_black_sapote_metabolites]. |
| **Sources / Gaps** | Grounded across 7 primary sources (`GRIN 495707`, UF/IFAS `HS1055`, `Morton 1987`, `NParks 7090`, `PMC5658181`, `PMC6918230`, `PMC11545823`). Open gaps: quantitative Brix/acidity harvest curves, cultivar pollination-compatibility pairs, and cold-acclimation threshold trials outside Florida. |

## Floral Sex Biology, Propagation, and Site Resilience

<a id="black-sapote-floral-sex-and-clones"></a>
Unlike strictly hermaphroditic [canistel](../crops/canistel.md), black sapote displays dioecious and polygamous flowering[^edis_black_sapote]. Male-only seedlings produce `3–7` clustered gardenia-scented tubular white flowers dotted inside the throat with black specks and never set fruit, whereas female or hermaphroditic selections produce solitary flowers with `8–12` carpels[^edis_black_sapote]. Because seedlings take `5–6 years` to flower and yield variable fruit and unproductive males, vegetatively propagate named cultivars (`'Merida'`/`'Reineke'`, `'Bernicker'`, `'Mossman'`, `'Ricks Late'`, `'Cocktail'`, `'Maher'`, `'Superb'`) via shield budding, grafting, or air-layering onto seedling understock, pairing self-incompatible female clones with a male or bisexual tree[^edis_black_sapote][^morton_black_sapote].

<a id="black-sapote-cold-flood-drought-profile"></a>
Field cold tolerance sits between tropical [sapodilla](../crops/sapodilla.md) and cold-hardier subtropical [white sapote](../crops/white-sapote.md): young black sapotes suffer injury or death below `-1 °C` (`30 °F`) and mature trees below `-2 °C` (`28 °F`), with unsheltered Southern California seedlings freezing out, yet adapted highland and Mediterranean microclimates sustain productive trees up to `1,500–1,800 m` in Mexico (`1,100 masl`, `22 °C`, `1,100 mm` in Taretan agroforestry) and in coastal Sicily[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_nsc][^pmc_black_sapote_regeneration]. Trees withstand periodic riverine flooding better than prolonged drought, demanding irrigation across dry spells[^edis_black_sapote][^nparks_black_sapote].

## Harvest Cues, Postharvest Window, and Chemical Caution

<a id="black-sapote-calyx-olive-harvest"></a>
Follow [Harvesting and Ripening Black Sapote](../procedures/harvest-black-sapote.md) and [Establishing and Maintaining Black Sapote](../procedures/establish-black-sapote.md): watch for shiny bright green skin turning dull olive-green accompanied by outward/upward lifting of the persistent 4-lobed calyx sepals, then clip with a pole and soft catch sack before drop bruising occurs[^edis_black_sapote]. Ambient ripening takes `3–14 days` depending on maturity at pick (`2–6 days` when already dull olive-green vs `10 days` for bright-green full-size fruit per Morton; `3 days` reported in June Sicilian harvests), after which dark brown pulp spoils quickly even under refrigeration[^edis_black_sapote][^morton_black_sapote][^pmc_black_sapote_regeneration].

<a id="black-sapote-caustic-unripe-lookalike-risk"></a>
Because immature black sapotes contain caustic, astringent tannins and irritants strong enough to stupefy fish, and crushed bark or foliage can blister skin, restrict culinary use strictly to uniformly dark-brown, custard-soft ripe pulp and verify species identity against the poisonous square-calyxed Caribbean *Diospyros revoluta*[^morton_black_sapote][^pmc_black_sapote_metabolites]. For source provenance and gaps, see [Black Sapote Research Bibliography](../sources/black-sapote-research.md).

[^grin_black_sapote]: USDA-ARS GRIN-Global Taxonomy, *Diospyros nigra* (Taxon 495707), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=495707
[^edis_black_sapote]: UF/IFAS Extension HS1055, *Black Sapote Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116176/114345
[^morton_black_sapote]: Morton (1987), *Fruits of Warm Climates*: Black Sapote, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/black_sapote.html
[^nparks_black_sapote]: Singapore NParks Flora & Fauna Web, *Diospyros nigra* (7090), https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
[^pmc_black_sapote_nsc]: PubMed Central PMC5658181, *Diospyros digyna* non-structural carbohydrates and physiology in Taretan Michoacán agroforestry, https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
[^pmc_black_sapote_metabolites]: PubMed Central PMC6918230, Leaf metabolites, esculetin antioxidant, and antimicrobial screening of *Diospyros digyna*, https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
[^pmc_black_sapote_regeneration]: PubMed Central PMC11545823, *Diospyros digyna* cultivated in Sicily: ambient ripening, organic acids, and proanthocyanidins, https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
