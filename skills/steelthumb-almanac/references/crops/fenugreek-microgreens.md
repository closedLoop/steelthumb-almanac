---
type: Crop
title: 'Fenugreek Microgreens (Trigonella foenum-graecum)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_id: fenugreek-microgreens
  stage: microgreen-stage
  taxonomic_name: Trigonella foenum-graecum L.
  common_names:
    - Fenugreek microgreens
    - Methi microgreens
    - Culinary fenugreek shoots
  variety_type: Fast-growing Fabaceae aromatic culinary microgreen stage
  summary: >-
    Rapid (6-12 day) maple-herbaceous legume shoots of Trigonella
    foenum-graecum grown indoors in shallow trays after a brief 4-8 hour soak
    and clean mucilage rinse, weighted blackout for 2-3 days, and harvested early
    at open cotyledons before true-leaf bitterness (saponins, trigonelline)
    intensifies. Strictly isolated from mature field methi/spice cropping and
    flagged for serious IgE peanut cross-reactivity.
  claims:
    - id: fenugreek-mg-identity-stage
      kind: descriptive
      statement: >-
        Fenugreek microgreens are young indoor tray shoots of Trigonella
        foenum-graecum L. (Fabaceae) severed above the substrate using
        untreated pathogen-tested microgreen/sprout seed, strictly separate from
        immersed whole sprouts and from mature field-grown fenugreek foliage or
        dry spice seed.
      confidence: high
      evidence:
        - source_id: ars_grin_fenugreek
          relation: supports
          note: Confirms accepted taxonomy Trigonella foenum-graecum L. (Fabaceae).
        - source_id: psu_abcs
          relation: supports
          note: Categorizes fenugreek as a legume microgreen cut above substrate from untreated pathogen-free seed.
        - source_id: johnnys_2870
          relation: supports
          note: Organic sprouting/microgreen lot (~34,600 seeds/lb) tested negative for E. coli O157 and Salmonella.
    - id: fenugreek-mg-soak-window-rinse
      kind: recommendation
      statement: >-
        Hydrate fenugreek seed for 4-8 hours (within a strict 0-12 hour
        ceiling) and rinse-drain thoroughly to wash off surface galactomannan
        mucilage and leach soluble astringents before sowing; never soak
        >=24 hours because oxygen deprivation stunts roots and drops germination.
      confidence: high
      quantity:
        property: presoak_duration
        min: 4
        max: 8
        unit: h
      evidence:
        - source_id: demirci_2025
          relation: supports
          note: Controlled trial testing 0, 12, 24, 48, 72 h showed 0-12 h optimal while >=24 h cut roots and 48-72 h collapsed germination.
        - source_id: mumms_fenugreek
          relation: supports
          note: Recommends 6-12 h soak followed by thorough clean rinse before tray spreading.
        - source_id: seedmart_fenugreek
          relation: supports
          note: Allows 4-6 h optional cool soak (or direct moist sowing) while warning against prolonged submersion.
        - source_id: pmc4325032_pandey
          relation: supports
          note: Documents leaching of soluble phenolic astringents and phytic acid breakdown during soaking and early germination.
    - id: fenugreek-mg-density-and-blackout
      kind: recommendation
      statement: >-
        Scatter rinsed seed in a thin non-overlapping single layer (~15-25 g
        per 1020 tray, favoring 15 g in humid rooms) on 2-3.8 cm of clean
        unfertilized coir or fine soilless mix, then hold under covered or
        lightly weighted blackout for 2-3 days (up to 4 days cool) before
        exposing to light.
      confidence: medium
      quantity:
        property: blackout_duration
        min: 2
        max: 3
        unit: days
      evidence:
        - source_id: seedmart_fenugreek
          relation: supports
          note: Uses 15 g per 10x20 tray, 2-3 cm mix, 2-4 day covered germination, noting heavy weights are unnecessary.
        - source_id: mumms_fenugreek
          relation: supports
          note: Advises single non-overlapping layer over 3/4-1.5 inch damp mix, stacked/weighted 3-5 days.
        - source_id: pmc12546169_jambor
          relation: supports
          note: Standard lab protocol uses 6 h soak followed by 3 days darkness before light exposure.
        - source_id: urbanharvest_fenugreek
          relation: qualifies
          note: Summarizes subtropical cocopeat trials citing 25 g / 1020 optimum with 30 g crowding, plus high nitrate (684.55 mg/kg) when rich vermicompost is substituted for coir.
    - id: fenugreek-mg-temperature-and-care
      kind: recommendation
      statement: >-
        Grow fenugreek microgreens at 18-24 C (65-75 F) with 16/8 h indoor
        lighting, ~45-55% relative humidity, gentle airflow, and bottom watering
        once white taproots anchor so thick legume cotyledons stay free of mold.
      confidence: high
      quantity:
        property: growing_temperature
        min: 18
        max: 24
        unit: degC
      evidence:
        - source_id: pmc12546169_jambor
          relation: supports
          note: Controlled cultivation at 22-24 C, 45-50% RH, and 16/8 h light produced healthy cotyledon microgreens.
        - source_id: seedmart_fenugreek
          relation: supports
          note: Specifies 18-24 C room temperature (~20 C strong germination), bottom watering, and airflow.
        - source_id: johnnys_8079
          relation: supports
          note: Confirms 65-75 F ceiling for indoor microgreen disease control and horizontal airflow fans.
    - id: fenugreek-mg-early-harvest-bitterness
      kind: recommendation
      statement: >-
        Clip fenugreek microgreens early at 6-10 days from sowing (5-10 cm
        tall) when thick green cotyledons are fully spread and before jagged
        true leaves expand, because saponins, trigonelline, and pungent bitter
        notes sharpen rapidly with stem age.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 6
        max: 10
        unit: days
      evidence:
        - source_id: pmc12546169_jambor
          relation: supports
          note: Harvested Day 6 at 5-6 cm cotyledon pair stage with peak rutin/quercetin antioxidant extraction.
        - source_id: mumms_fenugreek
          relation: supports
          note: Harvests around Day 9-10 as first two leaves open.
        - source_id: seedmart_fenugreek
          relation: qualifies
          note: Gives 7-14 day practical range (5-10 cm) while explicitly cautioning flavor gets stronger and more bitter past cotyledon/early stage.
        - source_id: purdue_home
          relation: supports
          note: Notes microgreens generally grow more bitter as true-leaf age advances.
        - source_id: pmc9182856_visuvanathan
          relation: supports
          note: Documents steroidal saponins (0.6-1.7%), galactomannan (~28%), and pyridine alkaloid trigonelline (0.2-0.38%) driving characteristic bitter-maple biochemistry.
    - id: fenugreek-mg-peanut-allergen-caution
      kind: descriptive
      statement: >-
        Fenugreek (Fabaceae) expresses seed storage proteins—specifically
        ~50 kDa 7S vicilin-like Tri fg 1 and 11S legumins—that share high
        IgE-binding homology with peanut Ara h 1 and Ara h 3 and trigger severe
        cross-reactive anaphylaxis at milligram exposures; individuals with
        peanut or severe legume allergy should strictly avoid fenugreek
        microgreens.
      confidence: high
      evidence:
        - source_id: pmc2894366_faeste
          relation: supports
          note: Proteomic sequencing demonstrates IgE cross-reactivity between fenugreek 7S-vicilin/11S-legumin and peanut Ara h 1 / Ara h 3.
        - source_id: pmc11260561_takei
          relation: supports
          note: Oral food challenge triggered emesis, urticaria, and throat pain at 16 mg fenugreek protein in a peanut-allergic child via Tri fg 1, noting frequent unlabeled spice inclusion.
sources:
  - id: ars_grin_fenugreek
    title: 'Trigonella foenum-graecum L. - USDA ARS GRIN-Global Taxonomy'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40421'
  - id: psu_abcs
    title: 'The ABCs of Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/the-abcs-of-microgreens'
  - id: psu_marketing
    title: 'Marketing Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/marketing-microgreens'
  - id: purdue_home
    title: 'Grow Microgreens at Home - Purdue Extension'
    resource: 'https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html'
  - id: purdue_foodlink
    title: 'Microgreens FoodLink Safety & Handling - Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
  - id: johnnys_8079
    title: 'Microgreens Production Tech Sheet (8079) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnnys_2870
    title: 'Fenugreek Organic Sprouting Seeds (2870) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/sprouts/fenugreek-organic-sprouting-seeds-2870.html'
  - id: mumms_fenugreek
    title: 'Fenugreek Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/fenugreek'
  - id: seedmart_fenugreek
    title: 'How to Grow Fenugreek Microgreens - Seedmart Australia'
    resource: 'https://seedmart.com.au/how-to-grow-fenugreek-microgreens/'
  - id: urbanharvest_fenugreek
    title: 'Fenugreek Microgreens Research Summary - Urban Harvest Lab'
    resource: 'https://urbanharvestlab.com/blog/microgreens/fenugreek-microgreens/'
  - id: demirci_2025
    title: 'Effect of Different Pre-Soaking Durations on Fenugreek Microgreens - Demirci, Dogan & Emsen (2025)'
    resource: 'https://as-proceeding.com/index.php/ijanser/article/download/2460/2407/4708'
  - id: pmc12546169_jambor
    title: 'Phytonutrients, antioxidant properties and cellular effects of Trigonella foenum-graecum microgreens - Jambor et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/'
  - id: pmc9182856_visuvanathan
    title: 'Revisiting Trigonella foenum-graecum L.: Pharmacology and Potentialities - Visuvanathan et al. (2022)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9182856/'
  - id: pmc4325032_pandey
    title: 'Effect of processing techniques on nutritional composition of fenugreek seed - Pandey & Awasthi (2015)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4325032/'
  - id: pmc2894366_faeste
    title: 'Characterization of potential allergens in fenugreek using patient sera and MS proteomics - Faeste et al. (2010)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2894366/'
  - id: pmc11260561_takei
    title: 'Fenugreek allergy caused by cross-reactivity with peanut: in vitro and OFC analysis - Takei et al. (2024)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11260561/'
---

# Fenugreek Microgreens (*Trigonella foenum-graecum*)

> **Scope & allergen boundary:** This hub covers rapid culinary indoor tray shoots of *Trigonella foenum-graecum* cut above clean media at cotyledon stage, strictly separate from mature field methi greens and ripe seed ([Fenugreek](../crops/fenugreek.md)) as well as whole-eaten jar sprouts. **Allergen warning:** Fenugreek carries peanut-cross-reactive 7S/11S legume storage proteins capable of triggering severe IgE anaphylaxis in peanut-allergic individuals[^pmc2894366_faeste][^pmc11260561_takei].

<a id="fenugreek-mg-identity-stage"></a>
Fenugreek microgreens are thick-stemmed, emerald-leafed shoots of *Trigonella foenum-graecum* L. (Fabaceae) grown from untreated pathogen-tested seed lots (`~34,600 seeds/lb`) and valued for savory herbal-maple aroma without the hard crunch of raw dried seeds[^ars_grin_fenugreek][^psu_abcs][^johnnys_2870].

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Material / Seed prep** | Untreated pathogen-tested microgreen/sprout seed; soak **`4-8 h` (`0-12 h` ceiling)** then rinse-drain off galactomannan mucilage; never soak `>=24 h`[^demirci_2025][^mumms_fenugreek][^seedmart_fenugreek]. | [Establish procedure](../procedures/establish-fenugreek-microgreens.md) |
| **Site / Substrate / Temp** | `2-3.8 cm` (`3/4-1.5 in`) clean unfertilized coco coir, fine seed mix, or hemp mat in drained indoor trays; avoid high-nitrogen composts (`685 mg/kg` nitrate); grow at **`18-24 C` (`65-75 F`)**, `45-55% RH`, `16/8 h` light[^pmc12546169_jambor][^seedmart_fenugreek][^urbanharvest_fenugreek]. | [Indoor trays](../systems/indoor-microgreen-trays.md) |
| **Planting & Blackout** | Single non-overlapping layer (**`15-25 g` per `1020` tray**, using `15 g` in damp rooms); cover or lightly weight **`2-3 d`** (`2-4 d` cool) without heavy crushing weights[^seedmart_fenugreek][^mumms_fenugreek][^pmc12546169_jambor]. | [Establish procedure](../procedures/establish-fenugreek-microgreens.md) |
| **Care / Hydration** | Bottom-water only once taproots anchor; never leave trays standing in stagnant water; keep gentle airflow across canopies to prevent mold on large seeds[^seedmart_fenugreek][^johnnys_8079]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Diagnostics / Symptoms** | **Short brown stunted roots (`<2 cm`)**: soak hypoxia (`>=24 h`) or waterlogged tray. **Sour slimy clumps / cobweb mold vs root hairs**: excess un-rinsed mucilage or overlapping seed—uniform odorless white root fuzz on dry roots is normal; spreading grey mycelium requires tray disposal[^demirci_2025][^purdue_home]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Harvest Window** | Fast **`6-10 d`** harvest (`5-10 cm`) at fully opened **cotyledon stage** BEFORE jagged true leaves dominate and turn bitter[^pmc12546169_jambor][^mumms_fenugreek][^seedmart_fenugreek]. Cut `~1/4 in` (`6 mm`) above substrate[^purdue_home]. | [Harvest procedure](../procedures/harvest-fenugreek-microgreens.md) |
| **Postharvest & Culinary** | Refrigerate dry & **unwashed** in ventilated box (`2-5 C` / `36-41 F`, `5-10 d`); rinse cleanly right before finishing warm curries, dal, eggs, or salads[^seedmart_fenugreek][^psu_marketing][^purdue_foodlink]. | [Harvest procedure](../procedures/harvest-fenugreek-microgreens.md) |
| **Safety / Allergens** | **SEVERE PEANUT CROSS-REACTIVITY:** Contains `Tri fg 1` (Ara h 1 homolog) & 11S legumins; `16 mg` oral exposure elicited anaphylactic reactions in peanut-allergic patient challenge[^pmc2894366_faeste][^pmc11260561_takei]. Also note coumarin/saponin presence; consume moderately. | [Harvest procedure](../procedures/harvest-fenugreek-microgreens.md) |
| **Sources & Gaps** | Strong germination-soak trial (`0-72 h`), lab cultivation (`PMC12546169`), and clinical allergy evidence (`Faeste`, `Takei`); open gap in quantified `1020` fresh-weight grams at `15 g` vs `25 g` rates across LEDs. | [Research inventory](../sources/fenugreek-microgreens-research.md) |

## Botanical, Flavor & Safety Specifics

<a id="fenugreek-mg-soak-window-rinse"></a>
**Mucilaginous legume soak limit & clean rinse:** Rhomboidal fenugreek seeds store roughly **`28%` galactomannan gum**, steroidal saponins (`0.6-1.7%`), trigonelline (`0.2-0.38%`), and phytic acid[^pmc9182856_visuvanathan][^pmc4325032_pandey]. A controlled presoak comparison (`0, 12, 24, 48, 72 h` on vermiculite) proved **`0-12 h`** sustains vigorous `~6 cm` shoots and `~5.2 cm` roots, whereas **`>=24 h` soaking suppresses root elongation and `48-72 h` induces severe anoxic germination failure**[^demirci_2025]. Soaking **`4-8 hours`** (`6-12 h` Mumm's / `4-6 h` Seedmart / optional dry-sow onto very moist coir) followed by an immediate **clean cold water rinse** flushes excess mucilage and soluble bitter/antinutritional fractions without drowning embryos[^mumms_fenugreek][^seedmart_fenugreek][^pmc4325032_pandey].

<a id="fenugreek-mg-density-and-blackout"></a>
<a id="fenugreek-mg-temperature-and-care"></a>
**Density, blackout weighting & substrate choices:** Because swollen fenugreek seeds sit large and plump on the tray surface, crowding causes damp canopies to mold rapidly[^seedmart_fenugreek]. Scatter rinsed seeds cleanly in a **single non-overlapping layer** (`~15 g` per `1020` tray per Seedmart for easy home airflow, up to `25 g` per cocopeat trials summarized by Urban Harvest Lab, where `30 g` caused damp crowding)[^seedmart_fenugreek][^urbanharvest_fenugreek]. Cover or stack trays cleanly for **`2-3 days`** (`2-4 d` under `18-24 C`, `45-50% RH`) so taproots drive firmly downward; Seedmart emphasizes that a nested top tray or dome is enough and crushing weights are unnecessary[^seedmart_fenugreek][^pmc12546169_jambor][^mumms_fenugreek]. Use sterile unfertilized coconut coir, fine soilless mix, or hemp mats rather than rich nitrogen-amended vermicompost mixes, which elevated fenugreek microgreen tissue nitrate to `684.55 mg/kg` in trial summaries[^urbanharvest_fenugreek].

<a id="fenugreek-mg-early-harvest-bitterness"></a>
**Why early cotyledon cut (`6-10 days`) controls bitterness:** Dried and late-stage fenugreek carries pungent bitter steroidal saponins and alkaloids alongside classic maple curry notes (`sotolon`-associated spice aroma and flavonoids rutin/quercetin)[^pmc9182856_visuvanathan][^johnnys_2870][^pmc12546169_jambor]. Early sprouting digests phytic acid and softens raw harshness[^pmc4325032_pandey], letting researchers harvest succulent, mildly nutty-aromatic shoots at **Day 6 (`5-6 cm`)**[^pmc12546169_jambor] and seed houses recommend harvesting around **Day `7-10`** (`~9-10 d` Mumm's) when wide bright green cotyledons open fully[^mumms_fenugreek]. Delaying past **Day `10-14`** into true-leaf expansion makes microgreens markedly stronger and more bitter[^seedmart_fenugreek][^purdue_home].

<a id="fenugreek-mg-peanut-allergen-caution"></a>
**Peanut cross-reactivity allergen warning:** Fenugreek is NOT an inert kitchen herb for allergic diners. MS-based proteomics identified a `~50 kDa` fenugreek 7S vicilin-like protein (**`Tri fg 1`**) and an 11S legumin showing strong sequence homology and serum IgE cross-reactivity with peanut **`Ara h 1`** and **`Ara h 3`**[^pmc2894366_faeste]. Clinical oral food challenge confirmed objective systemic reactions (emesis, urticaria, throat pain) at **`16 mg` fenugreek protein** in a peanut-allergic child, and cited screening found **`66%` sensitization (`61/92`) and `10%` clinical fenugreek allergy** among peanut-allergic children[^pmc11260561_takei]. Clearly label fenugreek microgreens when sharing or selling, and warn peanut-allergic individuals to exclude them completely.

## Related Documents

- [Fenugreek (mature field & spice profile)](../crops/fenugreek.md)
- [Procedure: Establish Fenugreek Microgreens](../procedures/establish-fenugreek-microgreens.md)
- [Procedure: Harvest & Postharvest Fenugreek Microgreens](../procedures/harvest-fenugreek-microgreens.md)
- [Indoor Microgreen Trays System](../systems/indoor-microgreen-trays.md)
- [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md)
- [Fenugreek Microgreens Research Sources](../sources/fenugreek-microgreens-research.md)

## Footnotes

[^ars_grin_fenugreek]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40421
[^psu_abcs]: https://extension.psu.edu/the-abcs-of-microgreens
[^psu_marketing]: https://extension.psu.edu/marketing-microgreens
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_2870]: https://www.johnnyseeds.com/vegetables/sprouts/fenugreek-organic-sprouting-seeds-2870.html
[^mumms_fenugreek]: https://sprouting.com/products/fenugreek
[^seedmart_fenugreek]: https://seedmart.com.au/how-to-grow-fenugreek-microgreens/
[^urbanharvest_fenugreek]: https://urbanharvestlab.com/blog/microgreens/fenugreek-microgreens/
[^demirci_2025]: https://as-proceeding.com/index.php/ijanser/article/download/2460/2407/4708
[^pmc12546169_jambor]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/
[^pmc9182856_visuvanathan]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9182856/
[^pmc4325032_pandey]: https://pmc.ncbi.nlm.nih.gov/articles/PMC4325032/
[^pmc2894366_faeste]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2894366/
[^pmc11260561_takei]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11260561/
