# A pre-regular real mixed lattice vector space whose specific cone fails quasi-regularity

[Research question card](../../../problems/open-systems/a-pre-regular-real-mixed-lattice-vector-space-whose-specific-cone-fails-quasi-regularity-5e72a14d-951.md)

## Original problem

Is there a pre-regular real mixed lattice vector space that is not quasi-regular?

Two compatible partial orders ≤,≼ and all mixed envelopes; pre-regular x≼y⇒x≤y. Quasi-regular specific cone {x:0≼x} is closed under both inherited mixed envelopes.

[Jani Jokela thesis Mixed Lattice Structures, Conclusions Q1 p.38; original paper Remark2.24 DOI 10.1007/s11117-020-00794-2](https://trepo.tuni.fi/bitstream/10024/155949/2/978-952-03-3407-9.pdf)

## Result

The proof of z_1>=b z_2 is obtained by swapping the coordinates and a,b. Hence every mixed lower envelope of two vectors in C stays in C. Upper envelopes do also because C is a cone and x+P(y-x) is their formula. This gives the two-dimensional obstruction with the exact extra hypotheses stated, even though such a minimality assertion is unnecessary to answer the original existential question.

## Proof and verification

Jani Jokela, *Generalized absolute values, ideals and homomorphisms in mixed lattice groups*, [Positivity, Remark 2.24](https://link.springer.com/article/10.1007/s11117-020-00794-2), and *Mixed Lattice Structures*, [Conclusions, Question 1, printed p.38](https://trepo.tuni.fi/bitstream/10024/155949/2/978-952-03-3407-9.pdf#page=40).

The answer is yes, even with the ordinary coordinate order on R^3 and a closed, generating, polyhedral specific cone. For a mixed upper envelope use the least z in the initial order subject to z being specifically above x and initially above y. For the mixed lower envelope use the dual inequalities with the same assignment of x and y.

Let K=R^3_+ be the cone of the initial order and take the specific cone

    C = {u in K : u_1 >= u_2 and u_1 >= u_3}.

Both are pointed convex cones. C has nonempty interior (for instance (2,1,1)) and hence generates R^3. Because C is contained in K, the two orders are pre-regular.

For any d in R^3 put P(d)=(max(0,d_1,d_2,d_3), max(0,d_2), max(0,d_3)). It belongs to C and coordinatewise dominates d. Any u in C dominating d has u_2>=max(0,d_2) and u_3>=max(0,d_3). Its first coordinate dominates those two coordinates and d_1, hence it dominates P(d) coordinatewise. Thus P(d) is the least element of C coordinatewise above d. By translation the two mixed envelopes exist for all x,y:

    upper(x,y) = x+P(y-x),
    lower(x,y) = x-P(x-y).

The second follows either by negation or by checking that z=x-u, u in C, satisfies z<=y exactly when u>=x-y. This verifies the defining operations on the whole real vector space.

For x=(1,1,1) and y=(1,0,1) both vectors are in C, but lower(x,y)=(0,0,1) is not in C. Thus the specific positive cone is not closed under the inherited mixed lower envelope, violating quasi-regularity (the original Theorem 2.8 and Definition 2.9). This is not obtained by viewing the earlier discrete Z² example as a real cone.

## The dimension in the closed solid coordinate-order class

Three is minimal within this coordinate-order class with a closed solid specific cone. Dimension one is immediate since the only such specific cone contained in the nonnegative ray is the ray. In dimension two any closed solid convex cone C within the first quadrant consists of the vectors in that quadrant such that u_2>=a u_1 and u_1>=b u_2, for a,b>=0 with ab<=1. These are the slopes of the two extreme rays, with coefficient zero allowed when the cone meets an axis. Its least coordinate majorant is

    P(d)_1 = max(0,d_1,b d_2),
    P(d)_2 = max(0,d_2,a d_1).

Indeed each coordinate is forced by membership and domination, and aP(d)_1<=P(d)_2 and bP(d)_2<=P(d)_1 by ab<=1.

For x,y in C let d=x-y and z=x-P(d). Then z>=0 coordinatewise because x itself is a coordinate majorant in C of d. To check z_2>=a z_1, if P(d)_2 is 0 or a d_1 then P(d)_2<=aP(d)_1. Otherwise P(d)_2=d_2, and

    z_2-a z_1 = y_2-a y_1 + a(P(d)_1-d_1) >=0.

The proof of z_1>=b z_2 is obtained by swapping the coordinates and a,b. Hence every mixed lower envelope of two vectors in C stays in C. Upper envelopes do also because C is a cone and x+P(y-x) is their formula. This gives the two-dimensional obstruction with the exact extra hypotheses stated, even though such a minimality assertion is unnecessary to answer the original existential question.

## Nearest public results

The original Example 2.23 gives a pre-regular, non-quasi-regular discrete group, followed by the real-vector-space question. The quasi-regular but non-generating examples at the end of its Section 2 do not have this failure. Jokela, [Positivity 30 (2026), Art.39, Definition 3.14 and Example 3.15](https://link.springer.com/article/10.1007/s11117-026-01196-6) uses real cones to separate pre-normality from normality, and hence concerns a different part of the implication chain. [Mixed lattice structures and cone projections](https://link.springer.com/article/10.1007/s11590-023-02075-9) supplies related projection theory, not this witness or a closure condition that would imply the answer by itself. Author publication lists, exact-phrase and GitHub/Lean searches did not locate a same-scope answer.
