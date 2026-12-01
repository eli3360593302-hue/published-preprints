# Deciding admissibility of inflection sets at all permutation sizes

**Independently checked answer**

## Original problem

For arbitrary finite I of index pairs, determine whether some permutation in some finite Sym_n has exactly I as its inflection set, and whether infinitely many n do. Prefer the entire integer set of ambient witness lengths.

Actual integer values [n], Definition 1.3 strict opposite sign at marked endpoints and only zeros between, exact set of all inflections; n ranges over all finite sizes and I is fixed. Do not infer global status from finite n enumeration alone.

[Abstract, §1 explicit which sets question, and §3 Definition 3.1. §5 and Corollary 5.15 treat only singleton I.](https://arxiv.org/html/2610.38237v1#S3)

## Result

For every finite set $I$ of proposed inflection pairs, the complete set of lengths

$$
\mathcal S_I=\{n\ge4:\exists\,\pi\in\mathsf{Sym}_n,\ \mathcal I(\pi)=I\}
$$

has an effectively computable eventually periodic description. Sections 1–3 give a finite linear-integer characterization of this spectrum whose number of variables depends on the largest index in $I$, independently of $n$. Section 4 describes how to decide the original three cases and output the whole spectrum. For the empty set $\mathcal S_I=\{n\ge4\}$. Permutations of length less than four, if the definition is extended to them, add only the corresponding empty-set witnesses.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
