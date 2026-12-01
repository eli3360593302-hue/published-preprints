# 23088 — Both even positive-stratum integrals can vary with identical screen data

**Independently checked answer**

## Original problem

Let X and Y be compact smooth 5-manifolds with contact forms β_X and β_Y and boundary-generic Reeb fields v_X and v_Y, with v_Y traversing. Let Ψ:X→int(Y) be a smooth contact embedding with β_X=Ψ^*β_Y, and assume Ψ(X) is semi-transparent for the (-v_Y)-flow. Write ∂_1^+M(v) for the inward-or-tangent boundary locus of a boundary-generic field v, and recursively let ∂_{j+1}^+M(v) be the locus in ∂_{j+1}M(v) where v points inward of ∂_j^+M(v). For each j, let 𝒴_j^+⊂∂_1^+Y(v_Y) be the image of Ψ(∂_j^+X(v_X)) under projection along (-v_Y)-trajectories, and suppose the boundary data consist of these Π_Y-images together with β_Y|_{∂_1^+Y(v_Y)}. This data determines κ_1^+(β_X)=-∫_{𝒴_1^+}(dβ_Y)^2=κ_2(β_X) and κ_3^+(β_X)=-∫_{𝒴_3^+}dβ_Y=κ_4(β_X). Does it also determine κ_2^+(β_X)=∫_{∂_2^+X(v_X)}β_X∧dβ_X and κ_4^+(β_X)=∫_{∂_4^+X(v_X)}β_X?

[Section 7, Example 7.3](https://arxiv.org/abs/2309.14604v7)

## Result

A second compact boundary-generic domain has a nonempty fifth stratum. In $(z,a,b,c,e)$ with contact pairs $(a,b),(c,e)$, consider

$$
P=z^6+z^5+az^3+bz^2+cz+e+a^2+b^2+c^2+e^2.
$$

The origin is a simple common zero of the first five vertical jets: the five differentials are $de,dc,2\,db,6\,da,120\,dz$. Add $\sum_{k=0}^5 r_kz^k$ with small real parameters to obtain $P_r$. The common zero persists by the implicit function theorem. For every $1\le j\le6$, the total map to the first $j$ vertical jets is a submersion using $r_0,\ldots,r_{j-1}$, whose jet matrix is triangular with diagonal $0!,1!,\ldots,(j-1)!$. Parametric transversality gives arbitrarily small $r$ for which all six jet maps of the five spatial variables are regular at zero. The sixth common zero set is empty by dimension. The recursive strata are therefore boundary generic.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
