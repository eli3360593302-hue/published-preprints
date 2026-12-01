# The image of promotion permutations for rectangular fluctuating tableaux

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/the-image-of-promotion-permutations-for-rectangular-fluctuating-tableaux-9d1e96b5-00b.md)

**Independently checked answer**

## Original problem

Give an intrinsic characterization of tuples of promotion permutations that occur for rectangular fluctuating tableaux with arbitrary number of rows and arbitrary type. In particular the condition should decide membership for each specified type from its tuple and type, and recover a representative when valid.

Original generalized partitions start at zero and end at a common integer on all rows, including negative values; type entries are signed skew-column sizes, allowing zeros and mixed magnitudes. Permutations are on the expanded number of unit steps. Use the source ordinary promotion and oscillization, not a substitute partial action.

[Gaetz–Pechenik–Pfannerer–Striker–Swanson, Combinatorial Theory 4(2), 2024, #15, Remark 6.15 p.40 (PDF p.41); arXiv:2306.12506 §6; Definitions 2.1,2.2,2.16,3.1,3.6,6.1; Lemma 6.10, Theorems 6.7/6.12.](https://escholarship.org/content/qt1jb964jk/qt1jb964jk.pdf#page=41)

## Result

[Gaetz–Pechenik–Pfannerer–Striker–Swanson, Combinatorial Theory 4(2), #15, Remark 6.15](https://escholarship.org/content/qt1jb964jk/qt1jb964jk.pdf#page=41). The result characterizes the image for every number of rows and every signed type, including mixed signs, removal or addition of several cells in one step, negative final widths, and zero steps. The tuple-only question with no specified type is recovered by running the same intrinsic condition on the compatible unit-sign choices. The ordinary standard subtype is already covered by #27298 v4672/a3912, which in particular gives the ordinary characterization asked in [Pfannerer–Swanson Problem 2.17](https://arxiv.org/pdf/2510.07744#page=7).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
