# Boege Question 5.41 has answer yes with exactly one consequent

**Independently checked answer**

## Original problem

Is there a polynomial-time reduction of ETR to Gaussian realizability GR in which the number of negated elementary Gaussian CI statements in every output formula is universally bounded?

Regular real Gaussian witness, equivalently positive definite covariance. GR accepts conjunctions of positive and negative elementary CI, polynomial many variables and constraints, conditioning sizes as in general source definition. No extra coefficient predicates or Gaussian degeneracy.

[Tobias Boege dissertation DOI 10.25673/86275, §5.6 Question 5.41 printed p.104; also §7.3 printed p.128.](https://taboege.de/research/dissert.pdf#page=116)

## Result

all ETR inputs under a polynomial-time many-one reduction to real positive-definite Gaussian realizability, with exactly one negated elementary CI in every output. Equivalently, single-consequent Gaussian CI implication validity is co-$\exists\mathbb R$-complete. Question 5.41 imposes no conditioning-set cap. The construction increases any input cap by at most one, so its composition with the source yields cap four.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
