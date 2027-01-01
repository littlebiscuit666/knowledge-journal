---
title: 第三篇论文核心方程组定稿：有限时间丰度控制与成本指标（1）–（8）
date: 2027-01-01
category: 论文
tags: [第三篇, 丰度控制, 控制成本, 2D降维, 互惠网络]
draft: false
---

# 第三篇论文核心方程组定稿：有限时间丰度控制与成本指标（1）–（8）

> 2027-01-01 第三篇论文定稿篇（承[深度调研](/entries/2026-12-29-paper3-control-deep-research/)）。把第三篇的**核心方程组、控制协议与成本指标**彻底明确，全部沿用第二篇论文的符号体系，做到最干净、不冗余。

---

# 一、受控的 100 物种二分互惠网络方程（全系统）

在第二篇论文 Eqs. (2)–(3) 的基础上，加入有限时间丰度控制项 $U_i(t)$ 与 $V_k(t)$：

$$
\frac{dx_i}{dt} = x_i\left(r_u + \frac{S_{1,i}}{1 + q S_{1,i}} - \eta S_{12,i} - x_i - c_u x_i^2\right) + U_i(t), \qquad i = 1, \dots, n_1, \tag{1}
$$

$$
\frac{dy_k}{dt} = \varepsilon y_k\left(r_v + \frac{S_{21,k}}{1 + q S_{21,k}} - b_{22} y_k\right) + V_k(t), \qquad k = 1, \dots, n_2. \tag{2}
$$

其中高斯生态位重叠核与交互通量与第二篇完全一致：

$$
K_{ij}(a) = \exp\!\left[-\frac{(i-j)^2}{4a^2}\right],
$$

$$
S_{1,i} = S_{11,i} + S_{12,i}, \quad S_{11,i} = \sum_{j \neq i} \alpha_{11} K_{ij} x_j, \quad S_{12,i} = \sum_{k=1}^{n_2} \alpha_{12} K_{ik} y_k, \quad S_{21,k} = \sum_{j=1}^{n_1} \alpha_{21} K_{jk} x_j.
$$

---

# 二、控制协议（仅由 2 个参数决定："控谁"与"投入多大"）

当濒危群落的植物平均丰度 $\bar{x}(t) = \frac{1}{n_1}\sum_{i=1}^{n_1} x_i(t)$ 跌破警戒线 $x_{\text{th}}$（记该时刻为 $t_{\text{on}}$）时，开启持续时长为 $T_c$ 的控制窗口 $[t_{\text{on}},\, t_{\text{on}} + T_c]$，之后**彻底撤控**（检验生态系统能否自发恢复并维持在健康稳态）：

$$
U_i(t) = \begin{cases} \theta I, & t \in [t_{\text{on}},\, t_{\text{on}} + T_c], \\ 0, & \text{其他时刻}, \end{cases} \qquad V_k(t) = \begin{cases} (1 - \theta) I, & t \in [t_{\text{on}},\, t_{\text{on}} + T_c], \\ 0, & \text{其他时刻}. \end{cases} \tag{3}
$$

- **$\theta \in [0, 1]$（控制对象分配比）**：
  - $\theta = 1$：纯控植物；
  - $\theta = 0$：纯控传粉者；
  - $0 < \theta < 1$：植物与传粉者按比例协同控制。
- **$I > 0$（单物种等效投入强度）**，**$T_c > 0$（最短成功施控时长）**。

*（注：当 $n_1 = n_2 = 50$ 时，上述写法自然保证相同总预算对比；若后续检验 $n_1 \neq n_2$，只需改为 $U_i = \theta I_{\text{tot}}/n_1,\; V_k = (1-\theta) I_{\text{tot}}/n_2$ 即可保持总预算严格相等。）*

---

# 三、对应的 2D 有限尺寸平均场降维方程（理论分析与决策基准）

对式 (1)–(2) 取类群平均（沿用第二篇 Eqs. 8–9，保留精确平均行和 $\mathcal{S}_n(a)$）：

$$
\frac{du}{dt} = u\left(r_u + \frac{\beta_{11}(a)u + \beta_{12}(a)v}{1 + q(\beta_{11}(a)u + \beta_{12}(a)v)} - \eta\beta_{12}(a)v - u - c_u u^2\right) + \bar{U}(t), \tag{4}
$$

$$
\frac{dv}{dt} = \varepsilon v\left(r_v + \frac{\beta_{21}(a)u}{1 + q\beta_{21}(a)u} - b_{22} v\right) + \bar{V}(t), \tag{5}
$$

其中 $\beta_{11}(a) = \alpha_{11}[\mathcal{S}_n(a)-1]$，$\beta_{12}(a) = \alpha_{12}\mathcal{S}_n(a)$，$\beta_{21}(a) = \alpha_{21}\mathcal{S}_n(a)$，且在控制窗口内 $\bar{U}(t) = \theta I$、$\bar{V}(t) = (1-\theta)I$。

---

# 四、控制成本的量化指标（回答"施加多少成本最好"）

对于任意能使系统在撤控后恢复至健康稳态的 $(I, \theta)$，记所需的最短施控时长为 $T_c(I, \theta)$，定义四个核心成本指标：

1. **恢复时间成本**：$T_c(I, \theta)$；

2. **控制能量成本（$L^2$ 能量，对齐控制理论与 Liu *Chaos* 2024）**：

$$
E(I, \theta) = \int_{t_{\text{on}}}^{t_{\text{on}} + T_c} \left(\sum_{i=1}^{n_1} U_i(t)^2 + \sum_{k=1}^{n_2} V_k(t)^2\right) dt = \Big[n_1 \theta^2 + n_2 (1-\theta)^2\Big] I^2 T_c(I, \theta); \tag{6}
$$

3. **总生物量投入（$L^1$ 总量，最直观的生态学补种/投放总量）**：

$$
M(I, \theta) = \int_{t_{\text{on}}}^{t_{\text{on}} + T_c} \left(\sum_{i=1}^{n_1} |U_i(t)| + \sum_{k=1}^{n_2} |V_k(t)|\right) dt = \Big[n_1 \theta + n_2 (1-\theta)\Big] I\, T_c(I, \theta); \tag{7}
$$

4. **综合时间–能量代价函数**：

$$
J(I, \theta) = \omega E(I, \theta) + (1 - \omega) T_c(I, \theta), \qquad \omega \in (0, 1). \tag{8}
$$

---

# 待定问题

这套方程 (1)–(8) 已经足够简洁、清晰。最后需要拍板的一个问题：**是完全锁定在"有限时间丰度控制 $(U_i, V_k)$"里把"控植物 vs. 控传粉者"和"成本优化"做透，还是需要额外加一节对比生态调控（改善 $r_u, r_v$）？**

---

> 与调研报告的对应关系：式 (4)–(5) 即调研中的「2D 降维决策地图」；式 (6)(8) 即调研中的「能量与时间代价指标（对齐 Liu et al. *Chaos* 2024）」。调研提出的 5 项定理（鞍结消除阈值、$\frac{4}{3}$ 最优能量律、反噬上界、协方差能量理论、Cauchy–Schwarz 分配律）都将在 (1)–(8) 上证明。
