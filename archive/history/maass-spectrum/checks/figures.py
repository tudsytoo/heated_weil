"""Produce vector figures used by the research note from saved coefficients.
Usage: python figures.py path/to/odd.npy path/to/even.npy output_directory"""
from maass import first,Form,primepowers
from even import even
from zeros import residue,find_zeros
from family import w
from scipy.special import gamma
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys,os,mpmath as mp
import numpy as np
from pathlib import Path
pi=np.pi
navy='#112e47'; green='#007f78'; ochre='#ba5629'
plt.rcParams.update({'font.size':9,'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'pdf.fonttype':42})
def values(c,scales):
    b=primepowers(c)
    p=np.where(b!=0)[0]
    y=[]
    for X in scales:
        q=p[p<1.6*X]
        y.append(np.dot(b[q],w(q/X))/np.sqrt(X))
    return np.array(y)
def even_prediction(scales):
    f=even()
    roots,d,fp=f.mellin()
    pole=f.mellin(at=-1.)[1]/2
    phase=np.outer(np.log(scales),roots)
    terms=2*np.real(np.exp(1j*phase)@np.array([residue(g) for g in roots]))
    s=1j*f.t
    trig=gamma((s+1)/2)/(2*pi)**(s+1)*complex(mp.zeta(s+1))
    return terms+(fp/(4*np.sqrt(pi))-np.real(trig*scales**s))/np.sqrt(scales)+pole*scales**(-1.5)
def odd_prediction(scales):
    f=Form(*first())
    roots=find_zeros()
    phase=np.outer(np.log(scales),roots)
    terms=2*np.real(np.exp(1j*phase)@np.array([residue(g) for g in roots]))
    s=-1+1j*f.t
    pole=gamma((s+1)/2)/(2*pi)**(s+1)*complex(mp.zeta(s+1))
    extra=(f.logder(-1.)/2-np.real(pole*scales**(1j*f.t)))/scales**1.5
    return terms+residue(0).real-f.logder(0)/(4*np.sqrt(pi*scales))+extra
def style(ax):
    ax.grid(axis='y',color='#d7e3e5',linewidth=.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=5)
    ax.set_xlim(10,21)
    ax.set_xticks([10,12,14,16,18,20,21])
if __name__=='__main__':
    path=Path(sys.argv[3])
    x=np.linspace(10,21,221); X=2**x
    odd=values(np.load(sys.argv[1]),X); even_y=values(np.load(sys.argv[2]),X)
    yo=odd_prediction(X); ye=even_prediction(X)
    arr=np.stack([x,odd,yo,even_y,ye],axis=1)
    np.savetxt(path/'curves.csv',arr,delimiter=',',header='log2X,odd_prime_sum,odd_residues,even_prime_sum,even_residues')
    print('maximum absolute differences',abs(odd-yo).max(),abs(even_y-ye).max())
    fig,axs=plt.subplots(2,1,figsize=(6.8,5.1))
    for i,(ax,v,u,title) in enumerate(zip(axs,[odd,even_y],[yo,ye],['Odd form   /   t = 9.533695','Even form   /   t = 13.779751'])):
        style(ax)
        ax.set_title(title,loc='left',fontweight='bold',color=navy,fontsize=10,pad=12)
        if i==0:
            ax.axhline(residue(0).real,c=navy,ls='--',lw=1,label='Central residue')
            ax.set_ylim(-.1026,-.0898)
        ax.plot(x,u,c=green,lw=1.8,label='Residues')
        ax.scatter(x[::5],v[::5],s=16,facecolors='white',edgecolors=ochre,lw=.95,zorder=4,label='Prime sum')
        ax.legend(loc='lower right',frameon=False,ncol=3,fontsize=8,bbox_to_anchor=(1.02,1.00),handlelength=1.5)
    axs[1].set_xlabel('log₂ X     /     X is the prime scale')
    fig.subplots_adjust(hspace=.63,left=.13,right=.97,bottom=.12,top=.91)
    fig.savefig(path/'signals.pdf')
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(6.4,2.25))
    style(ax)
    ax.set_yscale('log')
    ax.plot(x,abs(odd-yo),lw=1.1,color=green,label='Odd')
    ax.plot(x,abs(even_y-ye),lw=1.1,color=ochre,label='Even')
    ax.set_ylim(1.e-14,1.e-7)
    ax.set_yticks([1.e-13,1.e-11,1.e-9,1.e-7])
    ax.legend(loc='upper left',ncol=2,frameon=False)
    ax.set_xlabel('log₂ X')
    fig.subplots_adjust(left=.11,right=.98,top=.94,bottom=.24)
    fig.savefig(path/'errors.pdf')
