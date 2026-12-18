from collections import Counter
from functools import lru_cache

def literal_by_sides(n):
    m = 2*n
    labels = tuple(range(1,m+1))
    full = (1 << m)-1
    powers = {(i,j): i**j for i in labels for j in labels if i != j}

    @lru_cache(None)
    def hist(mask):
        if mask == 0:
            return Counter({1: 1})
        a_bit = mask & -mask
        a = a_bit.bit_length()
        rest = mask ^ a_bit
        scan = rest
        result = Counter()
        while scan:
            b_bit = scan & -scan
            scan ^= b_bit
            b = b_bit.bit_length()
            for value,count in hist(rest ^ b_bit).items():
                result[value*powers[a,b]] += count
                result[value*powers[b,a]] += count
        return result

    by_left_size = Counter()
    for left_mask in range(1,full,2):
        if left_mask.bit_count()%2:
            continue
        left = hist(left_mask)
        right = hist(full ^ left_mask)
        by_left_size[left_mask.bit_count()//2] += sum(c*right[v] for v,c in left.items())
    return dict(by_left_size), sum(by_left_size.values())

def direct_digit_n3():
    n,m = 3,6
    Q = 1+(2*m*(m-1))**n
    R = 1+n*m*m.bit_length()
    scalar = {1:0,2:1,3:R,4:2,6:1+R}
    pairs = [(a,b,b*v) for a,v in scalar.items() for b in range(1,m+1) if a!=b]
    T = max(w for a,b,w in pairs)
    terms = [(1<<(a-1) | 1<<(b-1), Q**(T+w)+Q**(T-w)) for a,b,w in pairs]
    integer = sum((-1)**(m-mask.bit_count())*sum(value for needed,value in terms if mask&needed==needed)**n for mask in range(1<<m))
    return T,R,Q,integer//Q**(n*T)%Q

if __name__ == '__main__':
    expected = (0,2,4,2,118)
    for n,total in enumerate(expected,2):
        observed = literal_by_sides(n)
        assert observed[1] == total, observed
        print(n, observed)
    digit = direct_digit_n3()
    assert digit[-1] == 24, digit
    print("literal n=3 formula T,R,Q,digit:",digit)

