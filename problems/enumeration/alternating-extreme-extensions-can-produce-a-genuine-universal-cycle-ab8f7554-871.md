# Alternating extreme extensions can produce a genuine universal cycle

**Independently checked answer**

## Original problem

Determine whether globally alternating smallest and largest available extensions can ever produce a genuine universal cycle, with their ordinary full word family as the first test.

Global extension parity, not previous symbol; choose min or max only among extensions with unseen new length-n window. Use an ordinary k-letter de Bruijn cycle at width n≥2 with k≥2. Including a source-style largest constant seed guards against a trivial degenerate existence.

[§3 second paragraph, accepted physical p10 printed p319, preprint physical p15 lines 899–904](https://pure.strath.ac.uk/ws/portalfiles/portal/238888168/Kitaev-Qiu-DAM-2024-On-a-family-of-universal-cycles-for-multi-dimensional-permutations.pdf#page=10)

## Result

**Answer.** At window length three on the binary alphabet, use the largest constant seed $11$, and alternate minimum, maximum, minimum, maximum, and so on. The appended bits are $01000111$. The resulting linear word is $1101000111$, and removing its final two bits gives the universal cycle $11010001$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
