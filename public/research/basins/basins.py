import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
n,a,ru,rv,q,eta,cu,b22,eps=50,2.,-.2168,-.15,.5,.62,.8,1.,.05
i=np.arange(n)
S=np.exp(-((i[:,None]-i)**2)/(4*a*a)).sum()/n
B,C,D=.95*(S-1),.35*S,.55*S
def h(x): return x/(1+q*x)
# Log coordinates preserve positivity as abundances approach zero.
def rhs(t,z):
    u,v=np.exp(z)
    return np.array([F(u,v),eps*(V(u)-v)])

from scipy.optimize import brentq
def V(u):return rv+h(D*u)
def F(u,v):return ru+h(B*u+C*v)-eta*C*v-u-cu*u*u
def fun(t,y):
    u,v=y
    return np.array([u*F(u,v),eps*v*(V(u)-v)])
def root(a,b):return brentq(lambda u:F(u,V(u)),a,b)
s=root(.043,.1)
e=root(.1,.4)
v=V(s)
p=(1+q*(B*s+C*v))**-2
J=np.array([[s*(B*p-1-2*cu*s),s*C*(p-eta)],[eps*v*D/(1+q*D*s)**2,-eps*v]])
w,P=np.linalg.eig(J)
d=P[:,w.argmin()]
d*=np.sign(d[1])
print(B,C,D,s,v,e,V(e),w,d,np.roots([-cu,eta*B-1,ru+(1-np.sqrt(eta))**2/q]))
def stop(t,y):return max(y)-10
stop.terminal=True
def branch(k):
    return solve_ivp(fun,(0,-15500),[s,v]+k*1e-8*d,events=stop,rtol=1e-11,atol=1e-14,max_step=4,method='DOP853',dense_output=True)

from matplotlib.path import Path as Polygon
out=Path(__file__).resolve().parent
lo,hi=branch(-1),branch(1)
def sample(r):
    return r.sol(np.linspace(r.t[:-1],r.t[1:],10,endpoint=False).T.ravel()).T
line=np.vstack([sample(lo)[::-1],[s,v],sample(hi),hi.y[:,-1]])
np.savetxt(out/'boundary.csv',line,delimiter=',',header='u,v',comments='')
area=Polygon(np.vstack([line,[10,0],line[0]]))
for b in [.1,.2,.3,.35,.4]:
    y=hi.y[1]-b
    print(b,[float(hi.sol(brentq(lambda t:hi.sol(t)[1]-b,hi.t[j+1],hi.t[j]))[0]) for j in np.where(y[1:]*y[:-1]<0)[0]])
def peak(t,z):return rhs(t,z)[0]
peak.direction=-1
for start in [(.05859,.2),(.05860,.2),(.15,.4),(.2,.4),(.3,.4),(.06,.2)]:
    r=solve_ivp(rhs,(0,2400),np.log(start),rtol=1e-11,atol=1e-13,method='DOP853',events=peak,dense_output=True,max_step=2)
    print(start,np.exp(r.y[:,-1]),np.diff(r.t_events[0])[-2:])
cycle=np.exp(r.sol(np.linspace(*r.t_events[0][-2:],1200)))
# Independent forward checks on a grid using vectorized RK4 in log coordinates.
x,y=np.meshgrid(np.linspace(.005,.995,100),np.linspace(.005,.595,60))
pts=np.c_[x.ravel(),y.ravel()]
expected=area.contains_points(pts)
z=np.log(pts.T)
mn=np.ones(len(pts))*10
mx=np.zeros(len(pts))
dt=.25
for j in range(5600):
    k1=rhs(0,z)
    k2=rhs(0,z+dt*k1/2)
    k3=rhs(0,z+dt*k2/2)
    k4=rhs(0,z+dt*k3)
    z+=dt*(k1+2*k2+2*k3+k4)/6
    if j>=4800:
        u=np.exp(z[0])
        mn=np.minimum(mn,u)
        mx=np.maximum(mx,u)
osc=(abs(mn-.08485134)<.001)&(abs(mx-.38610626)<.001)
dead=(mx<.001)&(np.exp(z[1])<.001)
print('grid',osc.sum(),dead.sum(),'disagreements',np.sum(~np.where(expected,osc,dead)))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#6f8190','text.color':'#19344a','axes.labelcolor':'#19344a','xtick.color':'#19344a','ytick.color':'#19344a'})
fig,(ax,zoom)=plt.subplots(1,2,figsize=(12,5.6),gridspec_kw={'width_ratios':[1.6,1]})
fig.subplots_adjust(left=.075,right=.97,bottom=.14,top=.755,wspace=.26)
fig.text(.055,.91,'同一组参数下，哪些初值能维持振荡？',weight='bold',fontsize=19)
fig.text(.055,.829,'橙色区域  ·  走向灭绝',color='#ac421f')
fig.text(.265,.829,'青色区域  ·  趋向极限环',color='#006c62')
fig.text(.50,.829,'深蓝线  ·  吸引域边界',color='#16355e')
fig.text(.718,.829,'紫色虚线  ·  稳定极限环',color='#792e9c')
for g in (ax,zoom):
    g.set_facecolor('#ffe4cf')
    g.fill(*area.vertices.T,color='#b9e6dd')
    g.plot(*line.T,color='#16355e',lw=2)
    g.plot(*cycle,'--',color='#792e9c',lw=1.65)
    g.set_xlabel('植物初始丰度  $u_0$')
    g.grid(color='white',alpha=.6)
ax.set(xlim=(0,1),ylim=(0,.6),ylabel='传粉者初始丰度  $v_0$')
ax.scatter(s,v,c='#16355e',marker='D',s=35,zorder=4)
ax.annotate('鞍点',(s,v),xytext=(12,-3),textcoords='offset points')
ax.scatter(e,V(e),c='#792e9c',s=18)
ax.text(.58,.47,'灭绝',color='#ac421f',fontsize=15,weight='bold')
ax.text(.52,.145,'持续振荡',color='#006c62',fontsize=15,weight='bold')
ax.add_patch(plt.Rectangle((.12,.37),.21,.06,ec='#364953',fc='none',lw=1,ls=':'))
zoom.set(xlim=(.12,.33),ylim=(.37,.43),xticks=[.15,.2,.25,.3])
zoom.set_title('局部放大   /   固定 $v_0=0.40$',fontsize=11,pad=9)
zoom.axhline(.4,ls=':',color='#333333')
for x,label,col in [(.15,'灭绝','#ac421f'),(.2,'振荡','#006c62'),(.3,'灭绝','#ac421f')]:
    zoom.scatter(x,.4,c=col,s=60,edgecolors='white',zorder=6)
    zoom.text(x,.406,label,ha='center',color=col,weight='bold')
fig.savefig(out/'basins.png',dpi=190)

