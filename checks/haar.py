"""Independent SU(3) torus quadrature against VI's four-shift identity."""
import numpy as np

def exact(x,z,y,w):
    d,e=1-y**3,1-w**3
    a,b=-y*e-w*d,y*y*e+w*w*d
    aa,ab,bb=y*w,-y*w*(y+w),y*y*w*w
    return (d*e+ab+(b+aa)*(x+z)+(a+bb)*x*z
            +aa*(x*z)**2+bb*(x*x+x*z+z*z)+ab*x*z*(x+z))

def quadrature(x,z,y,w,n=48):
    grid=np.exp(2j*np.pi*np.arange(n)/n)
    u,v=np.meshgrid(grid,grid)
    t=1/(u*v)
    density=abs((u-v)*(v-t)*(t-u))**2/6
    def det(a):
        return (1-a*u)*(1-a*v)*(1-a*t)
    return np.mean(density*det(y)*det(w)/(det(x)*det(z)))

for args in [(0,0,.2,.2),(.2,.3,.2,.3),(.13+.1j,.31,-.2j,.4),(.2,0,.3,0)]:
    expected=exact(*args)
    observed=quadrature(*args)
    print(args,expected,observed)
    assert abs(expected-observed)<1e-12

