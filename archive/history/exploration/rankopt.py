s=open("gopt.py").read().replace('2*((B+b)/3+2*c+.6*(2*c*b+.5))','2*(B/3+(b/3 if 1 not in W else 0)+(2*c if 3 not in W else 0)+(.6*(2*c*b+.5) if 2 not in W else 0))').replace('print(r.x,r.fun,fun(np.round(r.x,3)))','print(W,np.round(r.x,3),-r.fun,round(r.x[4]/(-r.fun),3))')
for W in [[1],[2],[3],[2,3],[1,2,3]]:exec(s)
