"""Numerical critical-line, NOT zero-free, test for first odd Maass form.
Compute sign-changing zeros up to height 24 through an independent Mellin
integral of the x derivative; compare the first residues to prime sums.
"""
from maass import first,K,primepowers
from family import w
from scipy.special import gamma
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import mpmath as mp
import numpy as np,sys
pi=np.pi
def find_zeros(order=230,end=24):
    t,c=first()
    x,a=leggauss(order)
    u=(x+1)*1.35
    y=np.exp(u)
    n=np.arange(1,len(c)+1)
    kernel=K(t,2*pi*np.outer(y,n))@(n*c)
    wt=a*1.35*kernel*y**1.5
    def fun(g):return np.dot(wt,np.sin(g*u))
    grid=np.arange(.00001,end,.01)
    ys=np.array([fun(g) for g in grid])
    roots=[brentq(fun,grid[j],grid[j+1],xtol=1.e-13) for j in np.where(ys[1:]*ys[:-1]<0)[0]]
    assert abs(np.dot(wt,u))>1.e-4
    return np.array(roots)
def residue(g):
    s=.5+1j*g
    return -gamma((s+1)/2)*complex(mp.zeta(s+1))/(2*(2*pi)**(s+1))
def residueoff(g):
    s=.5+1j*g
    z=(s+1)/2
    beta=(mp.zeta(z,.25)-mp.zeta(z,.75))/4**z
    return -gamma(z)*(2*pi)**(-2*z)*complex(mp.zeta(z)*beta-mp.zeta(2*z))
if __name__=='__main__':
    roots=find_zeros()
    roots2=find_zeros(280)
    print('sign changes',roots)
    print('quadrature repeat discrepancy',max(abs(roots-roots2)))
    print('central residues',residue(0),residueoff(0))
    from maass import Form
    boundary_offset=Form(*first()).logder()/(8*pi)
    m=np.load(sys.argv[1])
    b=primepowers(m)
    q=np.where(b!=0)[0]
    res=np.array([residue(g) for g in roots])
    resoff=np.array([residueoff(g) for g in roots])
    print('X,scaled_axis,central_plus_observed_pairs,axis_remainder,scaled_off,central_plus_observed_pairs,off_remainder')
    for j in range(10,len(m).bit_length()-1):
        X=2**j
        a=q[q<=2*X]
        S=w(a/X)
        v=np.dot(b[a],S)/np.sqrt(X)
        z=(2*np.dot(b[a]/a,S**2)+boundary_offset)*np.sqrt(X)
        wave=np.exp(1j*roots*np.log(X))
        u=residue(0).real+2*np.real(np.dot(res,wave))
        l=residueoff(0).real+2*np.real(np.dot(resoff,wave))
        print(X,v,u,v-u,z,l,z-l)
