# The rationals times a compact space can fail open-compact attainability

[Research question card](../../../problems/open-systems/the-rationals-times-a-compact-space-can-fail-open-compact-attainability-c45e3525-dde.md)

## Original problem

For every separable metrizable space X (in particular, X = Q with its usual topology) and every compact space Y, is X × Y open-compact attainable; that is, for every open set W ⊆ X × Y and every z ∈ cl_{X × Y}(W), does there exist a compact set K ⊆ X × Y such that z ∈ K ∩ cl_{X × Y}(K ∩ W)?

[Problem 3.11](https://arxiv.org/abs/2510.21642)

## Result

[Gabriyelyan and Reznichenko, arXiv:2510.21642v1, Definition 1.4 and Problem 3.11](https://arxiv.org/pdf/2510.21642v1#page=16) ask whether the product of any separable metrizable space $X$ and compact space $Y$ is open-compact attainable. In this property, every open $W\subset X\times Y$ and every $z\in\overline W\setminus W$ must admit a compact $K\subset X\times Y$ with $z\in K\cap\overline{K\cap W}$.

## Proof and verification

**Scope.** Gabriyelyan–Reznichenko Problem 3.11 的否定答案，其中第一因子正是 \(\mathbb Q\)。对任意可度量 \(X\)，同一个紧 Hausdorff 空间 \(Y=\beta\mathbb N\) 还给出充要判据：\(X\times Y\) 是 open-compact attainable 当且仅当 \(X\) 局部紧。

## 1. Exact question

[Gabriyelyan and Reznichenko, arXiv:2510.21642v1, Definition 1.4 and Problem 3.11](https://arxiv.org/pdf/2510.21642v1#page=16) ask whether the product of any separable metrizable space \(X\) and compact space \(Y\) is open-compact attainable. In this property, every open \(W\subset X\times Y\) and every \(z\in\overline W\setminus W\) must admit a compact \(K\subset X\times Y\) with \(z\in K\cap\overline{K\cap W}\).

## 2. A common compact factor and a boundary point

Let \(D=\mathbb N_{\ge1}\times\mathbb N_{\ge1}\) be discrete and \(Y=\beta D\), the compact Hausdorff space of ultrafilters on \(D\). For \(A\subset D\) let \(\widehat A=\{u:A\in u\}\), a clopen set. These sets form a base and every principal point \((n,m)\in D\) is itself clopen. A subset \(A\) of \(D\) is row-finite if its intersection with each \(\{n\}\times\mathbb N_{\ge1}\) is finite. Fix an ultrafilter \(p\) containing every complement of a row-finite set as well as the tails

$$
D_{\ge N}=\{(n,m):n\ge N,\ m\ge1\},\qquad N\ge1.
$$

These requirements have the finite intersection property. A finite union of row-finite sets is row-finite, a finite intersection of tails is another tail, and every row of that tail still has infinitely many eligible indices. Thus the ultrafilter lemma supplies \(p\). In particular, \(p\) is not principal.

Suppose \(x\in X\) and there are nonempty open sets \(U_{n,m}\subset X\) with the following properties.

1. Every neighborhood of \(x\) contains all \(U_{n,m}\) for all sufficiently large \(n\), uniformly in \(m\).
2. Every compact subset \(C\subset X\) meets only finitely many \(U_{n,m}\) in each fixed row \(n\).

Define

$$
W=\bigcup_{n,m\ge1}U_{n,m}\times\{(n,m)\},\qquad z=(x,p).
$$

This \(W\) is open and \(z\notin W\). For a basic neighborhood \(V\times\widehat A\) of \(z\) with \(A\in p\), choose a tail for which every \(U_{n,m}\) lies in \(V\). The set \(A\cap D_{\ge N}\in p\) is nonempty. Each index in that intersection furnishes a point of \(W\cap(V\times\widehat A)\), proving \(z\in\overline W\).

For any compact \(K\subset X\times Y\), its first projection \(C\) is compact. By property 2 the set \(S=\{(n,m):U_{n,m}\cap C\ne\varnothing\}\) is row-finite. All second coordinates of \(K\cap W\) lie in \(S\) as principal points. The open neighborhood \(X\times\widehat{D\setminus S}\) of \(z\) therefore misses \(K\cap W\). This eliminates every compact \(K\), including each one containing \(z\).

## 3. The specified rational first factor

Take \(X=\mathbb Q\), \(x=0\), and set \(r_n=\sqrt2\,2^{-n}\) and

$$
U_{n,m}=(r_n-2^{-n-m-2},\,r_n+2^{-n-m-2})\cap\mathbb Q.
$$

These sets are nonempty, open, and all lie in \((0,2^{1-n})\), so property 1 holds. A nonempty compact \(C\subset\mathbb Q\) is compact and closed in \(\mathbb R\) and misses \(r_n\) because \(r_n\) is irrational. Its positive distance from \(r_n\) implies property 2. Since the countably infinite \(D\) is discrete, \(Y=\beta D\) is homeomorphic to \(\beta\mathbb N\). This gives the negative answer with the explicit first factor named by the question.

## 4. Local compactness is the exact condition for metrizable factors

If \(X\) is locally compact and \(Y\) is any compact space in the given Hausdorff convention, let \((x,y)\in\overline W\) and choose a compact neighborhood \(C\) of \(x\). Then \(K=C\times Y\) is compact. Each neighborhood of \((x,y)\) intersects \(W\) even after restriction to \((\operatorname{int} C)\times Y\), so \((x,y)\in K\cap\overline{K\cap W}\).

Conversely, suppose a metrizable \(X\) has a point \(x\) without a compact neighborhood, and fix a compatible metric \(d\). For each \(n\ge1\), the closed ball of radius \(2^{-n-1}\) about \(x\) is noncompact. It contains a sequence \(a_{n,m}\), \(m\ge1\), with no convergent subsequence in that ball and hence none in \(X\), since the ball is closed. Use

$$
U_{n,m}=B_d(a_{n,m},2^{-n-m-1}).
$$

These open sets lie in \(B_d(x,2^{-n})\). If a compact \(C\subset X\) met infinitely many in a row, choose increasing \(m_j\) and \(b_j\in C\cap U_{n,m_j}\). Some subsequence of \(b_j\) converges in \(C\) and the corresponding \(a_{n,m_j}\) have the same limit because their distance to \(b_j\) tends to zero. This contradiction proves property 2. Section 2 now gives the failure for the same fixed \(Y=\beta D\) at a point above \(x\).

## Prior comparison

The original Examples 3.8 and 3.10 use a nonmetrizable Fréchet–Urysohn fan as one factor. The original paper cites Michael's [A quintuple quotient quest, Example 10.5](https://doi.org/10.1016/0016-660X(72)90040-2) for failure of the stronger \(k'\) property with a separable metrizable and a compact factor. Failure of \(k'\) alone does not imply the obstruction for an **open** \(W\); the source's Remark 2.5 and Proposition 2.6 distinguish the properties. The old example's full text returned access errors in the check, so its exact witness was not independently compared. The present proof supplies the open witness, the rational factor, and the fixed-compact-factor characterization explicitly. The authors' later [Spaces with open countable tightness](https://doi.org/10.1007/s40879-026-00900-w) concerns a different criterion and its checked statements do not supply this product classification. No direct later answer was located in the exact-topic search.
