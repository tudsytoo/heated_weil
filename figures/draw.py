"""Run inside figures/ with Python 3, matplotlib and numpy. All coordinates schematic except reported data."""
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc,Rectangle
import numpy as np
mpl.rcParams.update({'pdf.fonttype':42,'svg.hashsalt':'heat','font.family':'DejaVu Sans','mathtext.fontset':'dejavusans'})
ink,blue,warm,grey,ice='#12354b','#007973','#bc4a19','#455e6b','#d9eae9'
def sheet(h):
 global fig,a
 fig,a=plt.subplots(figsize=(9,h/10))
 fig.subplots_adjust(0,0,1,1)
 a.set(xlim=(0,90),ylim=(0,h),aspect='equal')
 a.axis('off')
def txt(x,y,s,size=12,c=ink,b=False,align='center'):
 a.text(x,y,s,ha=align,va='center',color=c,weight='bold' if b else 'normal',size=size)
def line(x,y,u,v,c=ink,lw=1.5,ls='-'):
 a.plot([x,u],[y,v],c=c,lw=lw,ls=ls,solid_capstyle='round')
def dot(x,y,r,c=blue):
 a.add_patch(Circle((x,y),r,fc=c,ec='white',lw=1.1,zorder=5))
def arrow(x,y,u,v,c=blue):
 a.annotate('',(u,v),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=2,mutation_scale=15))
def save(name,web=False):
 fig.savefig(name+'.pdf',metadata={'CreationDate':None})
 if web: fig.savefig(name+'.svg',metadata={'Date':None})
 plt.close(fig)
def ring(x,y,r):
 a.add_patch(Circle((x,y),r,fill=False,lw=3,ec=ink))
sheet(43)
for j,(x,label) in enumerate([(12,'Leak on right'),(34,'Leak on left'),(56,'At the leak'),(78,'Opposite the leak')]):
 y=22
 ring(x,y,7)
 t=180*(j%2)
 a.add_patch(Arc((x,y),14,14,theta1=t-19,theta2=t+19,lw=10,color=warm))
 if j<2: line(x,12.5,x,31,grey,1.1,'--')
 dot(x+7*(j>=2),y+7*(j<2),1.05)
 txt(x,10,label,12)
line(45,6,45,40,ice,2)
txt(23,37,'1   Same return curve',14,ink,True)
txt(67,37,'2   Move a quarter turn',14,ink,True)
dot(23,3,1);txt(25,3,'Source + sensor',11,ink,False,'left')
line(53,3,56,3,warm,6);txt(58,3,'Loss patch',11,ink,False,'left')
save('reflection',True)
sheet(27)
for x,n in [(10,2),(30,50)]:
 ring(x,14,6.8)
 for t in ([0,np.pi/np.sqrt(2)] if n==2 else np.arange(n)*np.pi/25):
  dot(x+6.8*np.cos(t),14+6.8*np.sin(t),.96 if n==2 else .43, warm if n==2 else blue)
 txt(x,3.5,'2 sites × 25 times' if n==2 else '50 sites × 1 time',11,ink,True)
txt(65,24,'Weakest response   /   25 modes',12,ink,True)
X=lambda e:47+4*(e+12)
for e in [-12,-9,-6,-3]:
 line(X(e),6,X(e),21,ice)
 txt(X(e),3.5,'$10^{'+str(e)+'}$',11)
for y,v,c,s in [(17,4.874e-12,warm,'Two sites'),(10,2.2779e-3,blue,'Grid')]:
 x=X(np.log10(v))
 line(47,y,x,y,c,2);dot(x,y,.85,c)
 txt(x+2 if y==17 else x-2,y+2,s,11,c,True,'left' if y==17 else 'right')
save('sampling',True)
sheet(30)
for j in range(3):
 x=4+j*30
 for flip in ([False],[True],[False,True])[j]:
  t=np.linspace(0,20,401)
  z=20-t if flip else t
  a.fill_between(x+t,5+np.clip(z-2,0,20),5+np.clip(z+2,0,20),color=warm if flip else blue,alpha=.49)
  line(x,25 if flip else 5,x+20,5 if flip else 25,warm if flip else blue,1.4,'--' if flip else '-')
 a.add_patch(Rectangle((x,5),20,20,ec=ink,fill=False))
 txt(x-1.7,15,'$t$');txt(x+10,3,'$s$')
 txt(x+10,28,['Same direction','Reversed direction','Overlap of order $L^2$'][j],12,ink,True)
save('diagonals',True)
sheet(25)
for j in range(2):
 x=17+j*55
 txt(x,22,[r'$M_+:\ (s_1,s_2)$',r'$M_-:\ (s_1,s_2^{-1})$'][j],14,ink,True)
 for i in range(3):
  for k in range(3):
   dot(x+6*(i-1),4+6*k,1 if k==(i if not j else -i)%3 else .57, (blue if not j else warm) if k==(i if not j else -i)%3 else '#b3c8cc')
  txt(x+6*(i-1),1,str(i),10)
  txt(x-9,4+6*i,str(i),10)
txt(44,16,'Common cover',12,ink,True);txt(44,11,'$S_1 \\,\\times\\, S_2$',16)
arrow(39,9,28,6);arrow(49,9,60,6,warm)
save('gluings')
sheet(15)
txt(12,10.5,'Moment degree',11,ink,True)
txt(12,4.5,'$D_{16}^+$ vs. $E_8\\oplus E_8$',12)
for i in range(5):
 x=31+12*i
 a.add_patch(Rectangle((x-5,1),10,13,fc=ice if i<4 else '#ffead9'))
 txt(x,10.5,str(i+1),12)
 txt(x,4.6,'=' if i<4 else '>',19,blue if i<4 else warm,True)
save('moments',True)
sheet(19)
for x,s in [(9,r'$\gamma^{-1}\tilde x$'),(45,r'$\tilde x$'),(81,r'$\gamma\tilde x$')]:
 dot(x,8,1);txt(x,4,s,14)
line(9,8,81,8,ink)
arrow(38,8,21,8,warm);arrow(52,8,69,8)
txt(26,14,r'Reverse  $-\int A$',13,warm,True)
txt(64,14,r'Forward  $+\int A$',13,blue,True)
save('lifts')
sheet(22)
txt(20,16,'Lower limiting depth',12,ink,True)
txt(20,7,'Conditional tests',12,ink,True)
for y,e,c in [(16,.348,blue),(7,.420,warm)]:
 line(42,y,85,y,ice,2)
 x=42+e*90
 line(42,y,x,y,c,3)
 txt(x,y+3,f'{e:.3f}',11,c,True);dot(x,y,.75,c)
txt(42,3,'0',10);txt(63,2.5,r'Depth  $(1-\beta)\log|\gamma|$',11)
save('depth',True)
sheet(17)
for j in range(4):
 x=9+j*24
 dot(x,7,1);txt(x,3,'$X_'+str(j)+'$',12)
 if j<3:
  arrow(x+2,7,x+22,7)
  txt(x+12,12,'$U_'+str(j+1)+' = X_'+str(j+1)+' - X_'+str(j)+'$',12)
save('increments')
sheet(20)
for x in [19,70]:
 for i in range(3):
  for j in range(3):
   a.add_patch(Rectangle((x+4*(i-1)-2,10+4*(j-1)-2),4,4,fc=ice if i!=j else blue,ec='white'))
 for i in range(3):
  txt(x+4*(i-1),18,'$x_'+str(i+1)+'$',10)
  txt(x-8.5,14-4*i,'$x_'+str(i+1)+'$',10)
 txt(x,1.8,'$K_{t_1}$' if x==19 else '$K_{t_2}$',12)
txt(45,12,'Same ordered tuple',12,ink,True);txt(45,7,'Two heat times',11)
save('tuples')
