---
title: 重构显式公式：从三维回到50维只需乘一个固定的余弦基矩阵
date: 2026-12-29
category: 论文
tags: [重构, 余弦基, 显式表达, 降维, 无需训练]
draft: false
---

# 重构显式公式：从三维回到50维只需乘一个固定的余弦基矩阵

> 2026-12-29 方法细节（呼应[七章结构](/entries/2026-12-29-paper-seven-chapter-structure/)第三章的第二个核心公式）。从三维重构回 50 维，本质上就是**乘一个固定的余弦基矩阵**。降维矩阵和重构矩阵互为转置，均具有解析表达式——无需训练数据，也无需额外拟合重构参数。

---

## 1. 降维：50维 → 3维

$$
\mathbf{z}(0)=Q^T\mathbf{x}(0)
$$

其中 $Q$ 是一个 $50\times3$ 的余弦正交基矩阵。

## 2. 预测：独立求解三维ODE

$$
\dot{\mathbf{z}}=Q^TF([Q\mathbf{z}]_+,p)
$$

得到三个随时间变化的变量：

$$
\mathbf{z}(t)=\begin{bmatrix}z_0(t)\\z_1(t)\\z_2(t)\end{bmatrix}
$$

## 3. 重构：3维 → 50维

$$
\boxed{\hat{\mathbf{x}}(t)=[Q\mathbf{z}(t)]_+}
$$

展开就是

$$
\begin{bmatrix}\hat x_1\\\hat x_2\\\vdots\\\hat x_{50}\end{bmatrix}=\left[\begin{pmatrix}\phi_0(1)&\phi_1(1)&\phi_2(1)\\\phi_0(2)&\phi_1(2)&\phi_2(2)\\\vdots&\vdots&\vdots\\\phi_0(50)&\phi_1(50)&\phi_2(50)\end{pmatrix}\begin{pmatrix}z_0\\z_1\\z_2\end{pmatrix}\right]_+
$$

其中 $[\,\cdot\,]_+$ 表示将负丰度截断为零。

每个物种的丰度都有显式表达式：

$$
\boxed{\hat x_i(t)=\left[\frac{z_0(t)}{\sqrt{50}}+\frac{z_1(t)}{5}\cos\theta_i+\frac{z_2(t)}{5}\cos2\theta_i\right]_+}
$$

$$
\theta_i=\frac{(i-1/2)\pi}{50}
$$

## 整个方法的流程

$$
\underbrace{\mathbf{x}(0)}_{50\text{维}}\xrightarrow{\ Q^T\ }\underbrace{\mathbf{z}(0)}_{3\text{维}}\xrightarrow{\ \text{三维ODE}\ }\underbrace{\mathbf{z}(t)}_{3\text{维}}\xrightarrow{\ Q\ }\underbrace{\hat{\mathbf{x}}(t)}_{50\text{维}}
$$

**这恰恰是方法的一大优势。** 降维矩阵和重构矩阵互为转置，均具有解析表达式，无需训练数据，也无需额外拟合重构参数。

当然，由于舍弃了其余 47 个模态，这是一种近似重构。
