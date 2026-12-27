"""Check the constructive boundary and the averaging formula."""
import numpy as np
from itertools import product
X=np.array(list(product([1,-1],repeat=3)))
J=np.ones((3,3))/3
I=np.eye(3)
for mu in np.linspace(.75,1,101):
    probs=[]
    for j in [1,2,4]:
        q=np.zeros(8)
        q[j],q[7]=mu,1-mu
        probs.extend([(1/(8*mu),q),(1/(8*mu),q[::-1])])
    probs.append((1-3/(4*mu),np.array([.5]+[0.]*6+[.5])))
    T=sum(w*np.outer(q,q) for w,q in probs)*8
    assert np.allclose(T.sum(1),1) and T.min()>=0
    A=X.T@T@X/8
    assert np.allclose(A,J*(4*mu-3)**2/(4*mu)+mu*(I-J))
print('101 classical lower-boundary laws verified')
