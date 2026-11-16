---
type: Procedure
title: 'Pollinate Pawpaw (Protogynous Brush Method) and Diagnose Canopy Pests'
status: draft
sources:
  - id: kysu_garden
    title: 'Kentucky State University / PawPaw Foundation: Pawpaws in the Garden'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
  - id: kysu_organic
    title: 'Kentucky State University Extension: Organic Pawpaw Production'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
  - id: purdue_pawpaw
    title: 'Purdue University Extension HO-220: Growing Pawpaws'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
  - id: cornell_pawpaw
    title: 'Cornell Small Farms / NCAT: Pawpaw - A Tropical Fruit for Temperate Climates'
    resource: https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pollinate-pawpaw-cross-pollen-brush
      kind: recommendation
      statement: "Hand-pollinate isolated or lightly visited pawpaw trees by using a flexible artist's brush to pick yellow pollen dust from brown, loose, crumbly anthers on one cultivar and dabbing it onto glossy green stigmas of a second unrelated clone while the recipient flower's anther ball is still firm and green."
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Pollination and Fruit Set
        - source_id: kysu_garden
          relation: supports
          locator: Protogynous floral stages & hand pollination
        - source_id: cornell_pawpaw
          relation: supports
          locator: Pollination fly/beetle vs hand pollination
    - id: pollinate-pawpaw-overcrop-thinning
      kind: recommendation
      statement: Avoid overcropping young or hand-pollinated limbs with excessive fruit clusters because heavy loads depress fruit size, reduce vegetative shoot vigor, and risk branch breakage.
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Pollination overcropping caution
    - id: diagnose-pawpaw-pests-and-ambrosia
      kind: recommendation
      statement: "Check withering flowers for 5 mm Talponia plummeriana peduncle borer larvae, hand-pick webbed foliage infested by Asimina webworm (or apply Bt/spinosad only if defoliation threatens shoots), prune dense interiors against humid-weather Phyllosticta spot, and keep stacked firewood away to prevent Asian ambrosia beetle Fusarium dieback."
      evidence:
        - source_id: purdue_pawpaw
          relation: supports
          locator: Pests Talponia plummeriana and Eurytides marcellus
        - source_id: cornell_pawpaw
          relation: supports
          locator: Pests and Diseases Omphalocera munroei & Phyllosticta
        - source_id: kysu_organic
          relation: supports
          locator: Asian ambrosia beetle wood piles
  relations:
    - predicate: applies_to
      target: /crops/pawpaw.md
---

# Pollinate Pawpaw (Protogynous Brush Method) and Diagnose Canopy Pests

This procedure applies to [Pawpaw](../crops/pawpaw.md). Because native carrion flies and sap beetles are unreliable on small home plantings[^purdue_pawpaw][^cornell_pawpaw], deliberate floral-stage timing makes the difference between bare limbs and multi-fruit clusters.

## 1. Matching male and female phases for hand pollination

<a id="pollinate-pawpaw-cross-pollen-brush"></a>Pawpaw blossoms are **protogynous** (stigmas mature days before the flower's own anthers shed pollen) and typically self-incompatible[^purdue_pawpaw][^kysu_garden]:
1. **Collect ripe donor pollen (Tree A):** Look for older dark maroon blossoms whose anther ball has turned **brown, loose, and crumbly**; gently swirl a soft, small flexible artist's brush until golden-yellow pollen dust coats the bristles[^purdue_pawpaw][^kysu_garden].
2. **Pollinate receptive stigmas (Tree B — different cultivar):** Find younger flowers whose pistil/stigma tips are **bright green and glossy** while the surrounding anther ball is still **hard and green**[^purdue_pawpaw][^kysu_garden]. Dab donor pollen lightly across those glossy green stigmas.
3. **Prevent overcropping:** <a id="pollinate-pawpaw-overcrop-thinning"></a>Hand pollination easily oversets young branches; thin overly dense clusters early if limb bending or small fruit size threatens canopy health[^purdue_pawpaw]. Large multi-cultivar orchards often draw adequate native flies and beetles without hand work[^cornell_pawpaw].

## 2. Diagnostic canopy triage

<a id="diagnose-pawpaw-pests-and-ambrosia"></a>
- **Blossoms suddenly wilt and drop in spring:** Slice open fallen flower bases/peduncles to spot tiny ~5 mm pawpaw peduncle borer larvae (*Talponia plummeriana*)[^purdue_pawpaw][^cornell_pawpaw].
- **Foliage webbed and chewed in summer:** Tightly webbed leaves accompanied by twig/stem feeding or girdling indicate *Asimina* webworm (*Omphalocera munroei*)—prune and destroy webs early (or use Bt / spinosad if heavy); by contrast, solitary unwebbed caterpillars stripping isolated young leaves are usually Zebra Swallowtail (*Eurytides marcellus*), a prized native butterfly rarely requiring control[^cornell_pawpaw][^purdue_pawpaw].
- **Hard black lesions cracking expanding fruit skin:** High summer humidity and unvented foliage favor *Phyllosticta* and greasy blotch (*Zygophiala jamaicensis*); light surface scabs do not spoil inner flesh, though open cracks shorten storage life—improve airflow by pruning and spacing[^cornell_pawpaw][^kysu_organic].
- **Pencil-lead sawdust toothpicks protruding from trunk:** Immediately inspect for Asian ambrosia beetle + *Fusarium*; eliminate nearby deadwood or firewood piles around orchards[^kysu_organic].

## References

[^kysu_garden]: Kentucky State University / PawPaw Foundation: *Pawpaws in the Garden*, https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
[^kysu_organic]: Kentucky State University Extension: *Organic Pawpaw Production* (2019), https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
[^purdue_pawpaw]: Purdue University Extension HO-220: *Growing Pawpaws*, https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
[^cornell_pawpaw]: Cornell Small Farms / NCAT: *Pawpaw – A "Tropical" Fruit for Temperate Climates*, https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
