# Continuous geodesic covariances on every finite linear network

**Independently checked answer**

## Original problem

Let L be any connected finite union of positive-length line segments in Euclidean space, with distinct segments meeting only at common endpoints. Let d_G(u,v) be the length of a shortest path in L, and let d_R(u,v) be effective resistance when each segment has resistance equal to its length (subdivide segments at u and v when needed). Every nonconstant completely monotone f gives a valid covariance f(d_R(u,v)) on such L; f(d_G(u,v)) is guaranteed valid when L is a finite 1-sum of trees and loops, meaning the pieces meet successively at single points, while on a network with three distinct paths between two points exp(-d_G(u,v)/phi) fails to be a covariance for some phi>0. For every such finite connected L, can one construct a nonconstant, positive-variance family of functions c_L for which c_L(d_G(u,v)) supplies Gaussian covariance functions for log Gaussian, interrupted, and permanental Cox processes, and prove that sum_{i,j=1}^n a_i a_j c_L(d_G(u_i,u_j)) >= 0 for every integer n>=1, all u_1,...,u_n in L, and all real a_1,...,a_n?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 7.2, The choice of metric for isotropic covariance and pair correlation functions; quote: "Could we obtain the same flexibility with a different covariance function in the geodesic metric? How do we prove that it will actually be a valid covariance function?"](https://arxiv.org/abs/2212.08402)

## Result

Every nonempty connected finite linear network in the original sense admits an explicit family of continuous nonnegative, nonconstant, compactly supported strictly positive definite covariance functions using its actual shortest-path distance. The support can be any $b\in(0,\ell_*/2]$, where $\ell_*$ is the shortest constituent edge length. Variance $\sigma^2>0$ is arbitrary. Continuous-path Gaussian fields with these covariances supply the three Cox constructions of the source.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
