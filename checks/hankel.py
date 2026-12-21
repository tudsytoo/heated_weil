"""Illustrative finite-rank Hankel model with a tied depth in IV.H."""
import numpy as np
w=np.array([.2+.1j,.35+.5j,.35-.4j,.7+.7j])
m=np.array([1,2,3,1])
G=1/(w.conj()[:,None]+w[None,:])
R=np.linalg.cholesky(G).conj().T
for V in [15,30,50]:
    s=np.linalg.svd(R@np.diag(m*np.exp(-w*V))@R.T,compute_uv=False)
    for k in (1,3):
        ratio=np.prod(s[:k])*np.exp(V*w[:k].real.sum())/np.linalg.det(G[:k,:k]).real
        print(V,k,ratio)
        if V==50: assert abs(ratio-np.prod(m[:k]))<.01
