---
title: 首次灭绝临界点的显式公式：饱和项低阶展开求解 p_c1
date: 2026-12-29
category: 论文
tags: [近似解析, 饱和展开, 首次灭绝, p_c1, 互惠网络]
draft: false
---

# 首次灭绝临界点的显式公式：饱和项低阶展开求解 p_c1

> 2026-12-29 理论推导，系列第五篇（[框架重梳](/entries/2026-12-29-paper-cosine-reduction-bifurcation-framework/) → [降维已闭合](/entries/2026-12-29-paper-3d-ode-closed-jacobian-progress/) → [解析推导与三步压缩](/entries/2026-12-29-paper-mutualism-bifurcation-derivation/) → [首个临界点判据](/entries/2026-12-29-paper-first-extinction-pc1-analysis/) → 本篇）。通过对饱和项进行一阶展开，得到 $p_{c1}$ 的**近似显式解析表达式**——只依赖原始网络参数、生态位结构和余弦基，不需要 ODE 数值积分。

---

# 一、对饱和项进行低阶展开

已知首次灭绝时

$$
X_i=A\psi_i,\qquad\psi_i=1-\frac{\cos2\theta_i}{\cos(\pi/S)}.
$$

围绕平均丰度 $A$ 展开饱和项，令

$$
t=\frac{hA}{1+hA}.
$$

则

$$
\frac{1}{1+hA\psi_j}\approx(1-t)\left[1+t(1-\psi_j)\right].
$$

---

# 二、化简平衡方程

定义四组由网络结构决定的常数，$k=0,2$：

$$
a_k=\sum_i\phi_k(i)\psi_i m_i,
$$

$$
b_k=\frac1h\sum_i\phi_k(i)s_i\psi_i^2-a_k,
$$

$$
c_k=\sum_{i,j}\phi_k(i)\psi_iW_{ij}\psi_j,
$$

$$
d_k=\sum_{i,j}\phi_k(i)\psi_iW_{ij}\psi_j(1-\psi_j).
$$

代入平衡方程并消元，得到一个二次方程

$$
\boxed{C_2t^2+C_1t+C_0=0}
$$

其中

$$
\begin{aligned}C_2&=b_0d_2-b_2d_0,\\C_1&=a_0d_2+b_0c_2-a_2d_0-b_2c_0,\\C_0&=a_0c_2-a_2c_0.\end{aligned}
$$

因此

$$
\boxed{t_c=\frac{-C_1\pm\sqrt{C_1^2-4C_2C_0}}{2C_2}}
$$

选取满足 $0<t_c<1$ 且对应稳定共存分支的根。

---

# 三、最终得到首次灭绝临界点

$$
\boxed{\displaystyle p_{c1}\approx1-\frac{h(a_0+b_0t_c)}{t_c(1-t_c)(c_0+d_0t_c)}}
$$

**这就是想要的近似显式解析公式。**

它只依赖原始网络参数、生态位结构和余弦基，不需要进行 ODE 数值积分。

不过，目前该公式针对对称互惠网络，并要求饱和项展开误差足够小、存在满足物理条件的根。对于原来的非对称网络，还需要进一步修正。
