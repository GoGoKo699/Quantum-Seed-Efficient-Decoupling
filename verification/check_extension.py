"""Enumerate leakage quadratures and moment matching without independence."""
from itertools import product
from math import sin, sqrt
from statistics import mean

for n in [4,7,10]:
    signs = list(product([-1,1], repeat=n))
    if n==4:
        assert mean(abs(sum(x)) for x in signs)==1.5
    for k in range(1,n+1):
        a = .3
        angles = [a*sum(abs(sum(x[j::k])) for j in range(k))/n for x in signs]
        assert min(angles)>=0 and max(angles)<=a+1e-12
        assert mean(sin(2*t) for t in angles)/2 >= 2*a*sqrt(k/(6*n))/3.141593
        if k in (1,n):
            print("slots, leaked bits, bias", n,k,mean(sin(2*t) for t in angles)/2)
# Last frame is the XOR of the first four, so any four of five are uniform.
def norm4(row):
    z = sum((1-2*(x&1))*(j+1) + 1j*(1-2*(x>>1)) for j,x in enumerate(row))
    return (z.real**2+z.imag**2)**2

full = mean(norm4(x) for x in product(range(4), repeat=5))
short = mean(norm4((a,b,c,d,a^b^c^d)) for a,b,c,d in product(range(4),repeat=4))
assert full==short
print("fourth moment",full)
