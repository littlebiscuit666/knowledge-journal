---
title: 手算第一 Lyapunov 系数：从偏导数到 l₁ = −15 的完整数值例子
date: 2026-12-05
category: 论文
tags: [Hopf分岔, 第一Lyapunov系数, 正规形, 超临界, 手算实例]
draft: false
---

# 手算第一 Lyapunov 系数：从偏导数到 l₁ = −15 的完整数值例子

> 按论文公式 (23) 选一个最简单的二维快慢系统，把第一 Lyapunov 系数 $l_1$ 的每一个数字都算出来。整个过程只用到**偏导数、特征向量、矩阵求逆和复数内积**，不需要手动做正规形变换。结果 $l_1 = -15 < 0$，超临界 Hopf 分岔——与之前算出的 $-0.375$ 仅是归一化约定不同，分岔类型判断完全一致。
>
> 相关条目：[Hopf 与鞍结分岔候选边界的解析推导](/entries/2026-12-05-bifurcation-boundaries-analytic-derivation/) · [论文数学理论盘点与 GSPT 路线](/entries/2026-12-05-paper-math-inventory-gspt-roadmap/) · [快慢系统与极限环交互模拟器](/sims/fast-slow-limit-cycle/)

## 1. 原始系统

$$
\begin{cases} \dot x = \mu x - y - x^3, \\ \dot y = 0.01\,x. \end{cases}
$$

在 Hopf 分岔点 $\mu = 0$，平衡点为 $(0,0)$。

## 2. 计算雅可比矩阵及特征值

$$
J = \begin{pmatrix} 0 & -1 \\ 0.01 & 0 \end{pmatrix}
$$

特征值为

$$
\lambda_{1,2} = \pm 0.1i
$$

因此 $\omega_0 = 0.1$。

## 3. 计算左右特征向量

求解

$$
Jw = i\omega_0 w
$$

可以选取

$$
w = \begin{pmatrix} 1 \\ -0.1i \end{pmatrix}
$$

然后求解

$$
J^\top p = -i\omega_0 p
$$

同时要求内积满足 $\bar p^\top w = 1$，得到

$$
p = \begin{pmatrix} 0.5 \\ -5i \end{pmatrix}
$$

## 4. 计算二阶、三阶偏导数

定义

$$
F_1 = -y - x^3, \qquad F_2 = 0.01\,x
$$

在原点计算：

| 偏导数 | 数值 |
| --- | --- |
| $\dfrac{\partial^2 F_1}{\partial x^2}$ | 0 |
| $\dfrac{\partial^3 F_1}{\partial x^3}$ | −6 |
| 其他二阶、三阶偏导数 | 0 |

因此二阶双线性形式为

$$
B(\xi, \zeta) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
$$

三阶多线性形式为

$$
C(\xi, \zeta, \chi) = \begin{pmatrix} -6\,\xi_1\zeta_1\chi_1 \\ 0 \end{pmatrix}
$$

## 5. 代入论文的公式

$$
\begin{aligned} l_1 = \frac{1}{2\omega_0}\operatorname{Re}\Big[ & \underbrace{\langle p, C(w, w, \bar w)\rangle}_{\text{第一项}} \\ & - \underbrace{2\langle p, B(w, J^{-1}B(w, \bar w))\rangle}_{\text{第二项}} \\ & + \underbrace{\langle p, B(\bar w, (2i\omega_0 I - J)^{-1} B(w, w))\rangle}_{\text{第三项}} \Big] \end{aligned}
$$

由于 $B = 0$，第二项和第三项直接为零。

计算第一项：

$$
C(w, w, \bar w) = \begin{pmatrix} -6 \times 1 \times 1 \times 1 \\ 0 \end{pmatrix} = \begin{pmatrix} -6 \\ 0 \end{pmatrix}
$$

然后计算内积：

$$
\langle p, C \rangle = \begin{pmatrix} 0.5 & 5i \end{pmatrix} \begin{pmatrix} -6 \\ 0 \end{pmatrix} = -3
$$

最后：

$$
\boxed{l_1 = \frac{-3}{2 \times 0.1} = -15}
$$

## 6. 结论

由于 $l_1 < 0$，所以发生**超临界 Hopf 分岔**——分岔后从平衡点长出稳定极限环。

注意，这里的 −15 与之前计算的 −0.375 采用了不同的振幅及时间归一化约定，但**符号一致**，分岔类型的判断完全相同。

整个计算本质上就是偏导数、特征向量、矩阵求逆和复数内积运算，不需要手动进行正规形变换。
