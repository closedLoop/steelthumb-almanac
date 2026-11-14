---
type: Procedure
title: Harvest popcorn and assess drying
description: Maturity, ear drying, test-popping and shelling with explicit food-storage limits.
status: draft
sources:
- id: isu-popcorn
  title: Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting
    Popcorn in the Home Garden (reviewed July 2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: Iowa harvests with hard kernels and fully dry husks and shank, allowing field drying as
      long as possible.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Harvest, first paragraph
  - id: dry-ears
    kind: recommendation
    statement: After harvest, remove husks and hang ears in mesh bags in a warm, dry, ventilated place
      protected from rodents.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Harvest, second paragraph
  - id: test-response
    kind: recommendation
    statement: During drying, test-pop a few kernels once or twice weekly; chewy or jagged results indicate
      further drying in the Iowa guide.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Harvest, second and third paragraphs
    quantity:
      property: popping_test_frequency
      unit: test/week
      min: 1
      max: 2
      basis: Small quality sample while drying; not a food-safety assay.
  - id: shell
    kind: recommendation
    statement: Rub kernels from the cob with a heavy-gloved hand when the test kernels pop well.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Harvest, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/popcorn.md
---

# Harvest popcorn and assess drying

Use the labeled popcorn crop and retain its identity through harvest. Have mesh bags, a dry ventilated drying place and a heavy glove. The [sweet-corn ear-detachment action](harvest-sweet-corn.md#pick) provides a physical picking method as an editorial transfer; its milk-stage maturity cue does not apply here.

<a id="maturity"></a>
Iowa harvests with hard kernels and fully dry husks and shank, allowing field drying as long as possible.[^isu-popcorn]

<a id="dry-ears"></a>
After harvest, remove husks and hang ears in mesh bags in a warm, dry, ventilated place protected from rodents.[^isu-popcorn]

<a id="test-response"></a>
During drying, test-pop a few kernels once or twice weekly; chewy or jagged results indicate further drying in the Iowa guide.[^isu-popcorn]

<a id="shell"></a>
Rub kernels from the cob with a heavy-gloved hand when the test kernels pop well.[^isu-popcorn]

Record harvest date, drying conditions and the proportion and texture of kernels that pop in each sample. Keep comparable samples and test conditions when judging change. If poor popping persists, review crop identity, pollen exposure, maturity and drying history rather than assuming all failures need more drying. The [source notes](../sources/popcorn-research.md) retain measurement gaps.

Popping performance is a quality observation, not a test for mold, contaminants or safe storage. This draft does not prescribe numerical storage moisture, shelf life, moisture-meter calibration or rehydration. Those decisions need separately inspected food-storage guidance; do not use a good popping sample to certify a suspect lot. No harvested crop or outcome is being reported here. [Crop hub](../crops/popcorn.md).


[^isu-popcorn]: [Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting Popcorn in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden).
