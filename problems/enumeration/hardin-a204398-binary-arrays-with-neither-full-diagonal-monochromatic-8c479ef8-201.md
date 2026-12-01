# Hardin A204398: binary arrays with neither full diagonal monochromatic

**Independently checked answer**

## Original problem

Establish or disprove every native signed recurrence at its exact starting index, and answer Barker's width-three empirical GF. The four empirical fragments are one original family.

For each n>=1 and widths 3,4,5,6, first-appearance normalized labels 0,1, every local 3×3 forbids both monochromatic long diagonals.

[A204398 columns 1–4; empirical signatures A204391/A204392/A204393/A204394 and Barker GF A204391](https://oeis.org/A204398)

## Result

**Theorem.** The four native signed recurrence vectors are correct. Their orders and sharp starts (among equations involving available positive indices) are respectively (4,5), (19,20), (36,38), (55,57). These orders are minimal among eventual constant-coefficient recurrences over the rationals. Barker's width-three GF is exactly

$$
\frac{8x(18-9x-36x^2+16x^3)}{(1-5x+2x^2)(1-2x^2)}.
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
