"""Run with Python, numpy, scipy and matplotlib. Outputs next to this script."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, csv
from pathlib import Path
from scipy.optimize import brentq
import matplotlib.pyplot as plt
from matplotlib import font_manager
out=Path(__file__).resolve().parent
N=50
s,alpha=.06,.75
idx=np.arange(N)
I=np.eye(N)
r=np.ones(N)
def scan(sig):
    W=alpha*(np.exp(-(idx[:,None]-idx)**2/(4*sig**2))-I)
    lam=np.linalg.eigvalsh(W)[0]
    ps=1+s/lam
    # If x_i=0, subtract equation i from each other equation:
    # [sI+(1-p)(W_SS-1 W_iS)]x_S=0. Scan all roots before the PD limit.
    cand=[]
    for i in range(N//2): # mirror symmetry
        S=idx[idx!=i]
        z=np.linalg.eigvals(W[np.ix_(S,S)]-W[i,S])
        cand.extend(1+s/z.real[(abs(z.imag)<1e-9)&(z.real<lam-1e-10)])
    p0=max(cand)
    def x(p):return np.linalg.solve(s*I+(1-p)*W,r)
    h=min(1e-6,(p0-ps)/3)
    p=brentq(lambda t:min(x(t)),p0-h,p0+h,xtol=1e-14)
    assert abs(p-p0)<1e-9 and min(x(p+h))>0 and min(x(p-h))<0
    y=x(p)
    R=idx[abs(y)<1e-7]
    assert len(R)==2 and R.sum()==N-1
    S=idx[y>=1e-7]
    def invasion(t):
        A=s*I+(1-t)*W
        b=np.linalg.solve(A[np.ix_(S,S)],r[S])
        assert min(b)>0
        return 1-A[R[0],S]@b
    h=min(h,1e-9)
    assert invasion(p+h)>0>invasion(p-h)
    return sig,lam,ps,1-s/alpha,p,p-ps,100*(p-ps)/p,100*(p-ps)/(1-p),R[0]+1,R[1]+1
rows=[scan(j/20) for j in range(10,601)]
with open(out/'competition_sigma.csv','w',newline='',encoding='utf-8-sig') as f:
    wr=csv.writer(f)
    wr.writerow('sigma lambda_min p_spectral p_constant p_first gap relative_p_percent relative_1_minus_p_percent species_i species_j'.split())
    wr.writerows(rows)
print(max(rows,key=lambda row:row[5]))
a=np.array(rows)
for name in ['Microsoft YaHei','SimHei','Noto Sans CJK SC']:
    if name in {i.name for i in font_manager.fontManager.ttflist}:
        plt.rcParams['font.sans-serif']=[name];break
fig,axes=plt.subplots(1,2,figsize=(11,4.35),layout='constrained')
for ax in axes:
    ax.set_xlim(0,30)
    ax.grid(axis='y',color='#dde7eb')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=6,colors='#39536a')
    ax.set_xlabel('生态位宽度 σ')
    ax.axvline(6,ls=':',color='#7c92a0')
for ax,k,title in zip(axes,[4,5],['临界参数 p','两者之差  ·  首次灭绝边界 − 谱预测']):
    ax.set_title(title,loc='left',color='#19354a',pad=14)
    ax.plot(a[:,0],a[:,k],color='#007e74',lw=2.3,label='首次灭绝边界')
    for j in [110,a[:,5].argmax()]:
        u,v=a[j,[0,k]]
        ax.scatter(u,v,color='#007e74',s=32,zorder=3)
        ax.annotate(f'σ={u:g}   {v:.5f}',(u,v),xytext=(0,10),textcoords='offset points',ha='center',color='#00645b',fontsize=9)
axes[0].set_ylim(.88,1)
axes[0].plot(a[:,0],a[:,2],color='#c35122',ls='--',lw=2,label='有限矩阵谱预测')
axes[0].legend(loc='lower right',frameon=False)
axes[1].set_ylim(0,.071)
axes[1].fill_between(a[:,0],0,a[:,5],color='#007e74',alpha=.09)
fig.savefig(out/'competition_sigma.png',dpi=150)
