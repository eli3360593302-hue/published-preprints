# Exact Pop crossing times for skew-layered permutations with three increasing runs

**Result with limited scope**

## Original problem

For all skew-layered permutations of length N excluding identity and decreasing anti-identity, downward pop-stack sorting cost is N−1 if N is even. If N is odd, cost is N−2 exactly when the central physical position is the center of a maximal increasing or decreasing consecutive run of length at least three, and is N−1 otherwise.

All sizes, each positive composition of lengths of the increasing blocks in a skew sum with decreasing block-value ranges, apart from the two excluded endpoints. A fall is a maximal contiguous decreasing run. Each pass reverses all literal maximal descending runs. Cost is number of passes to first hit the identity.

[Asinowski–Banderier–Hackl, Flip-sort and combinatorial aspects of pop-stack sorting, DMTCS 22:2, §4.4 Conjecture 29, printed p.36; arXiv:2003.04912; MathDB 345813.](https://dmtcs.episciences.org/7411/pdf#page=36)

## Result

### Exact Pop crossing times for skew-layered permutations with three increasing runs

Every original input with exactly three maximal increasing runs of positive lengths a,b,c is settled. Its sorting cost is N−2 exactly if b is odd and a=c, and N−1 otherwise, where N=a+b+c. We give the exact first crossing time of each inversion, and in the weak-order flip picture locate every 3-letter descending reversal. The cases of two runs and of even inner lengths belong to the original article's §4.3. The odd middle length is paid here without any parity restriction on the outside lengths.

Evidence · Author result awaiting independent confirmation.

### Pop sorting for every centered odd skew-layered input

Every original legal skew-layered permutation of odd size N whose central physical position is the midpoint of a maximal ascending or descending run of length at least three has sorting cost exactly N−2, with any number of initial layers. The original identity and anti-identity exclusions are retained. The all-size exactly-three-run result v5002 remains independently true and its exact timetable is preserved there. The uncentered odd and even original inputs with arbitrarily many layers remain open here.

Evidence · Author result awaiting independent confirmation.

### Exact N−1 Pop time for two classes of uncentered skew-layered inputs and a partial critical path

Exact N−1 Pop time for two classes of uncentered skew-layered inputs and a partial critical path.

In addition to the original odd-centered branch in v5035 and the full three-layer branch in v5002, the exact original N−1 conclusion now holds for (A) an even N whose middle gap is the midpoint of a maximal ascent or fall of even length at least two; (B) a skew-layered input containing an original increasing block of length $b\ge2$ starting after a positions and followed by k positions, with $h=a+b\ge k\ge a$, $k\ge1$ and $2(k-a)\ge b-1$. In (B) the latter inequality may be omitted if a=0. Reflection and value-complement give the reflected class. All results allow arbitrarily ordered exterior subwords within the original skew-layered class. The all-increasing and all-decreasing endpoints are excluded as in the source. The general even and odd uncentered branches remain open.

Evidence · Author result awaiting independent confirmation.

### Remaining skew-layered Pop lower bound reduces to localization of triple middles

We prove a conditional return for every uncentered input in the original public conjecture. The condition is (L) below, about actual middles of true length-three reversals. This extends the full odd-centered v5035 and the partial N−1 results v5047 and v5002 through a single precisely stated structural obligation. It does not claim (L) or closure of the remaining original case.

Evidence · Author result awaiting independent confirmation.

### Reduction to prior displacement of a later triple's middle

With both sides nonempty, while y stands and before the first approach of either enemy, the half-shadows are two independent $H^A L^d$ sink setups, read toward y with colors swapped on the reflected half. In fact there has been no sink discharge before that first approach. The front cannot reach the last site before d passes, because all opposing bits ahead of it are the d native values, no two of which can lie in the same decreasing reversal. It does reach at row d, provided the center has stayed up to that row, by comparison with parallel adjacent swaps within the half. On the true right half with leftward motion the same argument is reflected and complemented. Thus the two possible first-arrival rows are j−1 and b−j. If they are unequal, at the earlier row one wrong and one entirely correct neighbor are present. A following nontrivial falling reversal has y away from any midpoint, because on the other immediate side the comparison is ascending. Therefore y moves at that very pass and cannot have been an undisplaced middle later. Equality of the two stagger distances is necessary. It says b is odd and y is exactly the native middle, with b≥3 (the singleton case was settled). In both original monotone types, an undisplaced later middle therefore satisfies (L). This proves (D) implies (L).

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
