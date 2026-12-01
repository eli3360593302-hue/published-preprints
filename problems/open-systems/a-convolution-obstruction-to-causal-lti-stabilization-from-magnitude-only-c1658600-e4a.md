# A convolution obstruction to causal LTI stabilization from magnitude only

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-convolution-obstruction-to-causal-lti-stabilization-from-magnitude-only-c1658600-e4a.md)

**Independently checked answer**

## Original problem

Consider the scalar discrete-time system x_{t+1}=x_t+u_t+w_t and y_t=|x_t| for t=0,1,2,..., where x_t,u_t,w_t are real numbers and the controller observes only y_t. Admissible controls are causal: u_t=mu_t(y_0,...,y_t,u_0,...,u_{t-1}). Proportional feedback cannot stabilize this system, but a nonlinear causal controller is known to satisfy sum_{t=0}^N(x_t^2+u_t^2) <= 16 sum_{t=0}^N w_t^2+beta(x_0) for every integer N>=0, every x_0 in R, and every real disturbance sequence, with a finite real-valued bias function beta accounting for the initial state. Does there exist any finite-dimensional linear time-invariant output-feedback controller driven by y_t that stabilizes the origin for arbitrary x_0 in R in the disturbance-free case w_t=0 for every t>=0, or is stabilization by this controller class impossible?

[Abstract](https://arxiv.org/abs/2312.05156)

## Result

Suppose both initial conditions $x_0^+=1$ and $x_0^-=-1$ converge to zero. For each sign use the series $X_\pm(z)=\sum_{t\ge0}x_t^\pm z^t$, $Y_\pm(z)=\sum_{t\ge0}|x_t^\pm|z^t$, $U_\pm(z)=\sum_{t\ge0}(x_{t+1}^\pm-x_t^\pm)z^t$. Each has bounded coefficients and converges absolutely for $|z|<1$. Write $H(z)=\sum_{j\ge0}h_jz^j$ as a **formal** series only. Convolution gives $U_\pm=HY_\pm$ as formal series, so commutativity and associativity give

$$
U_+Y_-=U_-Y_+.
$$

The two products have identical coefficients and genuinely converge on the disk. Thus for every $0<r<1$, $U_+(r)/Y_+(r)=U_-(r)/Y_-(r)$, as $Y_\pm(r)\ge1$. In particular the two $U$ values cannot have opposite signs. This uses no assumption that $H$ itself converges on the disk.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
