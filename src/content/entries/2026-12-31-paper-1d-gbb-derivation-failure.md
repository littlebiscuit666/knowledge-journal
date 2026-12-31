---
title: 1D-GBB 标准推导：四步走完，以及它为什么在有符号捕食网络上失效
date: 2026-12-31
category: 论文
tags: [1D-GBB, 平均场, 负权重, 捕食网络, 方法推导]
draft: false
---

# 1D-GBB 标准推导：四步走完，以及它为什么在有符号捕食网络上失效

> 2026-12-31 四方法推导系列第一篇（呼应[实验设计篇](/entries/2026-12-31-paper-experiment-design-roadmap/)第一步）。把最经典的 **Gao, Barzel & Barabási（2016 *Nature*）一维降维（1D-GBB）** 分四步彻底讲透，代入 50 物种捕食网络看它长什么样，再解释它为什么**完全失效**——这正好顺理成章引出 N-GBB（净作用符号分群 + 绝对强度 $|W|$ 保正权）。

---

# 一、Gao (2016) 一维降维的标准推导（共 4 步）

从 $N$ 维网络方程出发：

$$
\dot{x}_i = B + r x_i\left(1-\frac{x_i}{K}\right)\left(\frac{x_i}{C}-1\right) + x_i\left[-m_i - s_i x_i + (1-p)\sum_{j=1}^{N} W_{ij}\,g(x_j)\right],\qquad g(x)=\frac{x}{1+h x}.
$$

## 第 1 步：定义 GBB 加权平均算子 L(·)

对每个节点 $j$，定义它的**出强度（对全网的总影响）** $s_j^{\rm out} = \sum_{i=1}^{N} W_{ij}$。用出强度归一化作为权重：

$$
a_j = \frac{s_j^{\rm out}}{\sum_{k=1}^{N} s_k^{\rm out}} = \frac{\sum_{i=1}^{N} W_{ij}}{\sum_{k,l=1}^{N} W_{kl}},\qquad \sum_{j=1}^{N} a_j = 1.
$$

对任意 $N$ 维向量 $\mathbf{y}=(y_1,\dots,y_N)^T$，定义宏观平均算子：

$$
\mathcal{L}(\mathbf{y}) := \sum_{j=1}^{N} a_j y_j = \mathbf{a}^T \mathbf{y}.
$$

## 第 2 步：定义唯一的宏观变量 x_eff

$$
x_{\rm eff}(t) := \mathcal{L}(\mathbf{x}(t)) = \sum_{i=1}^{N} a_i x_i(t).
$$

## 第 3 步：对 x_eff 求导并做平均场退耦

把算子 $\mathcal{L}$ 作用到原方程两边：

$$
\dot{x}_{\rm eff} = \mathcal{L}(\dot{\mathbf{x}}) = \mathcal{L}\!\left[f_i(x_i)\right] + (1-p)\,\mathcal{L}\!\left(x_i \sum_{j=1}^{N} W_{ij}\,g(x_j)\right).
$$

Gao (2016) 做两个核心平均场近似：

1. **邻域近似**：每个节点感受到的邻居非线性项用宏观均值代替，即 $\sum_j W_{ij} g(x_j) \approx \left(\sum_j W_{ij}\right) g(x_{\rm eff}) = s_i^{\rm in}\,g(x_{\rm eff})$（其中 $s_i^{\rm in}=\sum_j W_{ij}$ 是节点 $i$ 的入强度）；
2. **乘积退耦**：$\mathcal{L}(x_i s_i^{\rm in}) \approx \mathcal{L}(\mathbf{x})\,\mathcal{L}(\mathbf{s}^{\rm in}) = x_{\rm eff}\,\beta_{\rm eff}$，局域多项式项同样用 $x_{\rm eff}$ 替换。

## 第 4 步：得到唯一的网络参数 β_eff 与 1 维封闭方程

$$
\beta_{\rm eff} = \mathcal{L}(\mathbf{s}^{\rm in}) = \frac{\mathbf{1}^T W \mathbf{s}^{\rm in}}{\mathbf{1}^T W \mathbf{1}} = \frac{\sum_{i,j,k} W_{ki} W_{ij}}{\sum_{k,l} W_{kl}},\qquad m_{\rm eff}=\mathbf{a}^T \mathbf{m},\qquad s_{\rm eff}=\mathbf{a}^T \mathbf{s}.
$$

最终的 **1 维 GBB 方程**为：

$$
\dot{x}_{\rm eff} = B + r x_{\rm eff}\left(1-\frac{x_{\rm eff}}{K}\right)\left(\frac{x_{\rm eff}}{C}-1\right) + x_{\rm eff}\left[-m_{\rm eff} - s_{\rm eff} x_{\rm eff} + (1-p)\,\beta_{\rm eff}\,\frac{x_{\rm eff}}{1+h x_{\rm eff}}\right].
$$

---

# 二、代入 50 物种捕食网络（统一 s=0.06）

直接把 $50\times 50$ 生态位矩阵 $W_{ij}$ 代入上面公式，算出来的数字一目了然：

- $\sum_{k,l} W_{kl} = +48.9172$
- 权重向量 $a_j \in [-0.1554,\; +0.1787]$（**出现大量负权重**，虽然 $\sum a_j=1$，但 $\sum |a_j|=2.7576$！）
- 算出有效参数：

$$
\beta_{\rm eff} = -10.8804,\qquad m_{\rm eff} = -7.8483,\qquad s_{\rm eff} = 0.0600.
$$

代入后，1 维 GBB 方程具体长这样：

$$
\dot{x}_{\rm eff} = 0.001 + 0.05 x_{\rm eff}\left(1-\frac{x_{\rm eff}}{2}\right)(2 x_{\rm eff}-1) + x_{\rm eff}\left[+7.8483 - 0.06 x_{\rm eff} - 10.8804(1-p)\frac{x_{\rm eff}}{1+0.4 x_{\rm eff}}\right].
$$

---

# 三、为什么它在捕食网络上完全失效？

1. **不能出 Hopf**：这是一维自治方程，数学上不可能产生周期振荡 / Hopf 分岔；
2. **连鞍结分岔也彻底丢了**：因为 $W_{ij}$ 带正负号，权重 $a_j$ 给猎物赋正权、给捕食者赋负权，导致有效净增长率 $-m_{\rm eff} = +7.8483$ 被人为放大到 Allee 项（$r=0.05$）的 **150 多倍**，把 Allee 折叠彻底淹没。在 $p\in[0,1]$ 上它始终只有**唯一一个平衡点**（从 $p=0$ 时的 $1.008$ 单调涨到 $p=1$ 时的 $13.156$），**没有任何分岔**。

---

# 四、结论与下一步

**Gao 的 1 维降维在有符号捕食网络上确实做不通**——失效的根源是：出强度归一化的权重在有符号矩阵上必然出现负权，平均场坍缩把捕食关系双向抵消成单一负耦合，Hopf 与鞍结两个分岔机制全部丢失。

这正好顺理成章引出 **N-GBB**：按净作用符号分群（猎物群/捕食者群），群内用绝对强度 $|W|$ 定严格正权，把"单一有效节点"换成"营养级有效节点"——见 [N-GBB 手算实例](/entries/2026-12-31-paper-niche-gbb-5species-walkthrough/)与 [4 维实测](/entries/2026-12-31-paper-niche-gbb-4d-partitions-50species/)。

四方法推导系列下一篇：按同样的分步方式走 **谱降维（Laurence et al. 2019 *PRX*）** 与 **SVD 降维（Thibeault et al. 2024）** 的推导。
