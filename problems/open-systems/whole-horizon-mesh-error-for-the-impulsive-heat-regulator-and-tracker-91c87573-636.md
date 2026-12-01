# Whole-horizon mesh error for the impulsive heat regulator and tracker

[Read the full proof](../../proof-notes/2026-12-01/open-systems/whole-horizon-mesh-error-for-the-impulsive-heat-regulator-and-tracker-91c87573-636.md)

**Independently checked answer**

## Original problem

Derive quantitative optimal-state and control errors for the genuinely time-impulsive and genuinely held approximations to the original internally controlled heat tracking on the infinite horizon; identify the associated infinite-horizon regulator value and feedback errors where applicable.

Bounded smooth domain, Dirichlet heat flow with positive spectral gap, original localized bounded control port and L2 volume and control costs, prescribed arbitrary L2 initial state. Infinite-horizon prescribed tracking reference must have finite energy for the unrenormalized objective. Same start-after-one-cell impulse grid and reconstruction as the source; physical state evolution exactly retained.

[Trélat–Wang–Zhang 15M1040670 §1.4 Impulse Riccati theory, pp.2795–2796; arXiv:1509.05932v1 p.9. The explicit following step asks state and control approximation error, with adjacent sampled-data statement as a second branch of the same mesh comparison.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=10)

## Result

On the full time half-line, the original heat tracking objective with a bounded interior actuator and arbitrary initial energy state has finite cost exactly for square-integrable tracking references. For those references, the original reconstruction of the optimal impulse control has an $O(h^{1/2})$ $L^2$ error from the omitted initial cell and an $O(h)$ error elsewhere. The actual impulsive state has $O(h)$ error in both $L^2_t L^2_x$ and $L^\infty_tL^2_x$, and the optimal value has $O(h)$ error. The actual held optimum has $O(h)$ control error and $O(h^2)$ volume state and value errors. The displayed global orders are sharp in the full-actuator scalar Dirichlet mode. For the autonomous regulator ($y_d=0$) the impulsive Riccati operator and the optimal gain per unit mesh length have sharp $O(h)$ operator error.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
