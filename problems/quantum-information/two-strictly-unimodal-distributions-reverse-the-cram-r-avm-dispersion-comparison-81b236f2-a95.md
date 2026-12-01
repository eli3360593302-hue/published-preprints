# Two strictly unimodal distributions reverse the Cramér–AVM dispersion comparison

**Independently checked answer**

## Original problem

Let F and G be real-valued probability distributions with quantile functions H^{-1}(u)=inf{x in R:u<=H(x)}. Assume F^{-1} and G^{-1} are differentiable almost everywhere, with (F^{-1})' and (G^{-1})' decreasing on (0,1/2) and increasing on (1/2,1), and assume AVM(F,G) and CD(F,G) are finite and positive. Define AVM(F,G)=integral_0^1 |F^{-1}(u)-G^{-1}(u)| du and CD(F,G)=integral_R |F(x)-G(x)|^2 dx. For alpha,beta in [0,1], write q_H^+(t)=H^{-1}((1+t)/2), q_H^-(t)=H^{-1}((1-t)/2), and [z]_+=max(z,0). Define Disp_+^AVM(F,G)=(1/2) integral_0^1 [(q_F^+(alpha)-q_G^+(alpha))-(q_F^-(alpha)-q_G^-(alpha))]_+ d alpha, Disp_-^AVM(F,G)=Disp_+^AVM(G,F), Disp_+^CD(F,G)=(1/2) integral_0^1 integral_0^beta [(q_F^+(alpha)-q_G^+(beta))-(q_F^-(alpha)-q_G^-(beta))]_+ d alpha d beta, and Disp_-^CD(F,G)=Disp_+^CD(G,F). The inequality (Disp_+^CD(F,G)+Disp_-^CD(F,G))/CD(F,G) <= (Disp_+^AVM(F,G)+Disp_-^AVM(F,G))/AVM(F,G) is proved when F and G are distinct normal distributions but fails for arbitrary symmetric distributions; does it hold for every such possibly asymmetric unimodal pair F,G?

Catalogue-drafted statement; original quote: We hypothesize that the following generalization of Theorem 3.11 to (possibly asymmetric) unimodal distributions may hold. Conjecture 3.12. Let F and G be unimodal distributions in the sense that the quantile functions are differentiable almost everywhere and the derivatives (F^{-1})′ and (G^{-1})′ are decreasing functions for α < 1/2 and increasing ones for α > 1/2. Then, it may hold that (DispCD_+ + DispCD_-)/CD(F,G) ≤ (DispAVM_+ + DispAVM_-)/AVM(F,G).

[Conjecture 3.13 (v3; Conjecture 3.12 in earlier versions), Section 3.2; Theorem 3.12 (normal case); Example S3.3 (fails for arbitrary symmetric)](https://arxiv.org/pdf/2408.09770v3#page=14)

## Result

Let $r=p-1/2$ for $0<p<1$ and take quantiles $Q_F(p)=r+r|r|$ and $Q_G(p)=r+r|r|+\operatorname{sgn}(r)(|r|-1/4)_+^2$. Translate $G$ by $t=2^{-14}$. Both distributions are compactly supported and absolutely continuous, with strictly unimodal densities and a unique median. For this pair the dispersive share of Cramér distance is strictly greater than the dispersive share of area validation metric (AVM) distance, reversing the conjectured inequality. The AVM distance increases by at least $t/2$ while the Cramér distance increases by at most $t^2$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
