import numpy as np
from scipy.integrate import quad
import csv
from pathlib import Path
pi=np.pi
W0=1/(4*pi)
def W(x):
    if x<0.06:
        a=(1+2*sum(np.exp(-m*m/(4*x*x)) for m in range(1,8)))/(2*np.sqrt(pi))-x
    else:
        a=2*x*sum(np.exp(-4*pi*pi*m*m*x*x) for m in range(1,28))
    return a*a
fp=quad(lambda x:(W(x)-W0)/x,0,1,epsabs=1e-12)[0]+quad(lambda x:W(x)/x,1,np.inf)[0]
C=fp/2-np.euler_gamma/(8*pi)-(3+0.63)/48
print('finite part',fp,'predicted constant',C)
with open(Path(__file__).with_name('rank_one.csv')) as file:
    for row in csv.DictReader(file):
        r=int(row['r'])
        obs=float(row['r_times_error'])-np.log(r)/(16*pi)
        print(r,obs,obs-C)
