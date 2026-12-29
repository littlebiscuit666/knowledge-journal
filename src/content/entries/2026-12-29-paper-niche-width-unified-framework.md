---
title: 生态位宽度统一框架：两个临界点写成 σ/d 的函数
date: 2026-12-29
category: 论文
tags: [生态位宽度, 统一框架, 临界点, 近似解析, 高斯核]
draft: false
---

# 生态位宽度统一框架：两个临界点写成 σ/d 的函数

> 2026-12-29 理论推导，系列第六篇（[框架重梳](/entries/2026-12-29-paper-cosine-reduction-bifurcation-framework/) → [降维闭合](/entries/2026-12-29-paper-3d-ode-closed-jacobian-progress/) → [解析推导](/entries/2026-12-29-paper-mutualism-bifurcation-derivation/) → [首次灭绝判据](/entries/2026-12-29-paper-first-extinction-pc1-analysis/) → [p_c1 显式公式](/entries/2026-12-29-paper-pc1-explicit-formula/) → 本篇）。令生态位相对宽度 $\rho=\sigma/d$，将两个临界点**统一到同一个解析框架**——最有价值的地方：两个临界点现在可以通过同一个平衡分支函数 $P(b,\rho)$ 来描述。

---

# 一、将生态位结构代入降维方程

定义

$$
\boxed{\rho=\frac{\sigma}{d}}
$$

令

$$
w_l(\rho)=e^{-l^2/(4\rho^2)},
$$

则原始模型的归一化系数可以直接写为

$$
\boxed{D(\rho)=\frac{2}{S}\sum_{l=1}^{S-1}(S-l)e^{-l^2/(4\rho^2)}}
$$

因此对称互惠矩阵为

$$
W_{ij}(\rho)=\frac{\gamma}{D(\rho)}e^{-(i-j)^2/(4\rho^2)},\quad i\ne j.
$$

这样所有网络结构信息都集中在 $\rho$ 中。

---

# 二、第一个临界点 p_c1

定义丰度形状参数

$$
b=\frac{\sqrt2z_2}{z_0},\qquad\psi_i(b)=1+b\cos2\theta_i.
$$

首次灭绝时

$$
b_c=-\frac{1}{\cos(\pi/S)}.
$$

利用之前的低阶展开结果，将 $c_0,d_0$ 中的网络矩阵替换为归一化高斯核，可以得到

$$
\boxed{p_{c1}(\rho)\approx1-\frac{D(\rho)}{\gamma}\cdot\frac{h(a_0+b_0t_c)}{t_c(1-t_c)\left[\widetilde c_0(\rho)+t_c\widetilde d_0(\rho)\right]}}
$$

其中 $\widetilde c_0,\widetilde d_0$ 使用未归一化高斯核计算，$t_c$ 仍由之前的二次方程直接求得。

所以第一个临界点已经可以表示为 $\sigma/d$ 的近似显式函数。

---

# 三、第二个临界点 p_c2

这里可以采用一个新的思路。

将之前固定的形状参数 $b_c$ 放开，并对部分灭绝状态采用

$$
\psi_i(b)=\max\{0,1+b\cos2\theta_i\}.
$$

在每个固定存活集合内，沿用相同的消元方法，得到平衡分支

$$
p=P(b,\rho).
$$

鞍结分岔候选条件为

$$
\frac{\partial P(b,\rho)}{\partial b}=0.
$$

因此

$$
\boxed{p_{c2}(\rho)\approx P(b_{\mathrm{SN}}(\rho),\rho)}
$$

其中 $b_{\mathrm{SN}}$ 是对应稳定分支的折叠位置。

这个结果目前是隐式解析表达式，还需要验证分支稳定性和非退化条件。

---

# 四、目前的成果

| 临界点 | 数学表达 | 解析程度 |
|---|---|---|
| 首次灭绝 $p_{c1}$ | $P(b_c,\sigma/d)$ | 近似显式 |
| 整体崩溃 $p_{c2}$ | $P(b_{\mathrm{SN}},\sigma/d)$ | 近似隐式 |

**最有价值的地方是，两个临界点现在可以通过同一个平衡分支函数 $P(b,\rho)$ 来描述。**

第一个临界点对应丰度分布触及零边界，第二个对应平衡分支发生折叠。

这意味着我们有机会从生态位参数 $\sigma/d$ 直接建立整个群落的临界转变理论，而不需要反复进行 50 维动力学积分。
