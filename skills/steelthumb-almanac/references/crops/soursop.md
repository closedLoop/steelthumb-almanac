---
type: Crop
title: Soursop
description: 'Strictly warm tropical evergreen Annona fruit crop (Annona muricata L.) grown for creamy subacid fibrous pulp; requires freeze-free humid lowland conditions, hand pollination where nitidulid beetles are scarce, and strict separation of toxic seeds and herbal extracts.'
status: draft
sources:
  - id: grin-muricata
    title: 'GRIN-Global Taxonomy: Annona muricata L. (Taxon 3492)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3492
  - id: ctahr-fn22
    title: 'UH-CTAHR Cooperative Extension: Soursop (F&N-22, June 2011)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf
  - id: morton-soursop
    title: 'Purdue NewCROP: Soursop (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/soursop.html
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: nparks-muricata
    title: 'NParks Flora&FaunaWeb Singapore: Annona muricata L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258
  - id: pmc-cap-dose
    title: 'Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism (PMC10092620)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
  - id: pmc-cap-coagg
    title: 'Protein Coaggregation in Caribbean Atypical Parkinsonism: The Contribution of Annonacin (PMC12287488)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12287488/
  - id: efsa-annona
    title: 'BfR / EFSA EU-FORA Series 3: Risk Assessment Regarding Annona muricata in Food Supplements (2020)'
    resource: https://www.efsa.europa.eu/sites/default/files/corporate_publications/files/200907-eu-fora-series-3.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: soursop-botany-climate
      kind: descriptive
      statement: Soursop (Annona muricata L.) is an evergreen lowland tropical tree (3 to 10 m tall) native to the tropical Americas that thrives optimally around 20 to 30 °C (68 to 86 °F), suffers chilling injury below roughly 10 °C (50 °F), and incurs freeze damage or death at 0 °C (32 °F).
      applicability:
        conditions: True lowland tropical and near-frost-free coastal microclimates below roughly 800 to 1,070 m elevation.
      quantity:
        property: optimum-growing-temperature
        unit: °C
        min: 20.0
        max: 30.0
      evidence:
        - source_id: grin-muricata
          relation: supports
          locator: Accepted species Annona muricata L. and native Neotropical distribution
        - source_id: ifas-hs1499
          relation: supports
          locator: Table 1 guanabana 68-86 °F optimum, 30-32 °F freeze damage, <50 °F chilling
        - source_id: nparks-muricata
          relation: supports
          locator: Evergreen morphology 3.0-10.0 m height
    - id: soursop-dichogamy-yield
      kind: recommendation
      statement: Because Annona muricata exhibits protogynous dichogamy with sparse native beetle pollinators outside Neotropical habitats and desiccation of stigmas in hot dry air (27 to 32 °C at 30% RH), manual paintbrush pollination during humid morning receptivity prevents small, lopsided fruit caused by unfertilized carpels.
      applicability:
        conditions: Bearing trees flowering during warm dry periods or outside dense nitidulid beetle populations.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 pollination requirements, 80% RH / 70s °F vs 30% RH / 80-90 °F, lopsided fruit from unfertilized ovules
        - source_id: ifas-eny834
          relation: supports
          locator: p. 1-2 Annonaceae protogynous dichogamy and nitidulid beetle pollination biology
    - id: soursop-drainage-disagreement
      kind: descriptive
      statement: Extension authorities consistently prefer deep, well-drained soils at pH 5.0 to 6.5 (tolerating light to calcareous profiles without salinity), though UF/IFAS HS1499 rates guanabana moderately flood-tolerant relative to sugar apple while Hawaii and Singapore guidance warn against standing water and saturated root rot.
      applicability:
        conditions: Field planting on coastal sands, volcanic loams, or high-water-table beds.
      quantity:
        property: soil-ph-preferred
        unit: pH
        min: 5.0
        max: 6.5
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 1 best growth pH 5.0-6.5, moderate fertility, good drainage
        - source_id: nparks-muricata
          relation: qualifies
          locator: Tolerates most soils except waterlogged conditions
        - source_id: ifas-hs1499
          relation: qualifies
          locator: Table 1 rates guanabana moderately flood tolerant compared with intolerant sugar apple
    - id: soursop-annonacin-safety
      kind: recommendation
      statement: Discard all bitter black seeds cleanly without blending or cracking them, keep seed juice and crushed powder away from eyes, and avoid concentrated leaf teas, bark decoctions, or dietary supplements because Annona muricata contains the neurotoxic mitochondrial complex I inhibitor annonacin and cytotoxic alkaloids associated with Caribbean atypical parkinsonism.
      applicability:
        conditions: Culinary processing of fresh pulp, beverage preparation, and herbal tea/supplement cautionary guidance.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 3-4 toxic seeds and bark; wear eye protection against toxic seed juice
        - source_id: morton-soursop
          relation: supports
          locator: Toxicity section on irritant crushed seeds and toxic leaves/bark
        - source_id: pmc-cap-dose
          relation: supports
          locator: Caribbean parkinsonism cohort dose-response above 0.2 fruit-years (OR 3.76) and herbal tea (OR 2.91)
        - source_id: pmc-cap-coagg
          relation: supports
          locator: Annonacin complex I inhibition and tau/alpha-synuclein coaggregation
        - source_id: efsa-annona
          relation: supports
          locator: BfR/EFSA evaluation finding no safe intake level established for A. muricata food supplements
---

# Soursop (*Annona muricata*)

Soursop (*Annona muricata* L., known across the Spanish- and Portuguese-speaking tropics as *guanábana* or *graviola*)[^grin-muricata] is a strictly warm lowland tropical evergreen tree producing the largest aggregate fruit in the *Annona* genus[^ctahr-fn22][^morton-soursop]. Its white, fibrous, aromatic pulp balances bright subacid sweetness—resembling strawberry-pineapple notes over creamy citrus—making it prized primarily for strained juices, nectar, ice cream, and fresh dessert eating once its bitter dark seeds are cleanly separated[^ctahr-fn22][^nparks-muricata].

<a id="soursop-botany-climate"></a>
## Climate Niche Within Edible *Annona* Crops

Within the four major cultivated custard-apple crops, *Annona muricata* occupies the warmest, most frost-intolerant ecological tier[^ifas-hs1499]. Whereas cherimoya (*Annona cherimola*) demands cool frost-free highland valleys or mild coastal Mediterranean summers and drops flowers under hot dry heat, and both sugar apple (*A. squamosa*) and hybrid atemoya tolerate cool winter quiescence and brief dips near 28–29 °F, soursop remains evergreen in warm lowland climates up to roughly 800–1,070 m elevation, grows best at 20–30 °C (68–86 °F), suffers chilling injury below roughly 10 °C (50 °F), and sustains freeze injury or death right at 0 °C (32 °F)[^ctahr-fn22][^ifas-hs1499][^ifas-garden-annona][^nparks-muricata]. Windbreaks are essential because soursop is intolerant of constant wind, which desiccates tender blooms and mechanically stresses shallow fibrous roots[^ctahr-fn22][^ifas-hs1499][^nparks-muricata].

<a id="soursop-drainage-disagreement"></a>
## Quick Reference & Diagnostic Summary

| Aspect | Practical Standard |
| --- | --- |
| **Material** | Selected clonal grafts ('Morada', 'Guanay-1/2/3', fiberless selections) fruit in ~3 years and hold low canopy vigor; true-to-type seedlings germinate in 20–30 days and fruit in 3–5 years[^ctahr-fn22][^nparks-muricata]. |
| **Site / Soil / pH** | Full sun in warm frost-free, wind-sheltered sites; well-drained loam or coastal sand at pH 5.0–6.5[^ctahr-fn22]. *Evidence nuance:* UF/IFAS HS1499 rates guanábana moderately flood-tolerant relative to sugar apple[^ifas-hs1499], whereas Hawaii and Singapore guides caution against standing water or waterlogging[^ctahr-fn22][^nparks-muricata]; avoid saline irrigation[^ctahr-fn22]. |
| **Planting & Spacing** | Commercial orchards space 3.7–4.5 m to 6 × 7.5 m; small home gardens plant 2.4 × 2.4 m (pruned aggressively to 1.8–3.7 m height)[^ctahr-fn22]. Keep thick mulch pulled 15–30 cm off the trunk to protect shallow fibrous roots without collar rot[^ctahr-fn22][^nparks-muricata]. |
| **Pollination & Care** | <a id="soursop-dichogamy-yield"></a>Flowers exhibit **protogynous dichogamy** (female stigma sticky and receptive first, pollen shed later)[^ifas-eny834]. Cool-humid morning/evening bloom (70s °F, ~80% RH) aids natural beetles; hot dry weather (~80–90 °F, 30% RH) dries stigmas prematurely, causing small lopsided fruit unless hand-pollinated with a fine brush[^ctahr-fn22]. Prune 1/3 previous growth in early spring/dry season to hold 2.4–3.7 m height[^ifas-garden-annona]. |
| **Diagnostics & Pests** | Check developing fruitlets for 2 mm black seed-borer exit holes (*Bephrata/Bephratelloides maculicollis*) and brown mummy rot (bag fruitlets early after set, noting bagging can shelter mealybugs)[^ctahr-fn22][^ifas-eny834]; distinguish anthracnose tip-blackening (*Colletotrichum gloeosporioides*) in wet canopies[^ctahr-fn22][^nparks-muricata] and pink hibiscus mealybug (*Maconellicoccus hirsutus*) or bronze mite russet (*Brevipalpus phoenicis*)[^ifas-eny834]. |
| **Harvest & Postharvest** | Pick firm once dark glossy green shifts duller/yellowish-green and soft curved spines separate smoothly; never allow tree-ripening or fruit falls and crushes[^ctahr-fn22][^nparks-muricata]. Ripen 4–7 days at 18–25 °C until yielding to thumb pressure; do not chill unripe fruit below 10–13 °C[^ctahr-fn22]. |
| **Safety & Toxins** | <a id="soursop-annonacin-safety"></a>**High-priority food safety:** Discard every bitter black seed without crushing in blenders (seed juice causes severe eye irritation/blindness risk)[^ctahr-fn22][^morton-soursop]; avoid leaf teas, bark decoctions, and concentrated extracts because acetogenins (especially **annonacin**, a mitochondrial complex I inhibitor) are linked to atypical parkinsonism and cognitive worsening above low cumulative thresholds[^pmc-cap-dose][^pmc-cap-coagg][^efsa-annona]. |
| **Linked Bundle Docs** | [Establish Soursop](../procedures/establish-soursop.md) • [Pollinate, Prune & Diagnose Soursop](../procedures/pollinate-soursop.md) • [Harvest, Ripen & Handle Soursop Safely](../procedures/harvest-soursop.md) • [Soursop Research Ledger](../sources/soursop-research.md) |

## Footnotes

[^grin-muricata]: USDA-ARS GRIN-Global Taxonomy, *Annona muricata* L. (Taxon 3492), [GRIN](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3492).
[^ctahr-fn22]: Love, K., & Paull, R. E. (2011), *Soursop (F&N-22)*, University of Hawai‘i CTAHR Cooperative Extension, [CTAHR PDF](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf).
[^morton-soursop]: Morton, J. F. (1987), *Soursop — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/soursop.html).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^nparks-muricata]: NParks Flora&FaunaWeb Singapore, *Annona muricata* L., [NParks](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
[^pmc-cap-coagg]: González-Lizárraga, F., et al. (2025), *Protein Coaggregation in Caribbean Atypical Parkinsonism: The Contribution of Annonacin*, [PMC12287488](https://pmc.ncbi.nlm.nih.gov/articles/PMC12287488/).
[^efsa-annona]: Raclariu-Manolica, A. C., Bakhiya, N., & Hirsch-Ernst, K. I. (2020), *Risk assessment regarding the use of Annona muricata in food supplements*, BfR / EFSA EU-FORA Series 3, [EFSA PDF](https://www.efsa.europa.eu/sites/default/files/corporate_publications/files/200907-eu-fora-series-3.pdf).
