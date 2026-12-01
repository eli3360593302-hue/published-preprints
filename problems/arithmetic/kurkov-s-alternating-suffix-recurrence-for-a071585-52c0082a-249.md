# Kurkov's alternating suffix recurrence for A071585

**Independently checked answer**

## Original problem

Write D(n)=floor(n/2^{v2(n)+1}) for n>=1 and k_j=D^{j+1}(n) until the first k_m=0 (so k_0 corresponds to the question's k). Establish for every n>=1 the original conjecture a(n)=a(floor(n/2))+sum_{j=0}^{m}(-1)^j a(k_j), a(0)=1, where a is OEIS A071585, not the unpermuted A007306.

All n>=1; include the first zero and empty remainder digit blocks, allow powers of two (m=0). The accepted exact sequence values may be fixed by the Yurramendi recursion in the question/OEIS.

[https://mathoverflow.net/questions/432143/recurrence-for-permutation-of-a007306-denominators-of-farey-tree-fractions](https://mathoverflow.net/questions/432143/recurrence-for-permutation-of-a007306-denominators-of-farey-tree-fractions)

## Result

The [Sela Fried proof for A007306](https://oeis.org/A007306/a007306.pdf) concerns the successor and remainder recurrence of the unpermuted sequence. The public input here is the different recurrence (2) for A071585. The replay checks (1) and the original alternating sum against the top-bit row recurrence given by Yurramendi.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
