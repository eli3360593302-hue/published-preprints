# A252844: exact signed recurrences for both triple-cardinality strips

**Independently checked answer**

## Original problem

Prove both signed recurrence lists with original indices and find least eventual orders and sharp starts.

Native board (n+2)x(k+2), n,k≥1, colors0..3 under row-major first use. H and NW-SE diagonal triples have 1 or2 distinct colors; V and anti have 2 or3.

[A252844 both %F groups and exact attachments A252841 (width3) and A252845 (height3).](https://oeis.org/A252844)

## Result

All subsequent residuals vanish because the full state vectors have reached zero. The Hankel residues use modulus 1000000007 and begin at positive m=e for each axis. The nonzero last lag makes every further Hankel shift invertible. Thus infinitely many nonsingular Hankel matrices of that size exclude an eventual recurrence of smaller order. Tiny direct canonical enumeration of 3 by 3 gives 1305 and the corresponding F_2=162, F_4=30348. The checker also agrees with every displayed companion term.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
