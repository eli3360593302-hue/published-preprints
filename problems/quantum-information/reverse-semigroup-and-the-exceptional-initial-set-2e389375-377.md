# Reverse semigroup and the exceptional initial set

**Result with limited scope**

## Original problem

Fix an integer n >= 1 and work in R^n with the Euclidean inner product <.,.> and closed unit ball B. Let F : R^n => R^n be a set-valued map which is usco, i.e. upper semicontinuous with nonempty compact values, the values being NOT assumed convex, and which is monotone, i.e. <y1 - y2, x1 - x2> >= 0 for all x1, x2 in R^n and all y1 in F(x1), y2 in F(x2). By a solution of the autonomous differential inclusion x'(t) in F(x(t)) with initial condition x(0) = x0 is meant a local one: a number T > 0 together with an absolutely continuous function x : [0,T] -> R^n such that x(0) = x0 and x'(t) in F(x(t)) for almost every t in [0,T]; for eps > 0, an eps-solution is the same object with the inclusion relaxed to x'(t) in F(x(t)) + eps*B for almost every t in [0,T]. Question: for every such F and every initial point x0 in R^n, does an exact solution in the above sense exist? No hypothesis beyond monotonicity and the usco property may be used; in particular F must NOT be assumed cyclically monotone, i.e. one may not assume that for every m >= 1, every finite cycle z0, z1, ..., zm = z0 of points of R^n and every choice yi in F(zi) one has the sum over i = 0, ..., m-1 of <yi, z(i+1) - zi> is <= 0. Under that extra cyclical-monotonicity assumption existence of a solution is already known, and for general monotone usco F an eps-solution is already known to exist for every eps > 0; what is asked is precisely whether one can pass from the family of eps-solutions to an exact solution. Note that the classical existence theorem for upper semicontinuous right-hand sides does not apply, because the values of F are not assumed convex.

[Section 5](https://arxiv.org/abs/2511.06100)

## Result

For F off the plane x₁=0 equal to {sign(x₁)e₁}, and equal to {−e₁,e₁} on it, the map is upper semicontinuous and monotone. Each initial point on that plane has a constant convexified path which is not exact. Each of those points also has an exact path leaving in either normal direction. Hence the codimension-one bound for failure of **every convexified path being exact** is sharp, and this example gives no obstruction to existence of one exact path.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
