"""Exact recurrent-class and stationary-minor certificate for two swapping caps."""
from collections import deque
from math import isqrt

CAPS = (2, 3)
PRIME = 1_000_003
N = 5


def adj(a, b):
    return (a-b) % N in (1, N-1)


def complete(queue, i, cap):
    queue = list(queue)
    departing = queue.pop(i)
    for j in range(i, len(queue)):
        if cap == 0:
            break
        if adj(departing, queue[j]):
            queue[j], departing = departing, queue[j]
            cap -= 1
    return tuple(queue), departing


def events(state):
    upper, lower, b = state
    for i, label in enumerate(upper):
        remain, leaving = complete(upper, i, CAPS[b])
        yield (remain, lower+(leaving,), b), 2 if label==0 else 1
    for j in range(len(lower)):
        remain, leaving = complete(lower, j, CAPS[b])
        yield (upper+(leaving,), remain, b), 1
    yield (upper, lower, 1-b), 1


def reach(start, neighbors):
    reached = {start}
    queue = deque([start])
    while queue:
        for new in neighbors(queue.popleft()):
            if new not in reached:
                reached.add(new)
                queue.append(new)
    return reached


def forward(s):
    return (dest for dest, rate in events(s))


def solve(rows, rhs):
    p = PRIME
    size = len(rows)
    for k in range(size):
        pivot = next(i for i in range(k, size) if rows[i].get(k,0))
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rhs[k], rhs[pivot] = rhs[pivot], rhs[k]
        inverse = pow(rows[k][k], -1, p)
        for i in range(k+1, size):
            factor = rows[i].pop(k,0)*inverse % p
            if not factor:
                continue
            for j, value in rows[k].items():
                if j <= k:
                    continue
                v = (rows[i].get(j,0) - factor*value) % p
                if v:
                    rows[i][j] = v
                else:
                    rows[i].pop(j,None)
            rhs[i] = (rhs[i]-factor*rhs[k]) % p
    result = [0] * size
    for i in range(size-1, -1, -1):
        higher = sum(v*result[j] for j,v in rows[i].items() if j>i)
        result[i] = (rhs[i]-higher)*pow(rows[i][i],-1,p) % p
    return result


def orientation(c, d):
    order = {v:i for i,v in enumerate(c+d[::-1])}
    return tuple(order[i] < order[(i+1)%N] for i in range(N))


def check():
    p = PRIME
    assert all(p % k for k in range(2, isqrt(p)+1))
    seed = ((0,1,2,4,3), (), 0)
    states = sorted(reach(seed, forward))
    assert len(states) == 360
    backward = {s:[] for s in states}
    for s in states:
        assert sorted(s[0]+s[1]) == list(range(N))
        for dest in forward(s):
            backward[dest].append(s)
    assert reach(seed, backward.__getitem__) == set(states)

    index = {s:i for i,s in enumerate(states)}
    rows = [{} for _ in states]
    for j, s in enumerate(states):
        for dest, rate in events(s):
            i = index[dest]
            assert i != j and rate > 0
            rows[i][j] = (rows[i].get(j,0)+rate) % p
            rows[j][j] = (rows[j].get(j,0)-rate) % p
    rows[-1] = dict.fromkeys(range(len(states)),1)
    mass = dict(zip(states, solve(rows, [0]*(len(states)-1)+[1])))

    # Verify actual transposed-generator residuals independently of elimination.
    residuals = dict.fromkeys(states,0)
    for s in states:
        for dest, rate in events(s):
            residuals[s] -= rate*mass[s]
            residuals[dest] += rate*mass[s]
    assert sum(mass.values()) % p == 1
    assert all(r % p == 0 for r in residuals.values())

    c, other_c = (0,1), (1,0)
    d, other_d = (3,2,4), (3,4,2)
    assert orientation(c,d) == orientation(c,other_d)
    assert orientation(other_c,d) == orientation(other_c,other_d)
    for b in (0,1):
        a,beta,gamma,delt = (mass[x,y,b] for x,y in
                            ((c,d),(other_c,d),(c,other_d),(other_c,other_d)))
        minor = (a*delt-beta*gamma) % p
        print(b,(a,beta,gamma,delt),minor)
        assert minor != 0
    print("PASS: closed communicating class, nonsingular stationary system, nonzero minors.")


if __name__ == "__main__":
    check()
