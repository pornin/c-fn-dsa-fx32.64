"""Certify and emit the quarter-wave Q24 cosine table with integer intervals."""
from functools import cache
from math import isqrt

S = 1 << 100

@cache
def cos_range(k, n):
    """Interval for S*cos(2*pi*k/n), 0<=k<=n/2; n a power of 2."""
    if k == 0: return S, S
    if k * 2 == n: return -S, -S
    if k * 4 == n: return 0, 0
    if k * 4 > n:
        l, h = cos_range(n//2-k, n)
        return -h, -l
    l, h = cos_range(k, n//2)
    return isqrt((S+l)*(S//2)), 1+isqrt((S+h)*(S//2))

def table():
    for k in range(257):
        l, h = cos_range(k, 1024)
        round_q = lambda x: (x * (1<<24) + S//2) // S
        assert round_q(l) == round_q(h)
        yield round_q(l)

if __name__ == '__main__':
    t = list(table())
    for i in range(0, len(t), 8):
        print('\t' + ', '.join(map(str,t[i:i+8])) + ',')
