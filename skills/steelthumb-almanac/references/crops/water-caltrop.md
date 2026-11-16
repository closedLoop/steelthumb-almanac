---
id: /crops/water-caltrop.md
title: 'Water Caltrop (Trapa bicornis and Trapa natans)'
type: Crop
status: draft
taxonomy:
  kingdom: Plantae
  family: Lythraceae
  genus: Trapa
  species: Trapa natans
common_names:
  - water caltrop
  - horned water chestnut
  - singhara
  - Trapa bicornis
  - ling jiao
  - European water chestnut
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
  links:
    establish: /procedures/establish-water-caltrop.md
    harvest: /procedures/harvest-water-caltrop.md
    research: /sources/water-caltrop-research.md
  claims:
    - id: wc-taxonomy-and-eleocharis-separation
      kind: descriptive
      statement: >-
        Water caltrop comprises floating-rosette annual aquatic herbs of the
        genus Trapa (Lythraceae, formerly Trapaceae)—notably cultivated
        diploid two-horned forms treated as Trapa bicornis or T. natans var.
        bispinosa alongside wild four-horned polyploid T. natans—and must be
        strictly distinguished from the Asian culinary water chestnut corm
        Eleocharis dulcis (Cyperaceae, an emergent sedge) as well as sprawling
        pondweeds such as Ludwigia sedioides and L. peploides.
      evidence:
        - source_id: usda-grin-trapa-natans
          relation: supports
          note: Establishes Trapa natans L. in Lythraceae and synonymizes cultivated T. bicornis / var. bispinosa within the complex.
        - source_id: usda-grin-trapa-bicornis
          relation: supports
          note: Cross-references Trapa bicornis Osbeck taxonomy record under GRIN-Global.
        - source_id: pmc-trapa-genomics
          relation: supports
          note: Separates diploid 2-horned cultivated T. bicornis from wild 4-horned T. incisa and allopolyploid lineages.
        - source_id: uwsp-water-chestnut
          relation: supports
          note: Explicitly warns that culinary canned Asian water chestnut is Eleocharis dulcis rather than Trapa natans.
        - source_id: usgs-nas-trapa
          relation: supports
          note: Identifies non-native/native surface rosette lookalikes Ludwigia sedioides and L. peploides.
    - id: wc-invasive-bans-and-containment
      kind: recommendation
      statement: >-
        Verify state, provincial, and national aquatic-weed statutes before
        acquiring or cultivating any Trapa seed, and grow permitted cultivated
        two-horned T. bicornis stock solely inside hydrologically isolated
        tanks or zero-outlet lined ponds: wild four-horned Trapa natans forms
        suffocating canopy mats, depletes dissolved oxygen, produces sharp
        four-spined nuts viable for 2 to 12 years in sediment, and is banned,
        quarantined, or listed as prohibited across numerous US jurisdictions
        including NY, MA, CT, FL, MN, OR, WA, VT, NC, AL, AZ, ME, and SC.
      quantity:
        property: sediment_seed_viability_duration
        min: 2
        max: 12
        unit: years
      evidence:
        - source_id: usda-nisic-trapa
          relation: supports
          note: Profiles federal invasive status and aquatic ecosystem impacts across North America.
        - source_id: usfws-trapa-erss
          relation: supports
          note: Enumerates NY 1949 statute, state bans/quarantines (AL, AZ, CT, FL, MA, ME, MN, NC, OR, SC, VT, WA), and escape risk from mail-order T. natans var. bispinosa.
        - source_id: mn-dnr-invasives
          relation: supports
          note: Confirms prohibited invasive aquatic plant statutory restrictions in Minnesota.
        - source_id: uwsp-water-chestnut
          relation: supports
          note: Documents up to 12-year seedbank viability and ~1-inch sharp spines capable of puncturing shoes and skin.
        - source_id: usgs-nas-trapa
          relation: supports
          note: Documents 2–5 year routine dormancy up to 12 years and current US watershed occurrence states.
    - id: wc-fasciolopsis-boiling-safety
      kind: recommendation
      statement: >-
        Never peel or crack raw Trapa nuts with your teeth or consume raw
        freshwater pond kernels: raw shells from snail-bearing stagnant ponds
        (Segmentina, Hippeutis, or Gyraulus intermediate hosts exposed to human
        or swine waste) transmit Fasciolopsis buski giant intestinal fluke
        metacercariae, and raw kernels also harbor heat-labile toxins;
        scrub nuts clean in potable water and boil thoroughly before
        hand-peeling.
      evidence:
        - source_id: cdc-fasciolopsis-lifecycle
          relation: supports
          note: Confirms transmission of encysted metacercariae on aquatic water caltrop shells in human and porcine hosts.
        - source_id: pmc-fasciolopsis-review
          relation: supports
          note: Documents human fasciolopsiasis caused specifically by cracking/peeling raw aquatic nuts with teeth and ingesting metacercariae.
        - source_id: pmc-fasciolopsis-2009
          relation: supports
          note: Identifies planorbid snail intermediate hosts and endemic water-caltrop exposure route.
        - source_id: pfaf-trapa-natans
          relation: supports
          note: Notes mildly toxic compounds in raw water caltrop kernels neutralized by thorough cooking.
    - id: wc-regional-water-chemistry-divergence
      kind: hypothesis
      statement: >-
        Water caltrop shows conflicting published pH and hardness bounds:
        temperate horticultural references state Trapa natans favors slightly
        acidic rich sediment and dislikes calcium-rich hard water, whereas
        North American field invasions tolerate pH 6.7–8.2 (12–128 mg/L CaCO3
        alkalinity) and Indian commercial singhara (T. natans var. bispinosa)
        thrives in neutral-to-slightly-alkaline heavy muddy ponds around pH 7.2.
      quantity:
        property: reported_field_water_ph
        min: 6.7
        max: 8.2
        unit: pH
      evidence:
        - source_id: usgs-nas-trapa
          relation: supports
          note: Records natural North American populations thriving across pH 6.7–8.2 and alkalinity 12–128 mg/L CaCO3.
        - source_id: jans-jana-2019
          relation: supports
          note: Documents commercial Darbhanga singhara cultivation on heavy muddy soil at pH 7.2 under 1.0–1.5 m standing water.
        - source_id: pfaf-trapa-natans
          relation: contradicts
          note: States cultivated plants prefer slightly acidic rich water/soil and dislike calcium-rich hard water.
sources:
  - id: usda-grin-trapa-natans
    title: 'GRIN-Global: Trapa natans L. taxonomy record (#36824)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36824
  - id: usda-grin-trapa-bicornis
    title: 'GRIN-Global: Trapa bicornis Osbeck taxonomy record (#40035)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40035
  - id: pmc-trapa-genomics
    title: 'Fan et al. (2023): Genomic insights into cultivated Trapa bicornis and wild relatives'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10290653/
  - id: uwsp-water-chestnut
    title: 'UW-Stevens Point Extension Lakes: Water Chestnut (Trapa natans) fact sheet'
    resource: https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf
  - id: usgs-nas-trapa
    title: 'USGS Nonindigenous Aquatic Species: Trapa natans profile (#263)'
    resource: https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263
  - id: usda-nisic-trapa
    title: 'USDA National Invasive Species Information Center: Water Chestnut'
    resource: https://www.invasivespeciesinfo.gov/aquatic/plants/water-chestnut
  - id: usfws-trapa-erss
    title: 'USFWS Ecological Risk Screening Summary: Water Chestnut (Trapa natans)'
    resource: https://www.fws.gov/sites/default/files/documents/Ecological-Risk-Screening-Summary-Water-Chestnut.pdf
  - id: mn-dnr-invasives
    title: 'Minnesota DNR: Invasive Aquatic Plant Laws'
    resource: https://www.dnr.state.mn.us/invasives/laws.html
  - id: cdc-fasciolopsis-lifecycle
    title: 'CDC PHIL Image #26718: Fasciolopsis buski transmission and life cycle'
    resource: https://wwwn.cdc.gov/phil/Details.aspx?pid=26718
  - id: pmc-fasciolopsis-review
    title: 'Wu et al. (2020): Fasciolopsis buski transmission and clinical review'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
  - id: pmc-fasciolopsis-2009
    title: 'Mas-Coma et al. (2009): Fasciolopsis buski snail hosts and aquatic plant infection'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/
  - id: pfaf-trapa-natans
    title: 'Plants For A Future (PFAF): Trapa natans plant database entry'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans
  - id: jans-jana-2019
    title: 'Jana et al. (2019): Improved production technology of water chestnut (Trapa natans var. bispinosa)'
    resource: https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752
---

# Water Caltrop (*Trapa bicornis* and *Trapa natans*)

Water caltrop (*Trapa bicornis* Osbeck / *T. natans* L., known commercially in South Asia as *singhara* and in East Asia as *ling jiao*) is a warm-season, floating-rosette annual aquatic nut crop producing crisp, starchy kernels inside woody horned fruits suspended just below each surface rosette[^usda-grin-trapa-natans][^jans-jana-2019][^pmc-trapa-genomics]. Strict legal checks, physical hydrological containment, and thorough thermal cooking are mandatory wherever this crop is grown or handled[^usfws-trapa-erss][^pmc-fasciolopsis-review].

## Quick Reference

| Topic | Operational Guidance | Linked Docs & Notes |
|---|---|---|
| **Material** | Cultivated two-horned *Trapa bicornis* (*T. natans* var. *bispinosa*) strains such as Indian **Green Spineless** or **Red Spineless** and Chinese `'Su Zhou'`, kept continuously moist/submerged until seeding; strictly distinct from canned sedge corms (*Eleocharis dulcis*) | [Research notes](../sources/water-caltrop-research.md); wild 4-horned *T. natans* is heavily restricted[^uwsp-water-chestnut][^jans-jana-2019] |
| **Site / Soil / Substrate** | Full-sun calm freshwater lined tank, isolated basin, or static pond with rich muddy mineral bottom; `< 1 m` optimal for two-horned *T. bispinosa* vs `1.0–1.5 m` South Asian paddy ponds (or `< 60 cm` in cool tubs); check local pH tolerance vs soft/hard water conflict | [Regional pH conflict claim](#wc-regional-water-chemistry-divergence); avoid flowing streams[^usgs-nas-trapa][^jans-jana-2019] |
| **Planting / Spacing / Propagules** | Stratify viable submerged nuts >= 9 weeks below `30 °C`; sink sprouted nuts at `12–15 °C` germination into heavy mud (`1 x 2 m` commercial field spacing in perennial mud basins or spacious single rosettes in tubs) once warm `25–30 °C` vegetative water approaches | Full steps in [Establish water caltrop](../procedures/establish-water-caltrop.md) |
| **Care / Sanitation / Containment** | Enforce zero-outlet lined perimeter barriers and livestock/wildlife exclusion so sharp-spined nuts cannot drift downstream; control water chestnut beetle (*Galerucella birmanica*) and waterlily aphid (*Rhopalosiphum nymphaeae*); never store dried seed for future planting | Up to 15–20 rosettes/plant and 20 nuts/rosette require early canopy/containment planning[^usgs-nas-trapa][^jans-jana-2019] |
| **Diagnostics / Investigate** | Dry shriveled stored nuts failing to sprout -> recalcitrant seed desiccation killed embryo; shot-hole defoliation on floating leaves -> *Galerucella birmanica* beetle; distorted reddish undersides -> *Rhopalosiphum nymphaeae*; four rigid ~1-inch woody spines on volunteer pond plants -> wild invasive 4-horned *T. natans* (pull cleanly before drop) | Check petiole bladders and spiny vs spineless horns[^uwsp-water-chestnut][^jans-jana-2019] |
| **Harvest & Postharvest / Preparation** | Harvest maturing sub-surface nuts late summer through autumn (late Sept–Nov in subtropical ponds) as horns color; keep fresh market nuts cool (`10–15 °C`) in water or boil thoroughly and peel before fresh/flour use; dry cleaned kernels (~`9–10%` moisture) carefully against grain borers | Full workflow in [Harvest water caltrop](../procedures/harvest-water-caltrop.md) |
| **Safety / Toxins / Lookalikes** | **LAW**: Four-horned *T. natans* (and many mail-order *bispinosa* stocks) is illegal/quarantined across numerous US states; **PARASITES**: **NEVER** peel/crack raw husks with teeth—wash and boil thoroughly to destroy *Fasciolopsis buski* fluke cysts and heat-labile raw seed toxins; wear heavy boots around 4-spined volunteers | See [Food-safety claim](#wc-fasciolopsis-boiling-safety) & [Invasive claim](#wc-invasive-bans-and-containment) |
| **Sources & Gaps** | Strong USDA/USFWS/USGS statutory data, ICAR agronomy (`1 x 2 m`, fertilization, cultivar yield), genomic taxonomy, and CDC/PMC parasite safety; missing controlled multi-site pH (`5.5–8.2`) hardening trial reconciliation and temperate backyard container tub yield budgets | Detailed evidence index in [Water caltrop research](../sources/water-caltrop-research.md) |

## Taxonomic Separation and Aquatic Lookalikes

<a id="wc-taxonomy-and-eleocharis-separation"></a>
Water caltrop comprises floating-rosette annual aquatic herbs of the genus *Trapa* (Lythraceae, formerly Trapaceae)—notably cultivated diploid two-horned forms treated as *Trapa bicornis* or *T. natans* var. *bispinosa* alongside wild four-horned polyploid *T. natans*—and must be strictly distinguished from the Asian culinary water chestnut corm *Eleocharis dulcis* (Cyperaceae, an emergent sedge) as well as sprawling pondweeds such as *Ludwigia sedioides* and *L. peploides*[^usda-grin-trapa-natans][^usda-grin-trapa-bicornis][^pmc-trapa-genomics][^uwsp-water-chestnut][^usgs-nas-trapa].

## Invasive Weed Statutes and Biosecurity Containment

<a id="wc-invasive-bans-and-containment"></a>
Verify state, provincial, and national aquatic-weed statutes before acquiring or cultivating any *Trapa* seed, and grow permitted cultivated two-horned *T. bicornis* stock solely inside hydrologically isolated tanks or zero-outlet lined ponds: wild four-horned *Trapa natans* forms suffocating canopy mats, depletes dissolved oxygen, produces sharp four-spined nuts viable for 2 to 12 years in sediment, and is banned, quarantined, or listed as prohibited across numerous US jurisdictions including NY, MA, CT, FL, MN, OR, WA, VT, NC, AL, AZ, ME, and SC[^usda-nisic-trapa][^usfws-trapa-erss][^mn-dnr-invasives][^uwsp-water-chestnut][^usgs-nas-trapa].

## Water Chemistry: Preserved Botanical Disagreement

<a id="wc-regional-water-chemistry-divergence"></a>
Water caltrop shows conflicting published pH and hardness bounds: temperate horticultural references state *Trapa natans* favors slightly acidic rich sediment and dislikes calcium-rich hard water[^pfaf-trapa-natans], whereas North American field invasions tolerate pH `6.7–8.2` (`12–128 mg/L` CaCO3 alkalinity)[^usgs-nas-trapa] and Indian commercial *singhara* (*T. natans* var. *bispinosa*) thrives in neutral-to-slightly-alkaline heavy muddy ponds around pH `7.2`[^jans-jana-2019]. Test both substrate mud and source water in trial basins rather than forcing strong chemical acidification without monitoring rosette vigor.

## Parasite Sanitation and Culinary Preparation Safety

<a id="wc-fasciolopsis-boiling-safety"></a>
Never peel or crack raw *Trapa* nuts with your teeth or consume raw freshwater pond kernels: raw shells from snail-bearing stagnant ponds (*Segmentina*, *Hippeutis*, or *Gyraulus* intermediate hosts exposed to human or swine waste) transmit *Fasciolopsis buski* giant intestinal fluke metacercariae[^cdc-fasciolopsis-lifecycle][^pmc-fasciolopsis-review][^pmc-fasciolopsis-2009], and raw kernels also harbor heat-labile toxins[^pfaf-trapa-natans]; scrub nuts clean in potable water and boil thoroughly before hand-peeling.

For hydrologically secure establishment and pond/tub parameters, follow [Establish water caltrop](../procedures/establish-water-caltrop.md); for autumn nut harvest, submerged vs dried postharvest handling, and boiling protocols, follow [Harvest water caltrop](../procedures/harvest-water-caltrop.md).

[^usda-grin-trapa-natans]: USDA-ARS GRIN-Global Taxon #36824 (*Trapa natans* L.) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=36824
[^usda-grin-trapa-bicornis]: USDA-ARS GRIN-Global Taxon #40035 (*Trapa bicornis* Osbeck) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=40035
[^pmc-trapa-genomics]: Fan et al. (2023), PMC10290653 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10290653/
[^uwsp-water-chestnut]: UW-Stevens Point Extension Lakes Water Chestnut fact sheet — https://www.uwsp.edu/extension-lakes/wp-content/uploads/sites/39/2026/06/18WaterChestnut.pdf
[^usgs-nas-trapa]: USGS Nonindigenous Aquatic Species Fact Sheet #263 — https://nas.er.usgs.gov/queries/factsheet.aspx?SpeciesID=263
[^usda-nisic-trapa]: USDA National Invasive Species Information Center: Water Chestnut — https://www.invasivespeciesinfo.gov/aquatic/plants/water-chestnut
[^usfws-trapa-erss]: USFWS Ecological Risk Screening Summary: Water Chestnut (*Trapa natans*) — https://www.fws.gov/sites/default/files/documents/Ecological-Risk-Screening-Summary-Water-Chestnut.pdf
[^mn-dnr-invasives]: Minnesota DNR Invasive Aquatic Plant Laws — https://www.dnr.state.mn.us/invasives/laws.html
[^cdc-fasciolopsis-lifecycle]: CDC PHIL #26718 (*Fasciolopsis buski* life cycle) — https://wwwn.cdc.gov/phil/Details.aspx?pid=26718
[^pmc-fasciolopsis-review]: Wu et al. (2020), *Am. J. Trop. Med. Hyg.* / PMC7695077 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
[^pmc-fasciolopsis-2009]: Mas-Coma et al. (2009), *Acta Trop.* / PMC2769220 — https://pmc.ncbi.nlm.nih.gov/articles/PMC2769220/
[^pfaf-trapa-natans]: Plants For A Future (PFAF): *Trapa natans* — https://pfaf.org/user/Plant.aspx?LatinName=Trapa+natans
[^jans-jana-2019]: Jana et al. (2019), *J. Appl. Nat. Sci.* 11(2):528-533 — https://journals.ansfoundation.org/index.php/jans/article/download/2105/1807/4752
