# A three-open locale whose preorder cannot be recovered from its cones

**Independently checked answer**

## Original problem

Does there exist a locale X and a preorder \Leq on its frame \Opens X such that, for every family (U_i,V_i)_{i\in I} of opens with U_i\Leq V_i, one has \bigvee_{i\in I}U_i\Leq\bigvee_{i\in I}V_i, but \Leq is not recovered from its cones? Here define \Up U=\bigvee\{V\in\Opens X:U\Leq V\} and \Down U=\bigvee\{W\in\Opens X:W\Leq U\}; recovery means that for all U,V\in\Opens X, U\Leq V if and only if U\sqleq\Down V and V\sqleq\Up U, where \sqleq is the frame order on \Opens X.

[van der Schaaf, arXiv v2, §11, Remark 11.12](https://arxiv.org/html/2605.04038v2#S11)

## Result

On the three-element frame $0<b<1$ of opens of the Sierpiński space, let $R$ contain the diagonal and every pair $(u,1)$. The relation is a preorder and is closed under coordinatewise joins of pairs. The upper cone is constantly $1$, and the lower cone is the identity, where each cone is the join of all opens related in its direction. The Egli–Milner reconstruction contains $(0,b)$, which is absent from $R$. Three opens are minimal for this failure.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
