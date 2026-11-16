---
type: Procedure
title: 'Harvest and Prepare Rose Petals and Hips'
description: 'Pesticide-free morning petal harvest with bitter white heel trimming, orange-red hip picking, mechanical irritant hair and achene removal, and safe drying or straining.'
status: draft
sources:
  - id: uaf_wild_roses
    title: 'Wild Roses (FNH-00114) | UAF Cooperative Extension Service'
    resource: https://www.uaf.edu/ces/publications/database/food/wild-roses.php
  - id: rhs_edible_flowers
    title: 'Edible Flowers: Growing and Using | RHS Advice'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
  - id: thermofisher_rosehip
    title: 'f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific'
    resource: https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html
  - id: pmc_rosehip_anatomy
    title: 'Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/
  - id: mofga_rosa_rugosa
    title: 'Rosa rugosa | MOFGA Organic Fact Sheet'
    resource: https://www.mofga.org/resources/flowers/rosa-rugosa/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: harvest-rose-site-safety-verify
      kind: recommendation
      statement: 'Harvest rose petals and hips exclusively from unsprayed, pesticide-free shrubs far from traffic exhaust, herbicide drift, and animal fouling, verifying zero non-food systemic pesticide history before picking.'
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Edible flowers from your garden & Problems'
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'Introductory contamination warning'
    - id: harvest-rose-petal-pick-and-heel
      kind: recommendation
      statement: 'Pick fresh fragrant blooms on dry mornings after dew dries, discard calyces, stamens, and pistils, pinch off the bitter white base of each petal, and rinse gently before draining dry.'
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Petals & To Clean and Store'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Practical considerations & Problems'
    - id: harvest-rose-hip-timing
      kind: recommendation
      statement: 'Collect bright orange-red ripe hips from late summer through early frost: pick slightly underripe firm hips when slitting and deseeding by hand, or frost-softened ripe hips when simmering for sieved puree or strained juice.'
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'About Rose Hips & To Dry Rose Hips'
        - source_id: mofga_rosa_rugosa
          relation: supports
          locator: 'Hip harvest and vitamin C'
    - id: harvest-rose-hip-hair-and-achene-purge
      kind: recommendation
      statement: 'Always remove stem ends, blossom ends, hard two-pronged achenes, and mechanically irritating internal trichome hairs—either by slitting and scraping cleanly before drying at 60 C (140 F), or by simmering and straining through a fine sieve or un-squeezed jelly bag—and protect eyes and airways from dry dust.'
      quantity:
        property: dehydrator_drying_temperature
        value: 60
        unit: degC
      evidence:
        - source_id: uaf_wild_roses
          relation: supports
          locator: 'To Dry Rose Hips, To Extract Juice, To Prepare Puree'
        - source_id: thermofisher_rosehip
          relation: supports
          locator: 'Other reactions: irritating hairs, seeds, keratitis, asthma'
        - source_id: pmc_rosehip_anatomy
          relation: supports
          locator: 'Section 3.1 Hypanthium and internal achenes'
  relations:
    - predicate: applies_to
      target: /crops/rose-petals-and-hips.md
---
# Harvest and Prepare Rose Petals and Hips

Crop profile: [Rose Petals and Hips](../crops/rose-petals-and-hips.md).

## Safety precheck

<a id="harvest-rose-site-safety-verify"></a>
1. **Confirm ZERO non-food systemic pesticide exposure:** Do not harvest from florist bouquets, roadsides, treated civic beds, or nursery stock inside a 3-month pesticide-free hold period[^rhs_edible_flowers][^uaf_wild_roses]. Verify nearby lawns have not been sprayed with herbicides[^mofga_rosa_rugosa].
2. **Allergy and respiratory protection:** Individuals with pollen sensitivity or *Rosaceae* fruit allergies (apple, peach, cherry LTP cross-reactivity) should avoid consumption[^rhs_edible_flowers][^thermofisher_rosehip]. When grinding dried rose hips or scraping seeded interiors, work in a ventilated area away from drafts so irritating trichomes do not enter eyes (keratitis risk) or lungs[^thermofisher_rosehip].

## Route A: Harvesting and trimming rose petals (early summer)

<a id="harvest-rose-petal-pick-and-heel"></a>
1. **Pick dry mornings:** Select newly opened, fragrant blooms early in the morning after surface dew has evaporated but before intense sun fades volatile aromatics[^rhs_edible_flowers][^uaf_wild_roses].
2. **Check and strip bloom parts:** Shake flowers gently outdoors to let bees and thrips escape; grasp the base/calyx and pull petals loose, discarding green calyces, stamens, and pistils[^rhs_edible_flowers][^uaf_wild_roses].
3. **Trim the bitter white heel:** Pinch or snip the pale, whitish attachment base ("heel") off the bottom of every petal—this dense tissue tastes distinctly bitter[^uaf_wild_roses][^rhs_edible_flowers].
4. **Clean gently:** Submerge petals briefly in a colander of lukewarm water (or brief cool lightly salted water dip to float out tiny insects), lift out carefully without bruising, and drain in a single layer on clean paper towels before fresh culinary use, candying, or simmering for jelly[^uaf_wild_roses][^rhs_edible_flowers].

## Route B: Harvesting and cleaning rose hips (late summer to autumn)

<a id="harvest-rose-hip-timing"></a>
1. **Match hip ripeness to processing route:**
   - Harvest **firm, bright orange-red** slightly underripe-to-ripe hips when you intend to **slit, seed, dry, or candy** whole hip shells—mushy overripe hips disintegrate on the knife[^uaf_wild_roses].
   - Harvest **softened, deeply colored hips** (often sweeter after first light frost) when cooking down into **strained puree, juice, or jelly**[^uaf_wild_roses][^mofga_rosa_rugosa].
2. **Trim ends and wash promptly:** Snip off both the **stem end** and dark **blossom end**, rinse clean in cold water, and pat dry; cleaned fresh hips hold refrigerated up to 1 week or freeze whole in a single layer prior to processing[^uaf_wild_roses].

<a id="harvest-rose-hip-hair-and-achene-purge"></a>
3. **Purge all irritating internal hairs and two-pronged achenes (critical step):**
   - **Whole-shell route (drying or candying):** Slit each firm cleaned hip lengthwise with a sharp knife tip, scrape out every seed (**achene**) and every visible tuft of **stiff, bristly internal hairs** from the inner hypanthium wall, and rinse halves cleanly if stray hairs cling[^uaf_wild_roses][^pmc_rosehip_anatomy][^thermofisher_rosehip]. Spread deseeded shells on screens in an airy room or dehydrator/oven at **`140 °F` (`60 °C`)** until crisp and brittle, then store sealed dark/dry[^uaf_wild_roses].
   - **Cooked puree/tea/juice route:** Simmer cleaned hips in water (`~15 min`) until soft. For puree, force gently through a **fine sieve or food mill** that traps skins, hard two-pronged seeds, and hairs[^uaf_wild_roses]. For crystal-clear juice or strained tea, pour cooked liquid through a **damp jelly bag or multiple layers of fine cheesecloth** and **let drip undisturbed without twisting or squeezing**, which prevents microscopic hairs from being pushed into the liquid[^uaf_wild_roses][^thermofisher_rosehip]. Freeze excess puree safely rather than home-canning thick rose hip puree[^uaf_wild_roses].

## Verification checks

- Petal batches show zero white heels, zero adhering stamens/calyces, and crisp clean petals free of pesticide history[^uaf_wild_roses][^rhs_edible_flowers].
- Dried or candied hip shells show clean hollow interior walls with zero seeds or bristly hair tufts; infused liquids/purees feel completely smooth on the palate with zero throat prickle[^uaf_wild_roses][^thermofisher_rosehip].

[^uaf_wild_roses]: [Wild Roses (FNH-00114) | UAF Cooperative Extension Service](https://www.uaf.edu/ces/publications/database/food/wild-roses.php)
[^rhs_edible_flowers]: [Edible Flowers: Growing and Using | RHS Advice](https://www.rhs.org.uk/herbs/edible-flowers)
[^thermofisher_rosehip]: [f330 Rose hip Allergen Encyclopedia | Thermo Fisher Scientific](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/f330.html)
[^pmc_rosehip_anatomy]: [Rapid characterization of hypanthium and seed in wild and cultivated rosehip | PMC8074960](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074960/)
[^mofga_rosa_rugosa]: [Rosa rugosa | MOFGA Organic Fact Sheet](https://www.mofga.org/resources/flowers/rosa-rugosa/)
