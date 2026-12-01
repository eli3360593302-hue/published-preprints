# A reversal of A-optimality under dualisation and singleton padding

**Independently checked answer**

## Original problem

Let E be any of the Bailey–Cameron A-optimal block designs with b treatments, block size 2, and u blocks, where u is either b-1 or b, and suppose u>=9. Let d be the dual of E, so d is a connected two-replicate subdesign on u treatments in b blocks; write kmax(d) for its largest block size and let k0(d)=kmax(d)+1 if d has constant block size, and k0(d)=kmax(d) otherwise. For every integer k>=k0(d), form the connected full design d0 by retaining d in b blocks of size k and filling its bk-2u remaining plots with w=bk-2u distinct singly replicated treatments. Under the fixed-effects additive block model with uncorrelated observations of common variance, does d0 minimize the average variance of the BLUEs of all pairwise treatment contrasts among all binary connected full designs in D0(u,b,k), the class of designs with these b,k,u,w replication specifications? In the subcase u=b-1, does it therefore minimize this criterion over all connected designs in D0(u,b,k)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Appendix 1, More on A-efficient designs; quote: "very likely"](https://arxiv.org/abs/2603.22712)

## Result

The proposed transfer of A-optimality fails for $u=b=13,k=12$ among binary designs, with $w=130$ singly replicated and $u=13$ doubly replicated treatments. The $u=b-1$ branch does hold over every connected design of the prescribed replication counts and block size, for every admitted $k$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
