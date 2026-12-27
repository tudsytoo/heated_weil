"""Illustrative 2D flat torus. Truncation and finite differences are not proofs."""
import numpy as np
from itertools import product
theta=np.array([1.2,.21,.91,.173,.327])
def evaluate(z,t,R=9):
    a,b,c,x,y=z
    G=np.array([[a,b],[b,c]])
    u=np.array(list(product(range(-R,R+1),repeat=2)))-[x,y]
    i,j=u.T
    dq=np.column_stack([i*i,2*i*j,j*j,-2*u@G])
    w=np.exp(-np.sum((u@G)*u,axis=1)/(4*t))/(4*np.pi*t)
    return w.sum(),-w@dq/(4*t)
for start in [.002,.01,.04]:
    ts=start*np.array([1,1.7,2.8,4.7,8])
    def values(z,R=9):
        return np.array([evaluate(z,t,R)[0] for t in ts])
    A=np.array([evaluate(theta,t)[1] for t in ts])
    assert np.allclose(values(theta),values(theta,14),atol=1e-13,rtol=0)
    B=np.column_stack([(values(theta+h)-values(theta-h))/2e-6 for h in 1e-6*np.eye(5)])
    assert np.max(abs(A-B))<2e-8
    print('start %.3f min singular %.6g condition %.6g FD error %.3g'%(start,
        np.linalg.svd(A,compute_uv=False)[-1],np.linalg.cond(A),np.max(abs(A-B))))
