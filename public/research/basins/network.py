import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
n=50
def run(a,ru,u,v=.20,end=3200,tol=1e-10):
    i=np.arange(n)
    K=np.exp(-(i[:,None]-i)**2/(4*a*a))
    def h(s): return s/(1+.5*s)
    def rates(t,z):
        x,y=np.exp(z).reshape(2,n)
        kx=K@x
        s12=.35*(K@y)
        return np.concatenate((ru+h(.95*(kx-x)+s12)-.62*s12-x-.8*x*x,
                        .05*(-.15+h(.55*kx)-y)))
    def peak(t,z):return rates(t,z)[24]
    peak.direction=-1
    init=np.log(np.repeat([u,v],n))
    sol=solve_ivp(rates,(0,end),init,method='DOP853',rtol=tol,atol=tol*.01,
                  dense_output=True,max_step=3,events=peak)
    assert sol.success
    return sol

out=Path(__file__).resolve().parent
def mean(z):
    return z.reshape(2,n,-1).mean(axis=1)
def monitor(a,ru,u,end,tol):
    r=run(a,ru,u,end=end,tol=tol)
    print(a,ru,u,'final guild maxima',np.exp(r.y[:,-1]).reshape(2,n).max(1))
    return r
for u in [.05,.06]:
    monitor(2,-.2168,u,4000,1e-10)
A=monitor(2.56,-.15,.01,4000,1e-10)
def cyclecheck(tol):
    r=monitor(2.56,-.15,.02,12000,tol)
    times=r.t_events[0][-11:]
    periods=np.diff(times)
    print('period',periods.mean(),'spread',np.ptp(periods))
    cycles=np.array([np.exp(r.sol(np.linspace(l,h,501))) for l,h in zip(times[:-1],times[1:])])
    print('max cycle difference',abs(np.diff(cycles,axis=0)).max())
    print('minimum abundance',cycles.min(),'min amplitude',np.ptp(cycles[-1],axis=1).min())
    print('guild means min,max',mean(cycles[-1]).min(1),mean(cycles[-1]).max(1))
    return r
B=cyclecheck(1e-10)
cyclecheck(1e-11)

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#94a5ad','text.color':'#142f46','axes.labelcolor':'#142f46','xtick.color':'#142f46','ytick.color':'#142f46'})
fig,axs=plt.subplots(2,2,figsize=(12,6.3),sharex='col',sharey='row',gridspec_kw={'width_ratios':[1.35,1]})
fig.subplots_adjust(left=.088,right=.97,bottom=.12,top=.74,wspace=.1,hspace=.2)
fig.text(.05,.908,'100 维原网络   /   只改变植物初始丰度',weight='bold',fontsize=19)
fig.text(.05,.847,r'$a=2.56,\quad r_u=-0.15,\quad y_k(0)=0.20$')
fig.text(.42,.847,'蓝色为植物，橙色为传粉者。细线代表各物种，粗线代表组内平均。',fontsize=10)
axs[0,0].set_title('从初始状态出发',pad=9)
axs[0,1].set_title('长期状态',pad=9)
for row,(r,name) in enumerate([(A,'A'),(B,'B')]):
    times=np.r_[np.arange(0,600,.25),np.arange(r.t[-1]-350,r.t[-1]+.1,.25)]
    vals=np.exp(r.sol(times))
    header='time,'+','.join([f'{g}{j+1}' for g in ['x','y'] for j in range(n)])
    np.savetxt(out/f'network_{name}.csv.gz',np.column_stack([times,vals.T]),header=header,comments='',delimiter=',',fmt='%.11g')
    for col,sl in enumerate([slice(0,2400),slice(2400,None)]):
        ax=axs[row,col]
        t=times[sl]
        for y,color in zip(np.split(vals[:,sl],2),['#0066a0','#ce590f']):
            ax.plot(t,y.T,color=color,alpha=.10,lw=.55)
            ax.plot(t,y.mean(0),color=color,lw=2)
        ax.set(xlim=(t[0],t[-1]),ylim=(-.02,max(.63,vals.max()*1.1)))
        ax.grid(color='#e5eaee')
        ax.set_axisbelow(True)
        if col==0: ax.set_ylabel(name+'   '+r'$x_i(0)=$'+['0.01','0.02'][row]+'\n丰度')
        if row: ax.set_xlabel('时间  $t$')
        if col: ax.set_xticks(np.arange(t[0],t[-1]+1,70))
axs[0,1].text(.5,.48,'全部趋于灭绝',ha='center',transform=axs[0,1].transAxes)
axs[1,1].text(.5,.87,'持续振荡   T ≈ 87.63',ha='center',transform=axs[1,1].transAxes)
fig.savefig(out/'network.png',dpi=190)

