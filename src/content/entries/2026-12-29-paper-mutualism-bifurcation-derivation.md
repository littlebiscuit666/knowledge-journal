---
title: 互惠网络临界条件解析推导：从三维余弦降维方程到整体崩溃临界点
date: 2026-12-29
category: 论文
tags: [解析推导, 鞍结分岔, 稳定性, 互惠网络, 临界点, Toeplitz]
draft: false
---

# 互惠网络临界条件解析推导：从三维余弦降维方程到整体崩溃临界点

> 2026-12-29 理论推导，系列第三篇（前两篇：[论文框架重梳](/entries/2026-12-29-paper-cosine-reduction-bifurcation-framework/)、[降维已闭合](/entries/2026-12-29-paper-3d-ode-closed-jacobian-progress/)）。正式开始理论推导：先不考虑绘图、数值模拟和论文写作，也不改变已经建立的降维方法。集中研究一个问题——**对于具有 Toeplitz 生态位结构的互惠网络，能否从三维余弦降维方程出发，解析推导生态系统从稳定共存到整体崩溃的临界条件？** 尽量保留原始模型的生态学意义，并区分哪些结果能够严格解析得到，哪些结果目前只能得到隐式表达式。

---

# 一、原始互惠网络动力学模型

沿用之前建立的专性互惠网络（obligate mutualism）模型。

$$
\boxed{\frac{\mathrm{d}x_i}{\mathrm{d}t}=x_i\left[-m_i-s_ix_i+(1-p)\sum_{j=1}^{S}W_{ij}\frac{x_j}{1+hx_j}\right]}\tag{1}
$$

其中 $i=1,\ldots,S$，原来的网络取 $S=50$。

| 参数 | 生态学意义 |
|---|---|
| $x_i$ | 第 $i$ 个物种的丰度 |
| $m_i>0$ | 物种自身死亡率 |
| $s_i>0$ | 种内竞争强度 |
| $h>0$ | 互惠作用的饱和系数 |
| $W_{ij}\geq0$ | 物种 $j$ 对物种 $i$ 的互惠作用 |
| $p\in[0,1]$ | 网络退化程度 |

互惠作用矩阵仍然采用原来的非对称 Toeplitz 结构。

$$
W_{ij}=\frac{\gamma}{\bar d_K}\begin{cases}(1+\alpha)K_{ij},&j>i,\\(1-\alpha)K_{ij},&j<i,\\0,&j=i,\end{cases}
$$

其中

$$
K_{ij}=\exp\left[-\frac{(i-j)^2}{4\sigma^2}\right].
$$

为了简化后续推导，定义

$$
\mu=1-p,\qquad g(x)=\frac{x}{1+hx}.
$$

因此 $\mu$ 表示剩余互惠强度，网络退化过程中 $\mu$ 逐渐减小。

这里先研究连续退化参数。随机断连情况下，$\mu W$ 对应随机交互矩阵的期望，单次随机断连的临界点还需要另行讨论。

---

# 二、从已经得到的三维 ODE 方程出发

## 2.1 三维余弦基

定义

$$
\theta_i=\frac{\pi(i-\frac12)}{S},
$$

以及三个正交归一化的余弦基向量

$$
\phi_0(i)=\frac{1}{\sqrt S},
$$

$$
\phi_1(i)=\sqrt{\frac2S}\cos\theta_i,
$$

$$
\phi_2(i)=\sqrt{\frac2S}\cos2\theta_i.
$$

构造投影矩阵

$$
Q=\begin{pmatrix}\phi_0(1)&\phi_1(1)&\phi_2(1)\\\phi_0(2)&\phi_1(2)&\phi_2(2)\\\vdots&\vdots&\vdots\\\phi_0(S)&\phi_1(S)&\phi_2(S)\end{pmatrix},
$$

满足

$$
Q^\top Q=I_3.
$$

令

$$
\mathbf{z}=\begin{pmatrix}z_0\\z_1\\z_2\end{pmatrix}.
$$

物种丰度通过三个变量重构。

$$
\boxed{X_i=\frac{z_0}{\sqrt S}+\sqrt{\frac2S}z_1\cos\theta_i+\sqrt{\frac2S}z_2\cos2\theta_i}\tag{2}
$$

即

$$
\mathbf{X}=Q\mathbf{z}.
$$

以下首先研究所有物种丰度均为正的区域，即

$$
\Omega_+=\{\mathbf{z}\in\mathbb{R}^3:Q\mathbf{z}>0\}.
$$

这样就可以直接使用光滑动力系统的稳定性和分岔理论，无须在推导过程中处理非负截断。

## 2.2 三维动力学方程

定义物种的净增长率

$$
B_i(\mathbf{z},\mu)=-m_i-s_iX_i+\mu\sum_{j=1}^{S}W_{ij}\frac{X_j}{1+hX_j}.
$$

之前得到的三维方程可以写成

$$
\boxed{\begin{aligned}\dot z_0&=\sum_{i=1}^{S}\phi_0(i)X_iB_i,\\\dot z_1&=\sum_{i=1}^{S}\phi_1(i)X_iB_i,\\\dot z_2&=\sum_{i=1}^{S}\phi_2(i)X_iB_i.\end{aligned}}\tag{3}
$$

简记为

$$
\boxed{\dot{\mathbf{z}}=\mathbf{G}(\mathbf{z},\mu).}\tag{4}
$$

接下来的所有分析，都直接从这个三维系统出发。

---

# 三、平衡点分析

令

$$
\dot z_0=\dot z_1=\dot z_2=0.
$$

那么平衡点满足

$$
\begin{cases}G_0(z_0,z_1,z_2,\mu)=0,\\G_1(z_0,z_1,z_2,\mu)=0,\\G_2(z_0,z_1,z_2,\mu)=0.\end{cases}\tag{5}
$$

首先研究两类平衡点。

- 全部物种灭绝平衡点；
- 全部物种共存平衡点。

部分灭绝平衡点涉及可行域边界，后面单独分析。

## 3.1 全部灭绝平衡点

显然，当

$$
z_0=z_1=z_2=0
$$

时，

$$
X_i=0,\qquad i=1,\ldots,S.
$$

因此

$$
\boxed{E_0=(0,0,0)}\tag{6}
$$

始终是三维系统的一个平衡点，且与网络退化程度无关。

这个结果十分重要，因为它说明无论互惠作用多强，全部灭绝状态始终存在。

但是它是否稳定，还需要通过雅可比矩阵判断。

## 3.2 正平衡点

对于全部共存平衡点 $E_+$，有

$$
X_i^*>0,\qquad i=1,\ldots,S.
$$

代入方程（3），得到

$$
\sum_i\phi_k(i)X_i^*\left[-m_i-s_iX_i^*+\mu\sum_jW_{ij}\frac{X_j^*}{1+hX_j^*}\right]=0,
$$

其中 $k=0,1,2$。

为了进一步解析化，定义

$$
D_k(\mathbf{z})=\sum_i\phi_k(i)X_i(m_i+s_iX_i),
$$

以及

$$
M_k(\mathbf{z})=\sum_{i,j}\phi_k(i)X_iW_{ij}\frac{X_j}{1+hX_j}.
$$

于是三维方程可以重新写成

$$
\boxed{\begin{aligned}\dot z_0&=-D_0+\mu M_0,\\\dot z_1&=-D_1+\mu M_1,\\\dot z_2&=-D_2+\mu M_2.\end{aligned}}\tag{7}
$$

注意，这一步没有引入任何新的近似。

在正平衡点处，

$$
\begin{cases}D_0=\mu M_0,\\D_1=\mu M_1,\\D_2=\mu M_2.\end{cases}\tag{8}
$$

由于 $X_i>0$，并且网络存在互惠连接，所以 $M_0>0$。

因此可以直接解出

$$
\boxed{\mu=\frac{D_0(\mathbf{z})}{M_0(\mathbf{z})}}\tag{9}
$$

进一步展开，

$$
\boxed{\mu=\frac{\displaystyle\sum_i X_i(m_i+s_iX_i)}{\displaystyle\sum_{i,j}X_iW_{ij}\frac{X_j}{1+hX_j}}.}\tag{10}
$$

从而得到网络退化参数

$$
\boxed{p=1-\frac{\displaystyle\sum_i X_i(m_i+s_iX_i)}{\displaystyle\sum_{i,j}X_iW_{ij}\frac{X_j}{1+hX_j}}.}\tag{11}
$$

这个公式已经具有非常直观的生态学解释。

分子表示整个生态系统的死亡和种内竞争损失，分母表示未退化网络在当前丰度分布下能够提供的互惠收益。

**平衡点对应互惠收益恰好补偿群落损失的状态。**

---

# 四、进一步消去分岔参数

这里可以对原来的三维系统进行一个很有价值的理论处理。

将方程（9）代入其余两个平衡方程，得到

$$
D_1M_0-D_0M_1=0,
$$

$$
D_2M_0-D_0M_2=0.
$$

定义

$$
H_1(\mathbf{z})=D_1M_0-D_0M_1,
$$

$$
H_2(\mathbf{z})=D_2M_0-D_0M_2.
$$

则所有正平衡点都满足

$$
\boxed{\begin{cases}H_1(z_0,z_1,z_2)=0,\\H_2(z_0,z_1,z_2)=0.\end{cases}}\tag{12}
$$

这里已经消去了参数 $\mu$。

在通常的正则条件下，三维空间中的两个曲面相交形成一条曲线。记为

$$
\mathcal{C}=\{\mathbf{z}\in\Omega_+:H_1(\mathbf{z})=H_2(\mathbf{z})=0\}.
$$

这条曲线就是降维系统的候选正平衡分支。

而分支上每一点对应的网络退化程度，由

$$
p(\mathbf{z})=1-\frac{D_0}{M_0}
$$

直接给出。

这意味着，我们可以将寻找临界点的问题转化成一个几何问题。

> 在三维正平衡曲线上，寻找网络退化参数 $p$ 的极值点。

对于鞍结型崩溃，这正是我们所需要的结构。

---

# 五、雅可比矩阵与稳定性分析

现在开始严格推导三维系统的稳定性条件。

## 5.1 雅可比矩阵

已知

$$
G_k=\sum_i\phi_k(i)X_iB_i.
$$

因为

$$
\frac{\partial X_i}{\partial z_l}=\phi_l(i),
$$

并且

$$
g'(X_j)=\frac{1}{(1+hX_j)^2},
$$

所以

$$
\frac{\partial B_i}{\partial z_l}=-s_i\phi_l(i)+\mu\sum_jW_{ij}\frac{\phi_l(j)}{(1+hX_j)^2}.
$$

根据乘积求导法则，

$$
\frac{\partial G_k}{\partial z_l}=\sum_i\phi_k(i)\left[\phi_l(i)B_i+X_i\frac{\partial B_i}{\partial z_l}\right].
$$

整理可得

$$
\boxed{\begin{aligned}J_{kl}={}&\sum_i\phi_k(i)\phi_l(i)(B_i-s_iX_i)\\&+\mu\sum_{i,j}\frac{\phi_k(i)X_iW_{ij}\phi_l(j)}{(1+hX_j)^2}.\end{aligned}}\tag{13}
$$

其中 $k,l=0,1,2$。

因此得到一个真正的 $3\times3$ 雅可比矩阵

$$
J=\begin{pmatrix}J_{00}&J_{01}&J_{02}\\J_{10}&J_{11}&J_{12}\\J_{20}&J_{21}&J_{22}\end{pmatrix}.
$$

其紧凑形式为

$$
\boxed{J=Q^\top\left[\operatorname{diag}(\mathbf{B}-\mathbf{s}\odot\mathbf{X})+\mu\operatorname{diag}(\mathbf{X})W\operatorname{diag}\big(g'(\mathbf{X})\big)\right]Q.}\tag{14}
$$

需要特别注意，降维系统达到平衡时只能保证

$$
Q^\top\mathbf{F}(Q\mathbf{z}^*)=0.
$$

一般不能直接认为每个物种的 $B_i=0$。因此，式（13）中的 $B_i$ 项不能随意消去。

这是降维系统与原始系统进行理论分析时一个容易忽略的区别。

---

# 六、灭绝平衡点的稳定性

现在我们可以得到第一个严格的解析结论。

在灭绝平衡点

$$
E_0=(0,0,0)
$$

处，

$$
X_i=0,\qquad B_i=-m_i.
$$

代入雅可比矩阵，

$$
\boxed{J(E_0)=-Q^\top\operatorname{diag}(m_i)Q.}\tag{15}
$$

对于任意非零向量 $\mathbf{v}\in\mathbb{R}^3$，

$$
\begin{aligned}\mathbf{v}^\top J(E_0)\mathbf{v}&=-(Q\mathbf{v})^\top\operatorname{diag}(m_i)(Q\mathbf{v})\\&=-\sum_i m_i(Q\mathbf{v})_i^2\\&\leq -m_{\min}\|\mathbf{v}\|^2<0.\end{aligned}
$$

因此该矩阵负定。

得到

$$
\boxed{\lambda_1<0,\qquad\lambda_2<0,\qquad\lambda_3<0.}
$$

### 命题1：灭绝平衡点的稳定性

对于所有物种均为专性互惠物种的情形，即 $m_i>0$，光滑三维投影系统的灭绝平衡点对任意互惠强度和网络退化程度都局部渐近稳定。

特别地，若死亡率相同，

$$
m_i=m,
$$

则

$$
J(E_0)=-mI_3,
$$

从而

$$
\boxed{\lambda_1=\lambda_2=\lambda_3=-m.}\tag{16}
$$

这个结论具有非常重要的意义。

**互惠网络的整体崩溃不能通过灭绝平衡点本身的线性失稳来解释。**

因为无论互惠强度如何变化，灭绝平衡点始终稳定。

如果存在稳定的正平衡点，那么系统至少具有两种局部稳定状态。

- 高丰度共存状态；
- 全部灭绝状态。

也就是说，系统具有双稳态的可能性。

这就使得鞍结分岔成为值得优先研究的崩溃机制。

严格来说，上述证明针对光滑延拓方程。原代码对负丰度进行截断后，原点附近属于非光滑问题，需要另外证明其物理状态的稳定性。

---

# 七、正平衡点的稳定性

对于正平衡点

$$
E_+=(z_0^*,z_1^*,z_2^*),
$$

其特征方程为

$$
\det(\lambda I-J)=0.
$$

展开得到

$$
\boxed{\lambda^3+a_1\lambda^2+a_2\lambda+a_3=0.}\tag{17}
$$

其中

$$
a_1=-(J_{00}+J_{11}+J_{22}),
$$

$$
\begin{aligned}a_2={}&J_{00}J_{11}+J_{00}J_{22}+J_{11}J_{22}\\&-J_{01}J_{10}-J_{02}J_{20}-J_{12}J_{21},\end{aligned}
$$

以及

$$
a_3=-\det J.
$$

根据 Routh–Hurwitz 判据，正平衡点局部渐近稳定的充分且必要条件为所有特征值实部均小于零，即

$$
\boxed{\begin{cases}a_1>0,\\a_2>0,\\a_3>0,\\a_1a_2-a_3>0.\end{cases}}\tag{18}
$$

这里严格对应线性渐近稳定性。若存在零实部特征值，还需要进一步研究非线性项。

现在我们已经把正平衡点的稳定性问题转化为了四个代数不等式。

随着网络退化程度 $p$ 增大，这些条件中的某一个可能首先失效，从而产生临界转变。

---

# 八、鞍结分岔与整体崩溃临界点

这是整个推导的核心。

假设互惠网络最初处在稳定的高丰度平衡分支上。

随着网络连接逐渐减弱，稳定平衡点和另一个不稳定平衡点逐渐靠近，在某个临界参数 $p_c$ 处合并并消失。

在这一点，雅可比矩阵具有一个零特征值。

因此

$$
\lambda_1=0.
$$

代入特征方程，

$$
a_3=0.
$$

即

$$
\boxed{\det J=0.}\tag{19}
$$

如果另外两个特征值具有负实部，则还需要

$$
a_1>0,\qquad a_2>0.
$$

因此，鞍结分岔候选点满足

$$
\boxed{\begin{cases}G_0(\mathbf{z},\mu)=0,\\G_1(\mathbf{z},\mu)=0,\\G_2(\mathbf{z},\mu)=0,\\\det J(\mathbf{z},\mu)=0.\end{cases}}\tag{20}
$$

这是四个方程、四个未知量。

$$
z_{0c},\quad z_{1c},\quad z_{2c},\quad\mu_c.
$$

利用之前已经完成的参数消去，可以进一步简化为

$$
\boxed{\begin{cases}H_1(\mathbf{z}_c)=0,\\H_2(\mathbf{z}_c)=0,\\\displaystyle\det J\left(\mathbf{z}_c,\frac{D_0(\mathbf{z}_c)}{M_0(\mathbf{z}_c)}\right)=0.\end{cases}}\tag{21}
$$

得到临界状态后，网络退化临界点为

$$
\boxed{p_c=1-\frac{D_0(\mathbf{z}_c)}{M_0(\mathbf{z}_c)}.}\tag{22}
$$

这已经是一个完全由原始网络参数和三个降维变量决定的**解析隐式临界条件**。

整个过程没有进行时间积分。

## 8.1 如何证明它确实是鞍结分岔？

仅仅满足 $\det J=0$ 还不够。

设 $\mathbf{v},\mathbf{w}$ 分别为零特征值对应的左右特征向量，

$$
J\mathbf{v}=0,\qquad\mathbf{w}^\top J=0,
$$

归一化满足

$$
\mathbf{w}^\top\mathbf{v}=1.
$$

还需要验证两个非退化条件。

第一，参数横截条件

$$
\boxed{\mathbf{w}^\top\frac{\partial\mathbf{G}}{\partial\mu}\neq0.}\tag{23}
$$

由于

$$
\mathbf{G}=-\mathbf{D}+\mu\mathbf{M},
$$

所以该条件直接化为

$$
\boxed{\mathbf{w}^\top\mathbf{M}\neq0.}
$$

第二，二次非退化条件

$$
\boxed{\mathbf{w}^\top D_{\mathbf{z}}^2\mathbf{G}[\mathbf{v},\mathbf{v}]\neq0.}\tag{24}
$$

令

$$
\mathbf{u}=Q\mathbf{v}.
$$

利用

$$
g''(x)=-\frac{2h}{(1+hx)^3},
$$

可以将二阶方向导数显式写成

$$
\big[D_{\mathbf{z}}^2\mathbf{G}[\mathbf{v},\mathbf{v}]\big]_k=\sum_i\phi_k(i)\Bigg[-2s_iu_i^2+2\mu u_i\sum_j\frac{W_{ij}u_j}{(1+hX_j)^2}-2\mu hX_i\sum_j\frac{W_{ij}u_j^2}{(1+hX_j)^3}\Bigg].\tag{25}
$$

因此，这两个条件都可以直接通过三维系统解析表达。

满足这些条件后，在临界点附近可以通过中心流形理论约化为

$$
\boxed{\dot\xi=a(\mu-\mu_c)+b\xi^2+\text{高阶项},}\tag{26}
$$

其中

$$
a=\mathbf{w}^\top\mathbf{M},
$$

$$
b=\frac12\mathbf{w}^\top D_{\mathbf{z}}^2\mathbf{G}[\mathbf{v},\mathbf{v}].
$$

这就是标准的鞍结分岔正规形。

进一步可以得到临界点附近的平方根标度关系

$$
\boxed{|\xi^*|\sim\sqrt{\left|p_c-p\right|}.}\tag{27}
$$

这意味着在一般鞍结分岔附近，平衡分支会出现典型的平方根变化，这可以作为后续理论预测的一部分。

---

# 九、能否进一步得到显式的临界点公式？

现在回答最关心的问题。

前面已经得到了三维系统的一般隐式临界条件。接下来尝试推导一个完全显式的解析公式。

为此，先考虑一个具有明确生态学意义的特殊情形。

## 9.1 均匀互惠网络极限

假设

$$
m_i=m,\qquad s_i=s,
$$

并且各物种接收到的总互惠强度相同，

$$
\sum_jW_{ij}=\beta.
$$

这个条件对应行和相同的网络，可以作为有限 Toeplitz 网络忽略边界效应时的理论基准。

此时存在同步子空间

$$
X_1=X_2=\cdots=X_S=X.
$$

对应三维余弦坐标为

$$
z_0=\sqrt S X,\qquad z_1=z_2=0.
$$

将其代入原来的三维系统，得到

$$
\boxed{\dot X=X\left[-m-sX+\mu\beta\frac{X}{1+hX}\right].}\tag{28}
$$

这是三维方程在均匀同步子空间上的精确限制。

## 9.2 解析求解所有同步平衡点

令

$$
\dot X=0.
$$

显然存在

$$
X_0^*=0.
$$

对于正平衡点，

$$
-m-sX+\mu\beta\frac{X}{1+hX}=0.
$$

两边乘以 $1+hX$，

$$
(-m-sX)(1+hX)+\mu\beta X=0.
$$

整理得到

$$
shX^2+(s+mh-\mu\beta)X+m=0.
$$

因此两个正平衡候选解为

$$
\boxed{X_\pm^*=\frac{\mu\beta-s-mh\pm\sqrt{(\mu\beta-s-mh)^2-4shm}}{2sh}.}\tag{29}
$$

定义判别式

$$
\Delta=(\mu\beta-s-mh)^2-4shm.
$$

两个不同正平衡点存在的条件为

$$
\mu\beta>s+mh+2\sqrt{shm}.
$$

即

$$
\boxed{\mu\beta>(\sqrt s+\sqrt{mh})^2.}\tag{30}
$$

## 9.3 正平衡点的稳定性

将方程（28）记为

$$
\dot X=f(X).
$$

在正平衡点处，

$$
f'(X^*)=X^*\left[-s+\frac{\mu\beta}{(1+hX^*)^2}\right].
$$

利用平衡关系

$$
\mu\beta=\frac{(m+sX^*)(1+hX^*)}{X^*},
$$

得到

$$
\boxed{f'(X^*)=\frac{m-sh(X^*)^2}{1+hX^*}.}\tag{31}
$$

因此，当

$$
X^*>\sqrt{\frac{m}{sh}},
$$

有

$$
f'(X^*)<0.
$$

当

$$
X^*<\sqrt{\frac{m}{sh}},
$$

有

$$
f'(X^*)>0.
$$

所以在同步方向上，

$$
\boxed{X_+^*\text{ 稳定},\qquad X_-^*\text{ 不稳定}.}
$$

对于三维系统的完整稳定性，还要检查另外两个模态方向。

## 9.4 显式求出鞍结分岔临界点

在鞍结分岔发生时，

$$
X_+^*=X_-^*.
$$

因此

$$
\Delta=0.
$$

即

$$
(\mu_c\beta-s-mh)^2=4shm.
$$

取正平衡对应的分支，

$$
\mu_c\beta=s+mh+2\sqrt{shm}.
$$

于是得到

$$
\boxed{\mu_c=\frac{(\sqrt s+\sqrt{mh})^2}{\beta}.}\tag{32}
$$

由于 $p=1-\mu$，最终得到

$$
\boxed{\displaystyle p_c=1-\frac{(\sqrt s+\sqrt{mh})^2}{\beta}.}\tag{33}
$$

同时，临界物种丰度为

$$
\boxed{X_c=\sqrt{\frac{m}{sh}}.}\tag{34}
$$

对应三维临界坐标为

$$
\boxed{\mathbf{z}_c=\begin{pmatrix}\sqrt{\dfrac{Sm}{sh}}\\0\\0\end{pmatrix}.}\tag{35}
$$

**这就是目前得到的第一个完全显式的解析临界点公式。**

不需要数值积分，也不需要参数扫描。

当然，必须满足

$$
\beta>(\sqrt s+\sqrt{mh})^2
$$

才能使临界点位于 $0<p_c<1$ 内。

---

# 十、这个显式公式能够揭示什么生态学规律？

由

$$
p_c=1-\frac{(\sqrt s+\sqrt{mh})^2}{\beta}
$$

可以直接进行参数敏感性分析。

### 10.1 互惠强度的影响

$$
\frac{\partial p_c}{\partial\beta}=\frac{(\sqrt s+\sqrt{mh})^2}{\beta^2}>0.
$$

互惠强度越大，生态系统能够承受的网络退化程度越高。

### 10.2 死亡率的影响

$$
\frac{\partial p_c}{\partial m}=-\frac{h+\sqrt{sh/m}}{\beta}<0.
$$

物种死亡率越高，系统越容易发生崩溃。

### 10.3 种内竞争强度的影响

$$
\frac{\partial p_c}{\partial s}=-\frac{1+\sqrt{mh/s}}{\beta}<0.
$$

种内竞争越强，系统维持正平衡所需的互惠作用越大。

### 10.4 饱和效应的影响

$$
\frac{\partial p_c}{\partial h}=-\frac{m+\sqrt{sm/h}}{\beta}<0.
$$

互惠作用越容易达到饱和，系统能够承受的网络退化程度越低。

这些结果都是从临界点公式直接推导出来的，可以形成明确的生态学理论结论。

---

# 十一、如何回到真正的非对称 Toeplitz 三维系统？

这一点最关键。

刚才的显式公式建立在均匀死亡率和相同行和的条件下，而原来的网络具有以下特征。

- 有限生态位区间产生边界效应；
- 不同物种死亡率存在差异；
- 上下三角相互作用具有不对称性；
- 中心物种和边缘物种的丰度不同。

因此通常会有

$$
z_1^*\neq0,\qquad z_2^*\neq0.
$$

我们不能直接将均匀系统的临界点公式当作原始三维系统的精确临界点。

不过，这里恰好可以进一步发展一个具有创新性的解析方法。

## 将群落丰度与丰度分布形状分离

定义

$$
A=\frac{z_0}{\sqrt S},
$$

$$
b=\sqrt2\frac{z_1}{z_0},\qquad c=\sqrt2\frac{z_2}{z_0}.
$$

于是

$$
\boxed{X_i=A\psi_i,}
$$

其中

$$
\boxed{\psi_i=1+b\cos\theta_i+c\cos2\theta_i.}\tag{36}
$$

这三个变量的生态学意义更加直接。

| 变量 | 含义 |
|---|---|
| $A$ | 群落平均丰度 |
| $b$ | 丰度分布的不对称程度 |
| $c$ | 丰度分布的中心与边缘差异 |

将其代入三维平衡条件的第一个方程，可以得到

$$
\boxed{\mu(A,b,c)=\frac{\displaystyle\sum_i m_i\psi_i+A\sum_i s_i\psi_i^2}{\displaystyle A\sum_{i,j}\frac{\psi_iW_{ij}\psi_j}{1+hA\psi_j}}.}\tag{37}
$$

这个公式对原来的非对称、异质 Toeplitz 三维系统仍然成立，没有采用均匀丰度假设。

另外两个平衡方程给出

$$
H_1(A,b,c)=0,
$$

$$
H_2(A,b,c)=0.
$$

如果局部可以将两个形状参数表示为

$$
b=b(A),\qquad c=c(A),
$$

那么整个三维平衡分支就可以表示为

$$
\mu=\mu(A,b(A),c(A)).
$$

鞍结临界点满足

$$
\boxed{\frac{\mathrm{d}\mu}{\mathrm{d}A}=0.}\tag{38}
$$

根据链式法则，

$$
\frac{\mathrm{d}\mu}{\mathrm{d}A}=\frac{\partial\mu}{\partial A}+\frac{\partial\mu}{\partial b}\frac{\mathrm{d}b}{\mathrm{d}A}+\frac{\partial\mu}{\partial c}\frac{\mathrm{d}c}{\mathrm{d}A}.
$$

定义

$$
\mathbf{H}=\begin{pmatrix}H_1\\H_2\end{pmatrix},\qquad\mathbf{q}=\begin{pmatrix}b\\c\end{pmatrix}.
$$

由隐函数定理，当 $\mathbf{H}_{\mathbf{q}}$ 可逆时，

$$
\frac{\mathrm{d}\mathbf{q}}{\mathrm{d}A}=-\mathbf{H}_{\mathbf{q}}^{-1}\mathbf{H}_A.
$$

因此最终得到

$$
\boxed{\frac{\partial\mu}{\partial A}-\frac{\partial\mu}{\partial\mathbf{q}}\mathbf{H}_{\mathbf{q}}^{-1}\mathbf{H}_A=0.}\tag{39}
$$

这个公式非常值得关注。

它把临界转变分成两个贡献。

- 群落平均丰度变化带来的直接影响；
- 物种丰度空间分布改变带来的反馈影响。

传统均匀平均场方法只保留第一部分。

三维余弦降维能够进一步保留第二部分。

**这可能是这篇论文最有价值的理论创新之一。**

---

# 十二、目前究竟得到了哪些结果？

经过以上推导，在没有进行任何数值模拟的情况下，已经得到以下理论结果。

| 理论问题 | 推导结果 |
|---|---|
| 三维闭合 ODE | 方程（3） |
| 正平衡分支 | 方程（12） |
| 三维雅可比矩阵 | 方程（13）–（14） |
| 灭绝平衡点稳定性 | 光滑系统中始终局部渐近稳定 |
| 正平衡点稳定条件 | Routh–Hurwitz 判据 |
| 三维鞍结分岔条件 | 方程（21） |
| 鞍结分岔非退化条件 | 方程（23）–（25） |
| 均匀情形的显式临界点 | $p_c=1-(\sqrt s+\sqrt{mh})^2/\beta$ |
| 均匀情形的临界丰度 | $X_c=\sqrt{m/(sh)}$ |
| 非均匀情形的临界条件 | 方程（39） |

---

# 十三、下一步重点攻克的问题

现在已经得到了均匀系统的显式解析解和一般三维系统的隐式解析条件。

但是还可以继续往前走一步。

利用 Toeplitz 矩阵的对称性、反对称性和余弦模态的正交性，尝试推导

$$
\boxed{p_c=p_c^{(0)}+\Delta p_{\mathrm{boundary}}+\Delta p_{\mathrm{asymmetry}}+\Delta p_{\mathrm{heterogeneity}}+\cdots}
$$

其中

$$
p_c^{(0)}=1-\frac{(\sqrt s+\sqrt{mh})^2}{\beta}
$$

是均匀系统的基础临界点，其余各项分别描述生态位边界、相互作用不对称性和物种异质性引起的临界点修正。

这些修正项目前还需要通过摄动理论严格推导，并检验相应的适用条件。

另外，还没有解决首次部分灭绝临界点 $p_{c1}$。它需要研究三维平衡分支与物种丰度可行域边界的相交条件

$$
\min_i\left[1+b\cos\theta_i+c\cos2\theta_i\right]=0.
$$

而整体崩溃临界点 $p_{c2}$ 则优先研究鞍结分岔条件。

如果这两部分都能够解析推导出来，最终就有机会建立一套完整的理论框架：

$$
\boxed{\underbrace{\text{全部物种共存}}_{p<p_{c1}}\quad\longrightarrow\quad\underbrace{\text{部分物种灭绝}}_{p_{c1}<p<p_{c2}}\quad\longrightarrow\quad\underbrace{\text{整体生态崩溃}}_{p>p_{c2}}}
$$

当然，这一顺序需要证明其存在条件，不能预先假定所有互惠网络都必然经历这三个阶段。

**下一步最值得研究的是从方程（37）继续推导，利用余弦基的特殊结构，看看能否把真正的三维非均匀互惠网络临界点也求成近似显式解析公式。** 这将比继续增加数值实验更接近希望实现的研究目标。

---

# 附：理论主线压缩为三步（同日补记）

> 之前的推导展开得太多了。整个理论分析完全可以压缩为**三个核心步骤**——**整篇论文的理论主线就这么简单。**

## 第一步：三维降维方程

已经得到了

$$
\boxed{\dot{\mathbf{z}}=Q^\top F(Q\mathbf{z},p)}
$$

其中 $\mathbf{z}=(z_0,z_1,z_2)^\top$，$p$ 为网络退化参数。

令 $\dot{\mathbf{z}}=0$，得到平衡点 $\mathbf{z}^*$。

## 第二步：雅可比矩阵

直接利用链式法则得到

$$
\boxed{J_3=Q^\top J_{50}(Q\mathbf{z}^*,p)Q}
$$

这是一个 $3\times3$ 矩阵。

通过其特征值判断平衡点的稳定性。

## 第三步：求解临界点

对于互惠网络，重点考虑鞍结分岔。临界点满足

$$
\boxed{\begin{cases}Q^\top F(Q\mathbf{z}_c,p_c)=0,\\\det J_3(\mathbf{z}_c,p_c)=0.\end{cases}}
$$

四个方程，四个未知量

$$
z_{0c},\quad z_{1c},\quad z_{2c},\quad p_c.
$$

求解后得到临界退化参数 $p_c$，再验证鞍结分岔的非退化条件即可。

**整篇论文的理论主线就这么简单。**

$$
\boxed{50\text{维ODE}\xrightarrow{\text{余弦降维}}3\text{维ODE}\xrightarrow{\text{线性化}}3\times3\text{雅可比矩阵}\xrightarrow{\det J=0}p_c}
$$

现在真正值得研究的只有一个问题：

**能不能利用 Toeplitz 矩阵和余弦基的特殊性质，将最后这四个方程进一步化简，直接求出临界点 $p_c$ 的解析表达式？**

其他理论先放一放。
