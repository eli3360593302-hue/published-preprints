# Modular syndrome extraction with no increase in joint Lee weight on the data

**Independently checked answer**

## Original problem

Identify syndrome extraction circuits for modular CSS Lee-LDPC stabilizer checks which do not increase small Lee-weight errors at circuit level in the source's clock-and-shift model.

All modular dimensions q (including composite), arbitrary CSS Lee-LDPC codes with source row/column Lee bounds, e.g. local Weyl clock and shift faults cost their joint Lee weight in the physical data/ancilla registers. Classical readout shifts, when included, cost Lee magnitude. Keep the original checks and exact syndrome action. The source asks for extraction, not a decoding threshold, a coherent or loss fault model, or a fixed degree-two no-ancilla layer.

[Jain–Liu–Albert–Lucas arXiv:2610.04834v1 §9 L1541; modular clock-and-shift operators and joint Lee weight in §2, physical spread in §5, Lee-LDPC §7.1.](https://arxiv.org/html/2610.04834v1#S9)

## Result

Modular syndrome extraction with no increase in joint Lee weight on the data.

**Result.** For each $q\ge2$, including composite $q$, each modular CSS Lee-LDPC check list, and each integer fault budget $t\ge0$, there is a bounded modular Clifford extraction circuit whose faultless instrument is the original syndrome projective measurement. With circuit-local Weyl faults of total joint Lee weight at most $t$, it completes. If the data enters with a Weyl error $E$, its output relative to the intended conditional data state has reduced joint Lee weight

$$
|E_{\rm out}|_{\rm L,red}\ \le\ |E|_{\rm L,red} + B,
$$

where $B$ is the sum of the actual circuit fault Lee weights. The reduction is only over the original data stabilizers. Classical unit-outcome shifts can be included in $B$; their effect is on reported outcomes, except that a verification fault can determine whether a cat is used. The same circuits also give a syndrome-readout error estimate relative to the final data syndrome. This is a statement about the data error after extraction in the modular clock-and-shift model from §2.1. It covers arbitrary error amplitudes and locations in that local Weyl model under the total Lee budget, including two-site simultaneous Weyl faults at two-site gates with their joint Lee charge, preparations, readout and idles.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
