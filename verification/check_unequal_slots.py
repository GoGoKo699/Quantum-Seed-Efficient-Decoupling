from itertools import product
from math import sqrt
for n in range(2,11):
    for b in ([1/n]*n,[2**(-i-1) for i in range(n)]):
        for k in range(1,n):
            h=sum(b[:k])
            v=sum(x*x for x in b[k:])
            if v<=2*h*h/k: continue
            g=[]
            for x in b[k:]:
                g.append(x)
                if sum(y*y for y in g)>=v/(2*k)-1e-15:
                    z=sum(abs(sum(y*s for y,s in zip(g,ss))) for ss in product([-1,1],repeat=len(g)))/2**len(g)
                    assert z>=sqrt(v/(6*k))-1e-12
                    g=[]
print('Weighted sign-walk estimates OK')
