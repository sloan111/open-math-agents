"""Last interval from mandatory omissions. Dusart's theta estimate is an
external mathematical input. Everything here uses rational arithmetic."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
from endpoint import fields,prime_witness,cofactor_ceiling
from constants import expbounds

def run():
    f=Path('data/final.txt').read_bytes()
    assert sha256(f).hexdigest()=='254c5494ee5abb514b0288054f34f0494d6dba02d22bcc70d18636b98603b7ec'
    h,t,m,c,b,a1,a2,p,q,x,N=fields(f.decode().splitlines()[-1])
    assert N==2**12345 and (c,b)==(3001,3000)
    prime_witness(p,a1);prime_witness(q,a2)
    r=F(2721,1000)
    num=(2721000*x)//N
    assert num==1033630
    M=num*N//1000000
    assert M<2*N and M<=r*x and x+1<=N
    assert cofactor_ceiling(M//p)<p and cofactor_ceiling(M//q)<q
    assert cofactor_ceiling(8163)*8163<N
    assert 3000*r==8163
    assert expbounds('.69314')[1]<2<expbounds('.69315')[0]
    assert expbounds(10)[0]>8163
    assert 12345*F('.69314')-10>8500 and 12346*F('.69315')<8558
    eps=F('0.000001')
    assert F('3.965')<eps*8500**2
    assert 1-3*eps>F('.99999')
    e0=sum(F(1,factorial(i)) for i in range(11))
    assert expbounds(1)[1]<r and r<e0*F('1.001')
    H=sum(F(1,j) for j in range(1,3001))
    assert H>F('8.58')
    loss=F('8.58')*F('.99999')/8558
    assert loss>F('.001002') and 3*10**6<N
    assert F('1.001')+F(3,N)-loss<1
    k=int((1-e0**-2)*num/2)
    assert k==446871 and (1-e0**-2)*num/2>k
    print('Verified final primes. K =',M//p,M//q,'and 8163*C(8163) < N')
    print('Checked rational margins. Conditional on the stated theta bound,')
    print('M >',num,'* 2^12345 / 1000000; k >',k,'* 2^12345 / 1000000')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    run()
