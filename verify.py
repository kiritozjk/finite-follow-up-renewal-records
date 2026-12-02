from fractions import Fraction as F
from math import comb
from functools import lru_cache
from random import Random
rng=Random(2015)
def renewal_check(f,n):
    q=[1-sum(f[1:j+1]) for j in range(n+1)]
    U=[F(1)]+[F(0)]*n
    for b in range(1,n+1):
        U[b]=sum(f[j]*U[b-j] for j in range(1,b+1))
    P=[[F(1)]+[F(0)]*n]
    for r in range(n+1):
        P.append([sum(P[-1][i]*U[b-i] for i in range(b+1)) for b in range(n+1)])
    @lru_cache(None)
    def hist(s,prev,k,H):
        a=n-s
        m=prev[k-1] if len(prev)>=k else 0
        z=q[m-1] if m>a+H else F(0)
        for j in range(1,a+1):
            if f[j]:z+=f[j]*hist(s+j,tuple(sorted(prev+(j,),reverse=True)[:k]),k,H)
        return z
    def marked(k,H):
        z=F(0)
        for r in range(k,n//(H+1)+1):
            def dfs(a,rem,js,w):
                if len(js)==r:return w*q[min(js)-1]*P[r+1][rem]
                return sum((dfs(a,rem-j,js+(j,),w*f[j]) for j in range(a+H+1,rem+1) if f[j]),F(0))
            z+=(-1)**(r-k)*comb(r-1,k-1)*sum((dfs(a,n-a,(),F(1)) for a in range(n+1) if a+r*(a+H+1)<=n),F(0))
        return z
    count=0
    for H in range(n+1):
        for k in range(1,min(4,n)+1):
            a=hist(0,(),k,H);b=marked(k,H)
            assert a==b and 0<=a<=1
            count+=1
    return count
c=lambda j:F(comb(2*j,j),4**j)
count=0
for n in range(1,9):
    q=[c(j) for j in range(n+1)]
    count+=renewal_check([F(0)]+[q[j-1]-q[j] for j in range(1,n+1)],n)
    for _ in range(2):
        v=[rng.randrange(0,6) for j in range(n)]+[1]
        count+=renewal_check([F(0)]+[F(j,sum(v)) for j in v[:-1]]+[F(v[-1],sum(v))],n)
def closed(n,H):
    return sum((min(j-H,n-j+1)*c(j-1)**2/F(2*j) for j in range(H+1,n+1)),F(0))
@lru_cache(None)
def direct(n,H,s,m):
    a=n-s
    z=c(m-1) if m>a+H else F(0)
    for j in range(1,a+1):
        z+=(c(j-1)-c(j))*direct(n,H,s+j,max(m,j))
    return z
half=0
for n in range(1,13):
    for H in range(n//2,n+1):
        assert closed(n,H)==direct(n,H,0,0)
        half+=1
assert closed(4,2)==F(73,2048)
print('Exact rank comparisons:',count)
print('Half-horizon closed-form checks:',half)
print('All assertions passed.')
