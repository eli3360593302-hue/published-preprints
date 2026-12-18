"""Exact certificate for p(8,P3)=14 and s(8,P3)=12."""

from itertools import combinations
N=8
ENDS=list(combinations(range(N),2))
INDEX={e:i for i,e in enumerate(ENDS)}
BIT=[(1<<x)|(1<<y) for x,y in ENDS]

def degree_profiles(m,prefix=(),total=0,wedges=0):
    if len(prefix)==N:
        if total==2*m:
            yield prefix
        return
    left=N-len(prefix)
    for d in range(prefix[-1] if prefix else 5,-1,-1):
        if not total+d<=2*m<=total+left*d or wedges+d*(d-1)//2>3*m:
            continue
        yield from degree_profiles(m,prefix+(d,),total+d,wedges+d*(d-1)//2)

def hosts(rem,step=0,edges=0):
    if step==N:
        yield edges
        return
    candidates=[j for j in range(step+1,N) if rem[j]]
    if rem[step]>len(candidates):return
    must={j for j in candidates if rem[j]==N-1-step}
    if len(must)>rem[step]:return
    may=[j for j in candidates if j not in must]
    for rest in combinations(may,rem[step]-len(must)):
        nxt=list(rem)
        nx=edges
        for j in (*must,*rest):
            nxt[j]-=1
            nx|=1<<INDEX[step,j]
        if all(r<=N-step-2 for r in nxt[step+1:]):
            yield from hosts(nxt,step+1,nx)

def possible(kept):
    domains=[[BIT[f] for f in kept if not BIT[e]&BIT[f]] for e in kept]
    if any(not d for d in domains):return None
    bounds=[[[] for _ in kept] for _ in kept]
    arcs=[[] for _ in kept]
    for i,e in enumerate(kept):
        for j,f in enumerate(kept):
            a,b=BIT[e],BIT[f]
            if i!=j and a&b:
                # Can i kill the wedge by covering the vertex of j?
                # Otherwise j must cover the endpoint of i outside the intersection.
                bounds[i][j]=[b&~a,a&~b]
                arcs[i].append(j)
    def search(d, todo):
        while todo:
            i,j=todo.pop()
            a,b=bounds[i][j]
            if not any(f&b for f in d[j]):
                sub=[f for f in d[i] if f&a]
                if not sub:return None
                if len(sub)<len(d[i]):
                    d[i]=sub
                    todo.extend((k,i) for k in arcs[i] if k!=j)
        unassigned=[i for i in range(len(d)) if len(d[i])>1]
        if not unassigned:return [a[0] for a in d]
        i=min(unassigned,key=lambda i:len(d[i]))
        for x in d[i]:
            d1=d.copy()
            d1[i]=[x]
            ans=search(d1,[(j,i) for j in arcs[i]])
            if ans is not None:return ans
        return None
    return search(domains,[(i,j) for i in range(len(kept)) for j in arcs[i]])


def verify_witness(data, size, internal):
    def mask(pair):
        return (1 << int(pair[0])) | (1 << int(pair[1]))

    mapping = {mask(e): mask(f) for e, f in (entry.split(":") for entry in data.split())}
    assert len(mapping) == size
    for edge, target in mapping.items():
        assert not edge & target
        assert not internal or target in mapping
    for edge, other in combinations(mapping, 2):
        if edge & other:
            assert (mapping[edge] | mapping[other]) & (edge | other)


def count_hosts(size):
    profiles = host_count = survivors = 0
    for degrees in degree_profiles(size):
        profiles += 1
        wedges = sum(d * (d - 1) // 2 for d in degrees)
        for host in hosts(degrees):
            host_count += 1
            kept = [i for i in range(len(ENDS)) if (host >> i) & 1]
            neighborhoods = [0] * N
            for index in kept:
                u, v = ENDS[index]
                neighborhoods[u] |= 1 << v
                neighborhoods[v] |= 1 << u
            triangles = sum(
                (neighborhoods[u] & neighborhoods[v]).bit_count()
                for u, v in (ENDS[i] for i in kept)
            ) // 3
            if wedges - triangles > 2 * size:
                continue
            survivors += 1
            if size <= 14:
                assert possible(kept) is None, (size, kept)
    return profiles, host_count, survivors


def main():
    verify_witness(
        "02:46 03:12 04:35 05:23 12:06 13:25 16:37 17:23 "
        "26:17 27:01 34:01 35:04 45:03 67:12",
        14, internal=False,
    )
    verify_witness(
        "01:23 02:35 03:14 04:12 12:04 13:25 14:03 23:01 "
        "25:13 35:02 46:01 57:23",
        12, internal=True,
    )
    expected = {16: (1, 19355, 0), 15: (7, 52571, 0),
                14: (19, 66199, 47), 13: (33, 70982, 5902)}
    for size, counts in expected.items():
        observed = count_hosts(size)
        assert observed == counts, (size, observed)
        print(size, *observed)
    print("Both exact optima certified")


if __name__ == "__main__":
    main()
