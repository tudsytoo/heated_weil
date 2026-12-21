"""Even companion to maass.py. Solve the first even form in the bracket
around t=13.77975; direct Fourier verification at independent heights."""
from maass import *
from scipy.special import gamma
from numpy.polynomial.legendre import leggauss
import mpmath as mp
def coll(t,M=12,y=.45):
    n=np.arange(1,M+1)
    x=(np.arange(3*M)+.5)/(6*M)
    z=-1/(x+1j*y)
    L=np.sqrt(y)*np.cos(2*pi*np.outer(x,n))*K(t,2*pi*y*n)
    R=np.sqrt(z.imag)[:,None]*np.cos(2*pi*np.outer(z.real,n))*K(t,2*pi*np.outer(z.imag,n))
    m=L-R
    scale=np.linalg.norm(m[:,1:],axis=0)
    a=np.linalg.lstsq(m[:,1:]/scale,-m[:,0],rcond=None)[0]/scale
    return np.r_[1.,a],(m@np.r_[1.,a])@np.cos(2*pi*x)
def even():
    t=brentq(lambda t:coll(t)[1],13.7795,13.77995,xtol=1e-14)
    c,_=coll(t)
    return Even(t,c)
class Even(Form):
    def pull(self,x,y):
        z=x+1j*y
        z.real-=np.round(z.real)
        for _ in range(100):
            m=abs(z)<1
            if not m.any():break
            v=-1/z[m]
            v.real-=np.round(v.real)
            z[m]=v
        assert min(z.imag)>.866
        vals=np.zeros_like(x)
        for n,a in enumerate(self.c,1):
            v=2*pi*n*z.imag
            m=v<56
            if m.any():vals[m]+=a*np.cos(2*pi*n*z.real[m])*self.k(v[m])
        return np.sqrt(z.imag)*vals
    def coeff(self,level,cap=20.0):
        N=2**level
        coeff=np.zeros(N+1)
        for j in range(0,level+1):
            M=2**j
            # y chosen to stay away from the largest real K zero
            y=cap/(2*pi*M)
            size=8*M
            vals=np.zeros(size)
            for start in range(0,size,2**17):
                end=min(start+2**17,size)
                vals[start:end]=self.pull(np.arange(start,end)/size,y)
            idx=np.arange(M//2+1,M+1)
            cosine=2*np.fft.rfft(vals).real[idx]/size
            coeff[idx]=cosine/(np.sqrt(y)*self.k(2*pi*y*idx))
        return coeff
    def mellin(self,order=240,at=1.):
        x,a=leggauss(order)
        u=(x+1)*1.35
        y=np.exp(u)
        n=np.arange(1,len(self.c)+1)
        kernel=K(self.t,2*pi*np.outer(y,n))@self.c
        wt=a*1.35*kernel*np.sqrt(y)
        def fun(g): return np.dot(wt,np.cos(g*u))
        grid=np.arange(.0,25,.01)
        ys=np.array([fun(g) for g in grid])
        roots=[brentq(fun,grid[j],grid[j+1],xtol=1.e-13) for j in np.where(ys[1:]*ys[:-1]<0)[0]]
        d=np.dot(wt,u*np.sinh((at-.5)*u))/np.dot(wt,np.cosh((at-.5)*u))
        log1=d+math.log(pi)-digamma((at+1j*self.t)/2).real
        fp=d-math.log(pi)+digamma(1j*self.t/2).real
        return np.array(roots),log1,fp
def run(level):
    from family import w
    from zeros import residue,residueoff
    F=even()
    print('spectral parameter',repr(F.t),'low collocation',F.c[:6],flush=True)
    v=F.coeff(level)
    print('first 10 FFT',v[1:11],flush=True)
    check(v)
    alt=F.coeff(min(14,level),21.)
    print('different-height max mismatch',max(abs(v[:len(alt)]-alt)))
    roots,d,fp=F.mellin()
    print('Lprime/L(1)',d,'predicted boundary',-d/(8*pi))
    print('sign changes',roots,'repeat error',max(abs(roots-F.mellin(290)[0])))
    print('B at zero',fp)
    pole_minus_one=F.mellin(at=-1.)[1]/2
    print("s=-1 residue",pole_minus_one)
    b=primepowers(v)
    q=np.where(b!=0)[0]
    R=np.array([residue(g) for g in roots])
    U=np.array([residueoff(g) for g in roots])
    print('X,axis_scaled,axis_residues,error,combined_scaled,combined_residues,error')
    for j in range(10,level):
        X=2**j
        a=q[q<=2*X]
        S=w(a/X)
        va=np.dot(b[a],S)/np.sqrt(X)
        full=(2*np.dot(b[a]/a,S**2)+d/(8*pi))*np.sqrt(X)+2*va
        phase=np.exp(1j*roots*np.log(X))
        # At 0 the even gamma factor is regular since t != 0.
        # Its first poles lie at s = +/- it. Include the corresponding trivial zeros.
        s=1j*F.t
        gamma_one=gamma((s+1)/2)/(2*pi)**(s+1)
        beta=(mp.zeta((s+1)/2,.25)-mp.zeta((s+1)/2,.75))/4**((s+1)/2)
        zero_axis=(fp/(4*np.sqrt(pi))-np.real(gamma_one*complex(mp.zeta(s+1))*X**s))/np.sqrt(X)
        zero_full=-2*np.real(gamma_one*complex(mp.zeta((s+1)/2)*beta)*X**s)/np.sqrt(X)
        u=2*np.real(phase@R)+zero_axis+pole_minus_one*X**(-1.5)
        z=2*np.real(phase@(U+2*R))+zero_full+pole_minus_one*X**(-1.5)
        print(X,va,u,va-u,full,z,full-z,flush=True)
    return v
if __name__=='__main__':
    v=run(int(sys.argv[1]) if len(sys.argv)>1 else 16)
    if len(sys.argv)>2:np.save(sys.argv[2],v)
