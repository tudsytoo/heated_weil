"""Independent quadratures for the sign-changing and nonnegative sides
of the scale-average identity. The variable y is 8*pi^2 times the scale x."""
import mpmath as m
m.mp.dps=27
def test(t,y,n):
    t=m.mpf(t); y=m.mpf(y)
    # log v in [-8,6]: omitted tails decay exponentially in v or y/v
    # for all specified y. The boundaries are checked by repeating.
    def integrate(lo,hi,N):
        u1=u2=m.mpf('0')
        step=m.mpf(hi-lo)/N
        for j in range(N):
            v=m.exp(lo+(j+m.mpf('.5'))*step)
            u1+=m.besselk(1j*t,y/v).real*m.besselk(0,v)
            u2+=m.exp(-v)*m.besselk(.5j*t,y/(2*v)).real**2/2
        return step*u1,step*u2
    a,b=integrate(-8,6,n)
    c,d=integrate(-9,7,2*n)
    assert min(a,b,c,d)>0
    err=max(abs(z-c)/c for z in [a,b,d])
    print(t,y,m.nstr(c,14),m.nstr(d,14),m.nstr(err,6),flush=True)
    assert err<m.mpf('1e-9')
if __name__=='__main__':
    for t in ['0','2.3','9.533695261353559','13.779751351823435']:
        for y in ['0.125','1','8']:test(t,y,256)
