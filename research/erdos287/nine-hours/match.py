from pathlib import Path
from math import isqrt, lcm, gcd
from fractions import Fraction
from hashlib import sha256
from functools import cache

f=Path('research/erdos287/nine-hours/certificate.txt')
assert sha256(f.read_bytes()).hexdigest()=='7ba05eee27c8c35fa49989aace2c5a298228b66db9fc4d473a6b342394a4d5e2'
lean=Path('reductions/Erdos287.erdos_287.R1.H2.R3.lean')
assert sha256(lean.read_bytes()).hexdigest()=='5160c88ec2eeaf2da59e8aa91d84e65f7b82a13ca7d2905a32780b58bad54e15'
N=1<<13475
U=1116544*N//1000000
D,C=1,0
table=[(D,C)]
for j in range(1,12001):
    u=j//gcd(D,j)
    D*=u
    C=C*u+D//j
    table.append((D,C))

def row(y,p,B):
    j=B//p
    d,c=table[j]
    assert y%p==0 and 1<=j<p and B<p**2 and c<p and gcd(p,d)==1
    # For L=lcm(2,...,B) one has p*d | L, with p not dividing L/(p*d).
    # All nonmultiples vanish mod p. Any nonempty selection of multiples
    # has numerator in [1,c] after removing the unit factor L/(p*d).
    # For the small range, also check the actual residue support directly.
    if B<=277:
        L=lcm(*range(2,B+1))
        assert L%(d*p)==0 and (L//(d*p))%p
        residues={0}
        for n in range(2,B+1):
            shift=(L//n)%p
            assert (shift==0)==(n%p!=0)
            if n!=y:residues|={(t+shift)%p for t in residues}
        assert (-L//y)%p not in residues

@cache
def prime_small(n):return n>1 and all(n%j for j in range(2,isqrt(n)+1))
for B in range(38,278):
    marked={y:p for p in range(2,B+1) if prime_small(p) and table[B//p][1]<p for y in range(p,B+1,p)}
    x=next(x for x in marked if x+1 in marked and x>B//2)
    for y in [x,x+1]:row(y,marked[y],B)
    assert sum(Fraction(1,n) for n in range(x+1,B+1))<1
print('38..277 all missing-site residue checks and exact reciprocal mass passed.')
last=277
rows=f.read_text().splitlines()
assert len(rows)==12949
for i,line in enumerate(rows,1):
    if i<=1676:
        t,m,w,v=map(int,line.split())
        p=1+(t<<m) if m else t
        q=2*p-1
        c,b=2,1
        end=27*q//10
    else:
        tag,*a=line.split()
        h,t,m,c,b,w,v=map(int,a)
        assert tag=='E' and h==i+525 and t%b==0
        p=1+(t<<m)
        q=1+((c*t//b)<<m)
        end=(2<<h)-1
    x,y=sorted((p*c,q*b))
    assert x+1==y<=last+1<=end and 10*end<=27*x
    for n,a in [(p*c,p),(q*b,q)]:row(n,a,end)
    last=end
assert last==N-1
print('All 12949 pairs give overlapping ranges and top valuation one for both primes.')

assert x+1<=N and U*1000000<=2718281*x
assert sum(Fraction(1,__import__('math').factorial(i)) for i in range(11))>Fraction(2718281,1000000)
import sys
sys.path.insert(0,sys.argv[1])
from endpoint import exclusion
for r in [p,q]:
    j=U//r
    assert 1<=j<r and U<r*r and gcd(r,table[j][0])==1
    ok,n,cap,first=exclusion(j,r)
    assert ok and n==38 and first>cap
    print('Final row cofactor bound',j,'passes the 38-prime projection.')
print('The checks use the archived primality verification and the integral comparison in Section 2.')
