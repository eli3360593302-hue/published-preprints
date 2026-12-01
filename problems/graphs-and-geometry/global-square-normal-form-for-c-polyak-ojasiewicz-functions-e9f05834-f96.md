# Global square normal form for C² Polyak–Łojasiewicz functions

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/global-square-normal-form-for-c-polyak-ojasiewicz-functions-e9f05834-f96.md)

**Independently checked answer**

## Original problem

Let p be an integer with p >= 2. Let M be a non-empty, connected, complete, finite-dimensional smooth Riemannian manifold without boundary, and let f:M -> R be a C^p function satisfying f(x)-f^* <= ||grad f(x)||^2/(2 mu) for every x in M, for some mu>0 and f^*:=inf_{y in M} f(y). Writing S={x in M:grad f(x)=0}, for which finite p (in particular, does p=2 or p=3 suffice) do the structural conclusions proved in the smooth case persist: S is a connected properly embedded manifold and, if M is contractible and k=dim M-dim S, there is a global diffeomorphism psi=(pi,varphi):M -> S x R^k such that f(x)=f^*+||varphi(x)||^2 for every x in M? This cannot hold at mere C^1 regularity in general, since S may fail to be a manifold.

[Section 8, Perspectives](https://arxiv.org/abs/2604.07972v1)

## Result

Define Θ:S×R^k→M by Θ(s,0)=s. For z≠0, choose any σ∈(0,min{|z|,r(s)}), start at Γ(s,σ z/|z|), and run X for time |z|²−σ². The result does not depend on σ because the initial radial portions from any such two cross-sections agree. For |z|<r(s) it equals the collar Γ(s,z). On a neighborhood of each point with z≠0 one can use a fixed positive σ, so Θ is C¹ there by the C¹ flow theorem, as well as at zero by the collar identity. Its inverse sends x∈S to (x,0), and sends x∈M\S to the base and direction of the small-energy radial portion of its unique backward orbit, with normal length √F(x). This proves bijectivity. To see that the inverse is C¹ away from S, follow the flow to a fixed sufficiently small positive energy σ²; for all sufficiently close starting points the endpoint is still inside the radial collar. Then take its Γ^{-1} base and direction and multiply the direction by √F of the starting point, all C¹ operations away from F=0. On the inner collar the inverse is Γ^{-1}. Thus Θ is a global C¹ diffeomorphism and F(Θ(s,z))=|z|². Taking ψ=Θ^{-1} proves the required C² threshold.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
