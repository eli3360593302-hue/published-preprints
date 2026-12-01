# Exact two-port reduction and finite negative screen

**Partial progress**

## Original problem

Cubic 2-connected non-hamiltonian triangle-free graphs having exactly one cycle of maximum length are known to exist. Does there exist such a graph that is planar?

[catalogue uid #0](https://arxiv.org/abs/2409.17205)

## Result

**Precise equivalent witness.** A graph of the requested class exists if and only if a simple planar 2-connected cubic triangle-free graph $G$ has an edge $uv$ in exactly one longest cycle among cycles of $G$ using $uv$. Necessity uses any edge on the globally unique longest cycle. For sufficiency let $P=G-uv$, retaining the two ports $u,v$. The graph $P$ is connected, and there is exactly one longest $u,v$-path with, say, $L\ge4$ vertices. Take $r>|V(G)|$ copies $P_i$ and add the edges $v_i u_{i+1}$ cyclically, with $r\ge4$. The port degrees become three, other degrees remain three, and no exterior triangle is possible because crossing a copy cut forces a cycle to visit all $r$ copies. The graph is simple and planar since $u,v$ lie on a common face of $P$ after deleting their edge, and one can place the disk drawings in cyclic order with their two ports exposed. After deleting a non-port vertex of one copy, every resulting component of that copy reaches at least one port because $G$ minus the same vertex is connected and differs by just the edge joining the ports. The unaffected copies connect the two ports outside that copy. Deleting a port leaves its copy connected by 2-connectedness of $G$, and the remaining copy ring is a chain. This proves 2-connectedness. A cycle either stays inside one copy or, by evenness at each two-edge copy cut, visits all copies and follows one port-to-port path in each. The greatest such length is $rL>|V(G)|$ and is attained uniquely. It is strictly smaller than the order: if $L=|V(G)|$, the edge $uv$ would be on just one Hamiltonian cycle in the all-odd-degree graph $G$, violating the Smith–Thomason parity theorem.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
