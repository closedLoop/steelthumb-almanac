---
type: Procedure
title: 'Harvest & Postharvest Fenugreek Microgreens (Pre-True-Leaf Cut & Allergen Safety)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/fenugreek-microgreens.md
  claims:
    - id: harv-fenugreek-cotyledon-timing
      kind: recommendation
      statement: >-
        Harvest fenugreek microgreens young at 6-10 days from sowing when
        stems measure 5-10 cm and thick green cotyledons are fully spread,
        cutting before jagged first true leaves expand and intensify
        saponin/trigonelline bitterness.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 6
        max: 10
        unit: days
      evidence:
        - source_id: pmc12546169_jambor
          relation: supports
          note: Demonstrates peak antioxidant extraction at Day 6 (5-6 cm cotyledon stage).
        - source_id: mumms_fenugreek
          relation: supports
          note: Targets Day 9-10 when the first pair of leaves has spread cleanly.
        - source_id: seedmart_fenugreek
          relation: qualifies
          note: Lists 7-14 day practical window (5-10 cm) and warns delayed true-leaf cuts taste markedly more bitter.
        - source_id: pmc9182856_visuvanathan
          relation: supports
          note: Identifies trigonelline (0.2-0.38%) and steroidal saponins (0.6-1.7%) behind sharpening bitter astringency.
    - id: harv-fenugreek-clean-cut
      kind: recommendation
      statement: >-
        Inspect canopies for mold pockets, allow leaves to stand crisp and dry
        for several hours after last bottom watering, and clip stems cleanly
        ~6 mm (1/4 inch) above the medium with sanitized scissors rather than
        pulling rooted plants into food packs.
      confidence: high
      quantity:
        property: cut_height_above_media
        value: 6
        unit: mm
      evidence:
        - source_id: seedmart_fenugreek
          relation: supports
          note: Instructs clean scissor cut above substrate, avoiding root pulling that introduces media grit.
        - source_id: purdue_home
          relation: supports
          note: Standardizes ~1/4 inch sanitized blade cut height and discarding any moldy stands.
    - id: harv-fenugreek-storage-culinary
      kind: recommendation
      statement: >-
        Store cut fenugreek microgreens dry and unwashed in chilled airtight or
        lightly towel-lined vented containers at 2-5 C (36-41 F) for 5-10 days;
        rinse only right before serving fresh in salads, sandwiches, eggs, or
        scattered onto warm curries and dal at plating.
      confidence: high
      quantity:
        property: cold_storage_days
        min: 5
        max: 10
        unit: days
      evidence:
        - source_id: seedmart_fenugreek
          relation: supports
          note: Directs dry cold storage with paper towel moisture control, rinsing only right before culinary use on salads/curries/dhal.
        - source_id: psu_marketing
          relation: supports
          note: Lists fenugreek microgreens as unwashed-stored aromatic curry garnish.
        - source_id: johnnys_8079
          relation: supports
          note: Cites 5-10 day commercial cold microgreen shelf life.
        - source_id: purdue_foodlink
          relation: supports
          note: Requires immediate pre-eating rinse and raw-meat separation.
    - id: harv-fenugreek-allergen-labeling
      kind: recommendation
      statement: >-
        Label harvested fenugreek microgreens explicitly and keep shears,
        containers, and wash bowls isolated from peanut-free food streams, as
        minute cross-reactive exposures (~16 mg protein) trigger severe IgE
        allergic reactions in peanut-allergic individuals.
      confidence: high
      evidence:
        - source_id: pmc11260561_takei
          relation: supports
          note: Demonstrates acute anaphylactic symptoms at 16 mg fenugreek protein via Ara h 1 / Tri fg 1 cross-reactivity and notes hidden food risks.
        - source_id: pmc2894366_faeste
          relation: supports
          note: Establishes conserved IgE-binding epitopes linking fenugreek 7S/11S proteins to major peanut allergens.
sources:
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
  - id: mumms_fenugreek
    title: 'Fenugreek Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/fenugreek'
  - id: seedmart_fenugreek
    title: 'How to Grow Fenugreek Microgreens - Seedmart Australia'
    resource: 'https://seedmart.com.au/how-to-grow-fenugreek-microgreens/'
  - id: pmc12546169_jambor
    title: 'Phytonutrients, antioxidant properties and cellular effects of Trigonella foenum-graecum microgreens - Jambor et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/'
  - id: pmc9182856_visuvanathan
    title: 'Revisiting Trigonella foenum-graecum L.: Pharmacology and Potentialities - Visuvanathan et al. (2022)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9182856/'
  - id: pmc2894366_faeste
    title: 'Characterization of potential allergens in fenugreek using patient sera and MS proteomics - Faeste et al. (2010)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2894366/'
  - id: pmc11260561_takei
    title: 'Fenugreek allergy caused by cross-reactivity with peanut: in vitro and OFC analysis - Takei et al. (2024)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11260561/'
---

# Harvest & Postharvest Fenugreek Microgreens (Pre-True-Leaf Cut & Allergen Safety)

This harvest procedure applies to [Fenugreek Microgreens](../crops/fenugreek-microgreens.md) grown as short indoor cotyledon shoots, separate from mature field methi/seed harvests ([Fenugreek](../crops/fenugreek.md)), and operates under sanitation guidelines in [Microgreen Water & Handling](../guides/microgreen-water-and-handling.md).

## 1. Target the Early Cotyledon Window (`6-10 Days`)

<a id="harv-fenugreek-cotyledon-timing"></a>
1. Monitor shoot development closely starting on **Day 5**: warm `22-24 C` trays can reach harvest height **`5-6 cm`** by **Day 6**, while typical home trays finish around **Day `7-10`** (`5-10 cm` tall)[^pmc12546169_jambor][^mumms_fenugreek][^seedmart_fenugreek].
2. Clip promptly once plump bright-green **cotyledons** open wide and before notched true leaves harden. Bitterness driven by steroidal saponins and trigonelline climbs sharply if trays are held to Day 12-14+ for extra stem height[^seedmart_fenugreek][^purdue_home][^pmc9182856_visuvanathan].

## 2. Pre-Cut Triage & Clean Scissor Severing

<a id="harv-fenugreek-clean-cut"></a>
1. Let canopies dry several hours after the previous bottom watering so stems stand crisp and surface-dry.
2. Inspect seed coats along the media surface before cutting: if sour-smelling grey/white mold webs cross stems or mushy pockets remain from un-rinsed mucilage, **discard infected areas/trays** cleanly rather than cutting close to compromised patches.
3. Brush off any loose dry brown seed coats resting atop cotyledons, then clip **`~6 mm` (`1/4 in`) above the substrate** using sanitized stainless shears—never tug roots out of coir or potting mix[^seedmart_fenugreek][^purdue_home].

## 3. Unwashed Refrigeration & Fresh Culinary Plating

<a id="harv-fenugreek-storage-culinary"></a>
1. Pack dry cut fenugreek microgreens loosely into clean lidded food-grade containers (`2-5 C` / `36-41 F`) with a clean dry paper towel if needed to blot light condensation; keep **unwashed** for **`5-10 days`**[^seedmart_fenugreek][^johnnys_8079].
2. Rinse gently in running cold potable water immediately before plating and drain dry[^seedmart_fenugreek][^purdue_foodlink]. Because direct cooking wilts delicate cotyledons, fold raw shoots in at the end of prep—tossed in grain bowls, stuffed in wraps, eggs, salads, or finished over hot curries and lentil dal right before serving[^seedmart_fenugreek][^psu_marketing].

## 4. Mandatory Allergen Labeling & Kitchen Separation

<a id="harv-fenugreek-allergen-labeling"></a>
Label stored containers explicitly as **fenugreek (*Trigonella foenum-graecum*, Fabaceae)** and wash shared knives, cutting boards, and colanders carefully—hidden milligram doses (`~16 mg` protein) of cross-reactive `Tri fg 1` (Ara h 1 homolog) can provoke severe allergic reactions in peanut-allergic household members or guests[^pmc11260561_takei][^pmc2894366_faeste]. Keep raw meat workflows completely separate[^purdue_foodlink].

## Footnotes

[^psu_marketing]: https://extension.psu.edu/marketing-microgreens
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^mumms_fenugreek]: https://sprouting.com/products/fenugreek
[^seedmart_fenugreek]: https://seedmart.com.au/how-to-grow-fenugreek-microgreens/
[^pmc12546169_jambor]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/
[^pmc9182856_visuvanathan]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9182856/
[^pmc2894366_faeste]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2894366/
[^pmc11260561_takei]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11260561/
