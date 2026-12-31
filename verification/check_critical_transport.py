"""Compare the binomial transport bound with a physical one-bit exchange on four pairs."""
from itertools import permutations
from math import sin
import numpy as np
k=3
d=2**k
theta=.5
eta=.88
def cost(i,j):
    w=i.bit_count()-j.bit_count()
    return eta**abs(w)*abs(sin(theta*w/2))
def nested(i,j):
    return (i&j) in (i,j)
def score(pi):
    return sum(cost(i,j) for i,j in enumerate(pi))/d
C=max(score(pi) for pi in permutations(range(d)))
best=max((score(pi),pi) for pi in permutations(range(d))
         if all(nested(i,j) for i,j in enumerate(pi)))
assert abs(C-best[0])<1e-12
# Contract the entire shared state against Alice's two-outcome measurement.
# Its nonzero entries are |xx><yy|, so a 16-by-16 coefficient matrix suffices.
A=np.zeros((2*d,2*d))
for i,j in enumerate(best[1]):
    A[i,d+j]=A[d+j,i]=1
def bob(flag,angle):
    M=(np.eye(2*d)+flag*A)/2
    return np.array([[M[y,x]*eta**((x^y).bit_count())*
        np.exp(1j*angle*(x.bit_count()-y.bit_count()))/(2*d)
        for y in range(2*d)] for x in range(2*d)])
adv=sum(abs(np.linalg.eigvalsh(bob(flag,theta)-bob(flag,0))).sum()
        for flag in [-1,1])/4
transport=sum(eta**(1+abs(i.bit_count()-j.bit_count()))*
        abs(sin(theta*(i.bit_count()-j.bit_count()-1)/2))
        for i,j in enumerate(best[1]))/(2*d)
assert abs(adv-transport)<1e-12
assert adv>=eta*(C-theta/2)/2-1e-12
print('transport',round(C,9),'physical advantage',round(adv,9))
