---
type: Procedure
title: 'Harvest, De-Astringe, and Freeze American Persimmon (Diospyros virginiana)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/persimmon-american.md
  claims:
    - id: hrv-pa-jelly-soft-frost-myth
      kind: recommendation
      statement: >-
        Judge harvest and eating readiness strictly by complete orange-to-reddish-purple skin
        color and jelly-soft yield—never bite firm or green-tinted fruit due to extreme soluble
        tannin astringency. Autumn frost is NOT required for tannin disappearance; early
        cultivars soften and lose astringency cleanly before first frost.
      evidence:
        - source_id: purdue-ho108
          relation: supports
        - source_id: psu-persimmon
          relation: supports
        - source_id: kysu-aps
          relation: supports
    - id: hrv-pa-yield-fresh-cooling
      kind: descriptive
      statement: >-
        Mature grafted trees yield 16 to 34 kg (35 to 75 lb) per tree between September and
        November; pick carefully with the decorative calyx cap intact into single-layer shallow
        flats, refrigerating peak-soft fruit <=3 days (or holding firmer late-stage fruit just
        above 0 C for 2 to 3 weeks prior to processing).
      quantity:
        property: mature_tree_yield
        unit: kg
        min: 16
        max: 34
      evidence:
        - source_id: kysu-aps
          relation: supports
        - source_id: psu-persimmon
          relation: qualifies
          note: Penn State cites ~3 days fresh refrigerated shelf life once soft; UKY notes 2 to 3 weeks storage just above freezing when harvested slightly firmer.
        - source_id: uky-ccd-cp1
          relation: qualifies
    - id: hrv-pa-pulp-sieving-freezing
      kind: recommendation
      statement: >-
        Prepare American persimmon pulp by crushing washed calyx-free jelly-soft fruit through
        a stainless-steel or non-metallic colander or food mill (selecting 'Meader', 'Killen', or
        'Morris Burton' to minimize dark pulp flecks), optionally stirring in 1/8 teaspoon
        (375 mg) ascorbic acid per quart, and freezing unsweetened puree or whole fruit rather
        than canning.
      quantity:
        property: ascorbic_acid_per_quart_puree
        unit: mg
        value: 375
      evidence:
        - source_id: nchfp-freezing
          relation: supports
        - source_id: purdue-ho108
          relation: supports
        - source_id: kysu-aps
          relation: supports
    - id: hrv-pa-no-canning-equine-hazard
      kind: recommendation
      statement: >-
        Never home-can persimmon puree (whether boiling-water or pressure canner) because pH
        fluctuates near or above 4.6 and thick puree blocks safe thermal sterilization; additionally,
        never dump culled unripe or ripe persimmons where horses can gorge on them due to fatal
        gastric phytobezoar impaction risk.
      evidence:
        - source_id: aces-canning-safety
          relation: supports
        - source_id: extension-horses
          relation: supports
sources:
  - id: purdue-ho108
    title: 'Purdue University Extension (HO-108): Persimmons'
    resource: 'https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html'
  - id: kysu-aps
    title: 'Pomper et al. (KSU/ASHS): Pawpaw and the American Persimmon'
    resource: 'https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf'
  - id: uky-ccd-cp1
    title: 'University of Kentucky Center for Crop Diversification (CCD-CP-1): American Persimmon'
    resource: 'https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf'
  - id: psu-persimmon
    title: 'Penn State Extension: Native Persimmon in the Garden and the Kitchen'
    resource: 'https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen'
  - id: nchfp-freezing
    title: 'National Center for Home Food Preservation (UGA): Freezing Persimmons'
    resource: 'https://nchfp.uga.edu/how/freeze/fruits/freezing-persimmons/'
  - id: aces-canning-safety
    title: 'Alabama Cooperative Extension System: The Truth About Canning Persimmons and What To Do Instead'
    resource: 'https://www.aces.edu/blog/topics/food-safety/the-truth-about-canning-persimmons-and-what-to-do-instead/'
  - id: extension-horses
    title: 'Extension Horses: Are persimmons potentially harmful to horses?'
    resource: 'https://horses.extension.org/are-persimmons-potentially-harmful-to-horses/'
---

Harvesting and preserving [American persimmon](../crops/persimmon-american.md) (*Diospyros virginiana*) requires exact attention to jelly-soft tannin loss, gentle calyx-on handling, non-metallic pulp sieving, and strict reliance on freezing rather than home canning.

## Step 1: Wait for jelly-soft astringency loss (and ignore the frost myth)

1. **Test softness, not frost:** <a id="hrv-pa-jelly-soft-frost-myth"></a>Immature or firm-orange *D. virginiana* fruit contains intense soluble tannins that seize the mouth completely.[^purdue-ho108][^psu-persimmon] Do NOT assume frost is required—many named cultivars (`'Early Golden'`, `'Prok'`, `'Yates'`) lose astringency weeks before frost simply by ripening to a translucent, wrinkled, **jelly-soft** consistency.[^purdue-ho108][^psu-persimmon]
2. **Off-tree ripening option:** If wildlife, splitting rain, or hard freezes threaten full-colored, mature-size fruit that is slightly firm, pick into shallow single-layer trays and enclose loosely at room temperature with an ethylene-producing apple or banana (or freeze mature-sweet fruit briefly and thaw) to complete tannin polymerization before tasting.[^psu-persimmon]

## Step 2: Hand-pick with cap intact and manage short cool holding

<a id="hrv-pa-yield-fresh-cooling"></a>Mature grafted trees produce **16 to 34 kg (35 to 75 lb)** of 2.5–5 cm berries from September through November (`'Woolbright'` splits upon dropping from height, favoring hand-picking over ground tarp shakes for fresh lots):[^kysu-aps][^purdue-ho108]
- Snap or clip fruit gently off twigs keeping the decorative **calyx cap intact** for fresh market display, laying berries only one layer deep to prevent crushing soft flesh.[^kysu-aps][^psu-persimmon]
- **Storage life caveat:** Once fully jelly-soft, refrigerate fresh berries only **up to ~3 days** before eating or pulping (UKY notes that fruit picked just slightly firmer prior to collapse holds **2 to 3 weeks** just above 0 °C before processing).[^psu-persimmon][^uky-ccd-cp1]

## Step 3: Sieve pulp safely and freeze (NCHFP protocol)

<a id="hrv-pa-pulp-sieving-freezing"></a>Prepare rich spiced-date purée for traditional persimmon puddings, quick breads, cookies, and frozen desserts:
1. **Minimize dark pulp specks:** Most wild/standard seedlings contain conspicuous black flecks in processed pulp (`'Juhl'` shows heavy flecking), whereas `'Meader'`, `'Killen'`, and `'Morris Burton'` contain few or no black specks for visually clean baked goods.[^kysu-aps]
2. **Sieve without reactive metals:** Wash ripe berries, snap off calyxes, and crush soft fruit through a **stainless-steel or non-metallic** colander or food mill (preventing metallic discoloration/off-notes) to strip away skins and 1–8 flat hard seeds.[^purdue-ho108][^nchfp-freezing]
3. **Freeze purée (or whole berries):** Per NCHFP *So Easy To Preserve*, stir **1/8 teaspoon (375 mg) ascorbic acid per quart** into purée to prevent darkening; native *D. virginiana* purée needs no added sugar (pack plain in freezer containers leaving headspace, seal tightly, and freeze), or thaw whole frozen unpeeled berries on demand and slip skins cleanly off.[^nchfp-freezing][^aces-canning-safety]

## Food-safety and pasture-disposal warnings

<a id="hrv-pa-no-canning-equine-hazard"></a>Observe two non-negotiable safety rules:
- **Never home-can persimmon puree:** Both Alabama Cooperative Extension and USDA/NCHFP guidance warn that **NO tested home-canning recipe exists** for persimmon puree—variable acidity near or above **pH 4.6** combined with dense puree that blocks center-jar heat penetration makes neither boiling-water nor pressure canning safe against botulism.[^aces-canning-safety]
- **Dispose of cull fruit away from horses:** Never toss culled green or ripe persimmons or pomace onto horse pastures; soluble tannins precipitate in equine stomach acid into rock-hard gastric phytobezoars capable of fatal colic or stomach rupture.[^extension-horses]

[^purdue-ho108]: Hayden, R.A. (2001). HO-108: Persimmons. Purdue University Extension. https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html
[^kysu-aps]: Pomper, K., Crabtree, S., Lowe, J., & Lehman, J. Pawpaw and the American Persimmon (KSU/ASHS Workshop). https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf
[^uky-ccd-cp1]: University of Kentucky Center for Crop Diversification. American Persimmon Crop Profile (CCD-CP-001). https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf
[^psu-persimmon]: Penn State Extension. Native Persimmon in the Garden and the Kitchen. https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen
[^nchfp-freezing]: National Center for Home Food Preservation (UGA). Freezing Persimmons. https://nchfp.uga.edu/how/freeze/fruits/freezing-persimmons/
[^aces-canning-safety]: Brannon, B. (2025). The Truth About Canning Persimmons and What To Do Instead. Alabama Cooperative Extension System. https://www.aces.edu/blog/topics/food-safety/the-truth-about-canning-persimmons-and-what-to-do-instead/
[^extension-horses]: Extension Horses (2019). Are persimmons potentially harmful to horses? https://horses.extension.org/are-persimmons-potentially-harmful-to-horses/
