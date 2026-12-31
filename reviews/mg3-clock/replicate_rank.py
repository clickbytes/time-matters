"""Independent follow-up to clocks EXTENSION: exact residual projections."""
from fractions import Fraction as F
from itertools import combinations

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),F())

def precision(indices, speeds, swaps, degree):
    # For equal independent variance, orthogonalize nuisance columns.
    def col(fn):
        return [F(fn(i, speeds[i], swaps[i])) for i in indices]
    nuisance=[col(lambda i,s,d: d**b*i**k) for k in range(degree+1) for b in (0,1)]
    nuisance.append(col(lambda i,s,d:d*s))
    target=col(lambda i,s,d:F(s,2))
    basis=[]
    for vec in nuisance+[target]:
        for orth,norm in basis:
            alpha=dot(vec,orth)/norm
            vec=[x-alpha*y for x,y in zip(vec,orth)]
        norm=dot(vec,vec)
        if norm:
            basis.append((vec,norm))
    return len(basis),norm

for line in open("replicate.txt"):
    if ' s=' not in line: continue
    s,d=map(lambda x:[1 if i=='+' else -1 for i in x],line.split(' s=')[1].strip().split(' d='))
    n=len(s)
    degree=2 if n==16 else 3
    table=[precision([i for i in range(n) if i!=lost],s,d,degree) for lost in range(-1,n)]
    print(n,table[0],set(r for r,p in table),[str(table[0][1]/p) if p else None for r,p in table[1:]],flush=True)
    if n==16:
        for k in range(1,n+1):
            values=[]
            for subset in combinations(range(n),k):
                rank,prec=precision(subset,s,d,degree)
                if prec: values.append((1/prec,subset))
            if values:
                best=min(values)
                print('calib',k,len(values),best,'total',best[0]+1/table[0][1],'full',2/table[0][1],flush=True)
                break
