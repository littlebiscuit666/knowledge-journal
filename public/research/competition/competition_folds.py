import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
i=np.arange(1,51);W=.75*(np.exp(-(i[:,None]-i)**2/144)-np.eye(50))
f=lambda x:.001/x+.95+.065*x-.05*x*x
g=lambda x:x/(1+.4*x)
q=lambda x:(.001/x**2-.065+.1*x)*(1+.4*x)**2
from scipy.optimize import root
from competition_verify import centers
def F(x,p):return f(x)-(1-p)*W@g(x)
def H(x,p):return np.diag(q(x))+(1-p)*W
def aug(z):
 x,p,v=z[:50],z[50],z[51:]
 return np.r_[F(x,p),H(x,p)@v,v@v-1]
print('bracket_upper p_fold residual min_x first_three_H_eigenvalues transversality potential_cubic largest_mode_index')
for y in centers:
 y=np.array(y,float);x=y/(1-.4*y)
 for p in np.arange(.8001,1,.0001):
  o=root(F,x,args=(p,),jac=lambda x,p:-H(x,p)/(1+.4*x)**2,tol=1e-11)
  if max(abs(o.fun))>1e-8 or max(abs(o.x-x))>.13 or min(np.linalg.eigvalsh(H(o.x,p)))<0:break
  x=o.x
 z=root(aug,np.r_[x,p,np.linalg.eigh(H(x,p))[1][:,0]],tol=1e-11)
 x,P,v=z.x[:50],z.x[50],z.x[51:]
 qp=(-.002/x**3+.1)*(1+.4*x)**2+.8*(.001/x**2-.065+.1*x)*(1+.4*x)
 print(p,P,max(abs(z.fun)),x.min(),np.linalg.eigvalsh(H(x,P))[:3],v@(W@g(x)),sum(v**3*qp*(1+.4*x)**2),np.argmax(abs(v))+1)

