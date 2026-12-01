# Unrestricted pop-stacked enumeration, exact leading asymptotics, and all poles

**Independently checked answer**

## Original problem

For p_n the number of pop-stacked permutations of length n summed over all run counts, determine the exact leading asymptotic p_n ~ C alpha^n n!, with the predicted C≈0.695688 and alpha≈0.898118. Resolve the related claimed EGF simple dominant pole and infinite-singularity/non-D-finite prediction if possible; obtain the all-run EGF also specifically requested before §2. The one original problem here is unrestricted enumeration/asymptotic; companion properties count in this same record.

Use the image-by-one-Pop permutations, not permutations sorted by a fixed number of passes. n→∞ unrestricted. Exponentially smaller errors require excluding other poles on the dominant circle. Input coefficients are ordinary p_n and EGF p_n/n!.

[Claesson–Guðmundsson–Pantone, Counting pop-stacked permutations in polynomial time, §3.3 p.11, arXiv 1908.08910; also Asinowski–Banderier–Hackl DMTCS 22:2 §2.4 p.18 and §5 p.37. OEIS A307030.](https://akc.is/papers/033-Counting-pop-stacked-permutations-in-polynomial-time.pdf#page=11)

## Result

All lengths and unrestricted run count for pop-stacked permutations. We prove the leading conjecture of [Claesson–Guðmundsson–Pantone §3.3](https://akc.is/papers/033-Counting-pop-stacked-permutations-in-polynomial-time.pdf#page=11), repeated in [Asinowski–Banderier–Hackl §2.4](https://dmtcs.episciences.org/7411/pdf#page=18), with explicit constants and exponential error. Additionally every finite EGF singularity is a simple pole, there are infinitely many positive poles, and the EGF and OGF are non-D-finite. The literal pop-stacked object is the image of one pass; the number of permutations sorted by a fixed number of passes is a different enumeration.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
