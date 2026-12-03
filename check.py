"""Independent finite checks on prefix-reversal triples; uses exact Schreier--Sims."""
from math import factorial, gcd, isqrt
from sympy.combinatorics import Permutation, PermutationGroup

def rev(n, length):
    return Permutation(list(range(length))[::-1]+list(range(length,n)))

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def exact_order(n,m,k):
    return PermutationGroup([rev(n,x) for x in (n,m,k)]).order()

def indices(n,k):
    return [m for m in range(k+1,n) if exact_order(n,m,k)==factorial(n)]

def graph_orbit(n,m,k):
    seen={0}; stack=[0]
    while stack:
        x=stack.pop()
        for j in (n,m,k):
            y=j-1-x if x<j else x
            if y not in seen:
                seen.add(y);stack.append(y)
    return len(seen)==n

def test():
    count=0
    max_seen={}
    for n in range(4,17):
        for k in range(2,n-1):
            mids=indices(n,k)
            assert len(mids)<=(k+1 if k%2==0 else (k+1)//2)
            if len(mids)>len(max_seen.get(k,(0,[]))[1]):
                max_seen[k]=(n,mids)
            count+=n-k-1
    print("exact Schreier-Sims upper-bound checks",count)
    print("maximum achieved at earliest tested n for each k",max_seen)
    nchecks=0
    for n in range(4,85):
        for k in range(2,n-1):
            for m in range(max(n-k-1,k+1),n):
                d=n-m
                g=gcd(d,n-k)
                expect=g==1 or (g==2 and n%2==0)
                assert graph_orbit(n,m,k)==expect,(n,m,k)
                nchecks+=1
    print("orbits compared with residue criterion",nchecks)
    for n,m,k in [(7,4,2),(17,12,4),(23,18,4),(29,25,3),(31,28,2),(31,29,2)]:
        print(n,m,k,exact_order(n,m,k)==factorial(n),graph_orbit(n,m,k))
if __name__=='__main__':
    test()
