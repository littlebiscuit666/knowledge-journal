---
title: 统一动力学框架：三个模型只差符号结构与方向
date: 2026-12-31
category: 论文
tags: [统一框架, 符号结构, 竞争, 互惠, 捕食, 网络对称性]
draft: false
---

# 统一动力学框架：三个模型只差符号结构与方向

> 2026-12-31 统一框架总结篇（落地[竞争模型 Toeplitz 篇](/entries/2026-12-31-paper-competition-toeplitz-spectral/)结尾提出的研究思路）。目前研究的三个模型，**可以统一到同一个动力学框架下，核心区别在于物种之间相互作用的符号与网络结构**。统一研究思路：**固定局域动力学方程和生态位结构，仅改变物种相互作用的符号与方向，研究网络对称性如何决定生态系统的稳定性、分岔类型与临界转变。**

---

# 统一方程

$$
\boxed{\dot x_i=B+rx_i\left(1-\frac{x_i}{K}\right)\left(\frac{x_i}{C}-1\right)+x_i\left[a_i-sx_i+(1-p)\sum_{j\ne i}W_{ij}\frac{x_j}{1+hx_j}\right]}
$$

令生态位作用强度为

$$
A_{ij}=\alpha\exp\left[-\frac{(i-j)^2}{4\sigma^2}\right].
$$

---

# 一、竞争模型（Competition）

$$
W_{ij}=-A_{ij}
$$

两个物种相互抑制。

$$
W=\begin{pmatrix}0&-&-\\-&0&-\\-&-&0\end{pmatrix}
$$

# 二、互惠模型（Mutualism）

$$
W_{ij}=+A_{ij}
$$

两个物种相互促进。

$$
W=\begin{pmatrix}0&+&+\\+&0&+\\+&+&0\end{pmatrix}
$$

# 三、捕食模型（Predation）

$$
W_{ij}=\begin{cases}-A_{ij},&i<j,\\+\varepsilon A_{ij},&i>j.\end{cases}
$$

捕食者获益，猎物受损。

$$
W=\begin{pmatrix}0&-&-\\+&0&-\\+&+&0\end{pmatrix}
$$

---

# 四、三种模型的本质区别

| 性质 | 竞争 | 互惠 | 捕食 |
|---|---|---|---|
| 相互作用 | −/− | +/+ | +/− |
| Toeplitz 结构 | 是 | 是 | 是 |
| 矩阵对称性 | 对称 | 对称 | 非对称 |
| 雅可比特征值 | 全实数 | 全实数 | 可能为复数 |
| Hopf 分岔 | 不可能 | 不可能 | 可能 |
| 鞍结分岔 | 可能 | 可能 | 可能 |
| 多稳态 | 可能 | 可能 | 可能 |
| 势函数 | 存在 | 存在 | 一般不存在 |

以上针对统一模型。

还有一个区别：目前竞争和互惠模型采用 $a_i=1$，捕食模型采用经过丰度校准的 $a_i=-m_i$。

---

# 五、更统一的研究思路

**固定局域动力学方程和生态位结构，仅改变物种相互作用的符号与方向，研究网络对称性如何决定生态系统的稳定性、分岔类型与临界转变。**

这样三个模型就可以放在同一个理论框架下研究。

---

> 三个模型的独立进展见系列前篇：捕食线（[模型定稿](/entries/2026-12-31-paper-predator-route-two-models/) + [模拟器](/sims/predation-allee-uniform-s/)）、竞争线（[Toeplitz 谱理论](/entries/2026-12-31-paper-competition-toeplitz-spectral/) + [双初值模拟器](/sims/competition-ab/)）、互惠线（12-29 系列九篇）。
