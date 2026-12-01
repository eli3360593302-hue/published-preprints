# A single return path detects the first failure of delayed scalar feedback

**Independently checked answer**

## Original problem

For all gains α≥0, bounded-return endpoints −1<vmin<0<vmax, every N and equal positive initial states, determine whether positivity through N on the single path v*(0)=vmax, v*(k)=vmin for k≥1 is equivalent to positivity through N on every admissible finite path.

Same scalar delayed equation Eq. (1), exact deterministic bounds, including α>α+, no claim of pointwise smallest wealth (source Fig.2 already rules that out).

[§VI p.7 first further-research paragraph, if X(v*,k)>0 for all k≤N then X(v,k)>0 for all k≤N and v∈V^N; §V Lemma 5.1 and A(N)](https://arxiv.org/pdf/1901.02480v2#page=7)

## Result

[Hsieh, Barmish and Gubner, arXiv:1901.02480v2, §VI p. 7](https://arxiv.org/pdf/1901.02480v2#page=7), report numerical evidence that positivity through a given finite horizon for their distinguished path $v^*$ entails positivity for all admissible paths through that horizon. Their model is
$$
X_{k+1}=X_k+\alpha(1+v_{k-1})v_k X_{k-1},\qquad
X_0=X_1>0,\quad -a\le v_k\le b,\quad 0<a<1,\quad b>0,\quad \alpha\ge0.
$$
The path $v^*$ starts at $v_0^*=b$ and then uses $v_k^*=-a$ for $k\ge1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
