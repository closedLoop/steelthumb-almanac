---
type: Procedure
title: 'Harvest, Ripen, and Handle Soursop Safely'
description: Picking firm mature-green Annona muricata by spine spacing and slight yellowing, managing climacteric softening without chilling injury below 10-13 °C, and enforcing strict seed and acetogenin toxicity precautions.
status: draft
sources:
  - id: ctahr-fn22
    title: 'UH-CTAHR Cooperative Extension: Soursop (F&N-22, June 2011)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf
  - id: morton-soursop
    title: 'Purdue NewCROP: Soursop (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/soursop.html
  - id: nparks-muricata
    title: 'NParks Flora&FaunaWeb Singapore: Annona muricata L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258
  - id: pmc-mex-annona
    title: 'Current Situation and Perspectives of Fruit Annonaceae in Mexico (PMC8747276)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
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
  relations:
    - predicate: applies_to
      target: /crops/soursop.md
  claims:
    - id: harvest-soursop-maturity
      kind: recommendation
      statement: Harvest soursop while still firm once glossy dark-green skin dulls toward slight yellowish-green, carpel margins smooth out, and the soft curved spines widen apart and yield slightly, rather than letting fruit soften on the tree where weight causes tearing drop and bruising.
      applicability:
        conditions: Mature-green harvest of field-grown fruit prior to climacteric softening.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2-3 harvest when dark green becomes slightly yellowish-green and soft spines flatten before bruising
        - source_id: nparks-muricata
          relation: supports
          locator: Harvest fully grown and firm when spines spread apart and shiny green turns dull-green or yellowish-green
        - source_id: morton-soursop
          relation: supports
          locator: Harvesting section warning ripe fruit falls and crushes
    - id: harvest-soursop-ripening-chilling
      kind: recommendation
      statement: Ripen mature-green soursop off the tree at ambient warm temperatures (about 18 to 25 °C) and 85 to 90% RH for 4 to 7 days until yielding to gentle palm pressure (optimal eating typically days 5 to 6 at peak ethylene production); avoid chilling unripe fruit below 10 to 13 °C to prevent chilling injury and failure to soften cleanly.
      applicability:
        conditions: Postharvest ripening, short-term storage, and fresh consumption window.
      quantity:
        property: ripening-duration
        unit: days
        min: 4
        max: 7
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 3 ripens 4-7 days at room temperature, peak eating 5-6 days; fridge extends ripe life 2-3 days although skin darkens
        - source_id: nparks-muricata
          relation: supports
          locator: Best eaten 5-6 days after harvesting
        - source_id: pmc-mex-annona
          relation: supports
          locator: Section 2.5 climacteric respiration 350 mL CO2/kg/h, ethylene 46.2-68.5 uL/kg/h, 85-90% RH, 12-15 °C pre-cooling / 13 °C cooling
    - id: harvest-soursop-toxic-prep
      kind: recommendation
      statement: Strain or pick out every shiny black seed manually before pureeing or blending soursop pulp, prevent crushed seed juice from contacting eyes, and do not consume home-brewed Annona leaf teas, bark preparations, or concentrated acetogenin supplements due to annonacin neurotoxicity linked to degenerative parkinsonism.
      applicability:
        conditions: Kitchen processing, beverage pressing, and food-safety stewardship.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 3-4 caution against toxic seeds, bark, and eye exposure
        - source_id: morton-soursop
          relation: supports
          locator: Toxicity section noting irritant/insecticidal seeds and toxic alkaloids in bark/leaves
        - source_id: pmc-cap-dose
          relation: supports
          locator: Thresholds above 0.2 fruit-years (OR 3.76) and herbal tea (OR 2.91) associated with severe cognitive/motor parkinsonism
        - source_id: pmc-cap-coagg
          relation: supports
          locator: Annonacin inhibits complex I and cross-seeds tau/alpha-synuclein pathology
        - source_id: efsa-annona
          relation: supports
          locator: Substantial uncertainty and neurotoxic potential with no safe chronic supplement dose established
---

# Harvest, Ripen, and Handle Soursop Safely

Return to crop overview: [Soursop crop profile](../crops/soursop.md).

## 1. Field Maturity Cues & Clipping

<a id="harvest-soursop-maturity"></a>
Unlike thin-skinned sugar apples that split right on the tree if picked late, heavy soursops tear away from the peduncle and shatter on impact if allowed to soften on the branch[^ctahr-fn22][^morton-soursop]. Harvest selectively every few days using clean clippers while the fruit is still **completely firm**, looking for three paired visual cues:
1. Glossy deep-green peel softens to a duller matte green or slightly yellowish-green tint[^ctahr-fn22][^nparks-muricata].
2. Soft, curved 6 mm spines spread noticeably farther apart as underlying carpels swell and smooth[^ctahr-fn22][^nparks-muricata].
3. Gentle thumb pressure near the stem end barely gives slightly rather than feeling rock-hard[^ctahr-fn22].

Immature fruit picked too early stays rubbery, turns flat or insipid, and fails to develop full aroma. Handle clipped fruit in single padded layers because soft spines bruise easily[^ctahr-fn22].

## 2. Climacteric Ripening & Chilling Guardrails

<a id="harvest-soursop-ripening-chilling"></a>
Soursop is an intensely climacteric fruit—after harvest, respiration surges up to ~350 mL CO₂/kg/h alongside an ethylene burst peaking around days 5–6[^ctahr-fn22][^pmc-mex-annona]:
- **Ripening window:** Hold mature-green fruit at warm ambient shade (18–25 °C) and high humidity (85–90% RH) for **4 to 7 days** until the flesh gives evenly under gentle palm pressure; peak aroma and sweetness usually align on days 5 to 6[^ctahr-fn22][^nparks-muricata][^pmc-mex-annona].
- **Prevent chilling injury:** Do not refrigerate unripe green soursop at household refrigerator temperatures (4–5 °C). Unripe soursop held below roughly **10–13 °C** suffers chilling injury, blackening unevenly without sweetening cleanly (commercial pre-cooling targets 12–15 °C and 13 °C holding only with tight postharvest timing)[^ctahr-fn22][^pmc-mex-annona].
- **Holding ripe fruit:** Once uniformly soft, chilled storage briefly extends usability by 2–3 days even though the peel darkens brown-black[^ctahr-fn22]. Strain and freeze deseedsed pulp promptly if not used immediately.

## 3. Food-Safety Separation: Seeds, Peel & Herbal Extracts

<a id="harvest-soursop-toxic-prep"></a>
Fresh, strained *Annona muricata* pulp is the sole culinary product; seeds, leaves, bark, and root tissues concentrate toxic isoquinoline alkaloids and lipophilic C₃₅/C₃₇ acetogenins (**annonacin** and relatives)[^ctahr-fn22][^morton-soursop][^pmc-mex-annona]:

1. **Never blend whole segments with seeds:** High-speed blenders nick or pulverize the hard dark seeds, releasing toxic resin and acetogenins into smoothies or nectars. Halve or quarter ripe fruit, strip seeds cleanly away from the fibrous carpels over a colander or food mill, and discard every seed in closed compost or trash[^ctahr-fn22].
2. **Protect eyes during seed handling:** Crushed or wet seed juice is severely irritating to mucous membranes and eyes; wash hands thoroughly before touching your face and keep children away from split seeds[^ctahr-fn22][^morton-soursop].
3. **Avoid leaf infusions, bark decoctions, and commercial extracts—and moderate cumulative intake:** Epidemiological and neuropathological evidence links *Annona muricata* acetogenin exposure (specifically **annonacin**, a potent mitochondrial complex I inhibitor that promotes tau/α-synuclein coaggregation) with Guadeloupean/Caribbean atypical parkinsonism and cognitive decline[^pmc-cap-coagg][^pmc-cap-dose]. A 2022 clinical cohort reported worse motor/cognitive severity at much lower cumulative exposure than once assumed—above 0.2 fruit-years (OR 3.76) or any Annonaceae herbal tea consumption (OR 2.91)[^pmc-cap-dose]—and the BfR/EFSA evaluation concluded that neurotoxic potential precludes establishing any safe intake level for *A. muricata* dietary supplements[^efsa-annona]. Enjoy strained fresh soursop pulp only as an occasional seasonal fruit rather than a daily health tonic or leaf tea.

## Footnotes

[^ctahr-fn22]: Love, K., & Paull, R. E. (2011), *Soursop (F&N-22)*, UH–CTAHR Cooperative Extension, [CTAHR PDF](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf).
[^morton-soursop]: Morton, J. F. (1987), *Soursop — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/soursop.html).
[^nparks-muricata]: NParks Flora&FaunaWeb Singapore, *Annona muricata* L., [NParks](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258).
[^pmc-mex-annona]: Hernández Fuentes, L. M., et al. (2022), *Current Situation and Perspectives of Fruit Annonaceae in Mexico*, Plants via PMC, [PMC8747276](https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
[^pmc-cap-coagg]: González-Lizárraga, F., et al. (2025), *Protein Coaggregation in Caribbean Atypical Parkinsonism: The Contribution of Annonacin*, [PMC12287488](https://pmc.ncbi.nlm.nih.gov/articles/PMC12287488/).
[^efsa-annona]: Raclariu-Manolica, A. C., Bakhiya, N., & Hirsch-Ernst, K. I. (2020), *Risk assessment regarding the use of Annona muricata in food supplements*, BfR / EFSA EU-FORA Series 3, [EFSA PDF](https://www.efsa.europa.eu/sites/default/files/corporate_publications/files/200907-eu-fora-series-3.pdf).
