---
title: AI辅助3D动画制作与大模型学习总结
date: 2026-12-02
category: 技术
tags: [3D动画, 角色PV, 大模型, Attention, 开源模型, 学习路线]
draft: false
---

# AI辅助3D动画制作与大模型学习总结

> 目标是独立制作《崩坏：星穹铁道》角色终结技级别的技能 PV：从角色原画 → 3D 建模 → 骨骼绑定 → 动作生成 → 镜头演出 → 特效配乐的完整流程，尽量用开源大模型降低成本。本篇同时整理了开源模型清单、3D 核心概念、GPU 租赁选型，以及大模型原理学习笔记（神经网络 / Embedding / Attention）和后续学习计划。

## 一、最终目标

独立制作类似《崩坏：星穹铁道》角色终结技的高质量技能 PV，实现从角色原画、3D 建模、骨骼绑定、动作生成，到镜头演出、视觉特效和音乐音效的完整创作流程。

尽可能采用开源大模型降低制作成本，同时掌握底层技术原理，避免过度依赖 AI。

## 二、完整的 3D 制作技术体系

| 环节 | 工具 / 模型 |
| --- | --- |
| 角色原画 | 图像生成模型，T-Pose / A-Pose |
| 3D 建模 | Hunyuan3D / TRELLIS.2 |
| 重拓扑 | 优化网格结构与面数 |
| UV 展开 | 建立三维表面与二维贴图的映射 |
| 材质生成与贴图烘焙 | 颜色、法线、粗糙度、金属度 |
| 骨骼绑定与蒙皮 | UniRig / SkinTokens |
| 动作生成 | Kimodo / HY-Motion / Puppeteer |
| 动作重定向与动画修正 | Blender |
| 场景、镜头与视觉特效 | Blender / Godot |
| 音乐、音效与视频剪辑 | GarageBand / DaVinci Resolve |
| 最终作品 | 角色技能 PV |

## 三、值得研究的开源模型

| 模型 | 开发机构或团队 | 功能 |
| --- | --- | --- |
| [Hunyuan3D](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 腾讯 | 3D 建模与材质生成 |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 微软 | 高精度 3D 生成 |
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR) | Tripo、Stability AI | 轻量级 3D 生成 |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) | Tripo 研究团队等 | 自动骨骼绑定与蒙皮 |
| [SkinTokens](https://github.com/VAST-AI-Research/SkinTokens) | Tripo 研究团队 | 自动骨骼绑定 |
| [HY-Motion](https://github.com/Tencent-Hunyuan/HY-Motion-1.0) | 腾讯 | 文本生成人体动作 |
| [Kimodo](https://github.com/nv-tlabs/kimodo) | NVIDIA | 可控人体动作生成 |
| [UniMate](https://github.com/Friedrich-M/UniMate) | 高校研究团队 | 非人形骨骼动作生成 |
| [Puppeteer](https://github.com/Seed3D/Puppeteer) | 字节跳动等 | 视频驱动 3D 动画 |

此前讨论的模型显存、许可证和实际兼容性仍需在部署前核实，尚未完成整套流程的实测。

## 四、3D 制作核心概念

| 概念 | 本质 |
| --- | --- |
| Mesh | 描述物体几何形状的网格 |
| Retopology | 重新组织网格拓扑 |
| UV | 三维表面与二维贴图的映射 |
| Baking | 将表面细节等信息记录到贴图 |
| Rigging | 建立角色骨骼 |
| Skinning | 确定骨骼对网格顶点的影响 |
| Animation | 骨骼随时间变化的运动 |
| Retargeting | 不同骨骼体系之间的动作迁移 |
| IK | 根据末端位置反推关节姿态 |
| Shader | 控制物体如何被渲染 |

其中最重要的认识是：**人物外观、骨骼结构、运动数据是相互独立的。**

人形角色可以通过 Kimodo 生成动作，而西方龙等非人形角色需要采用通用骨骼动画模型、视频动作捕捉或程序化动画。

## 五、GPU 算力与租赁

| 显卡 | 显存 | 适用场景 |
| --- | --- | --- |
| T4 | 16GB | 轻量模型、初步测试 |
| L4 | 24GB | 中型生成模型 |
| RTX 3090 | 24GB | 模型推理与微调 |
| RTX 4090 | 24GB | 高性能模型推理 |
| A100 | 40/80GB | 大型模型与训练 |

除了显存，还需要考虑 GPU 算力、显存带宽、计算精度支持、CPU 核心数及系统内存。

可选算力平台：Google Colab、AutoDL、RunPod、Vast.ai、TensorDock。

现阶段优先使用 24GB 显存实例，按任务分别加载模型，不必同时运行所有模型。

## 六、大模型原理学习笔记

### 第一课：神经网络

神经网络本质上是一个可学习的复合函数：

$$
y = f_\theta(x)
$$

通过损失函数衡量预测误差，通过反向传播计算梯度，再通过梯度下降更新参数：

$$
\theta_{t+1} = \theta_t - \eta \nabla_\theta L
$$

激活函数负责引入非线性，否则多层线性网络仍然可以合并为单层线性变换。

### 第二课：Embedding

将文本、图片、动作等信息转化为向量表示。

假设一句话包含 $n$ 个 Token，每个 Token 具有 $d$ 维特征，则输入矩阵为：

$$
X \in \mathbb{R}^{n \times d}
$$

余弦相似度可以用于衡量向量之间的方向相似性：

$$
\operatorname{sim}(a,b) = \frac{a^\top b}{\|a\|\,\|b\|}
$$

### 第三课：Attention

注意力机制的本质是由输入数据动态决定的信息传播过程。

$$
Q = XW_Q, \quad K = XW_K, \quad V = XW_V
$$

$$
A = \operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)
$$

$$
Y = AV
$$

假设 5 个 Token、每个 Token 有 64 维特征，并且投影维度保持不变，三个中间量的含义是：

- $A \in \mathbb{R}^{n \times n}$：Token 关联权重；
- $V \in \mathbb{R}^{n \times d}$：待传播的特征；
- $Y = AV \in \mathbb{R}^{n \times d}$：融合后的特征。

其中：

$$
y_{ik} = \sum_{j=1}^{n} a_{ij}\, v_{jk}
$$

核心理解：

- Q、K 负责计算 Token 之间的关联。
- A 是 Token 层面的动态耦合矩阵。
- V 是 Token 能够提供的特征信息。
- Y 将 Token 之间的关联落实到各个特征维度。
- 单头 Attention 中，各特征维度共享同一组注意力权重。
- 多头 Attention 允许不同特征子空间拥有不同的注意力矩阵。

从复杂网络角度，可以将 Attention 理解为：

$$
\boxed{Y = A(X)\,XW_V}
$$

即一种可学习的、非线性的动态网络信息传播机制。

## 七、后续大模型学习计划

- ✅ 第 1 课：神经网络与反向传播
- ✅ 第 2 课：Embedding 与特征空间
- ✅ 第 3 课：Attention 注意力机制
- ⏭️ 第 4 课：Transformer 完整架构（**下一课**）
- 第 5 课：大模型训练与推理
- 第 6 课：VAE 与潜空间
- 第 7 课：Diffusion 扩散模型
- 第 8 课：DiT 与 Flow Matching
- 第 9 课：多模态模型
- 第 10 课：3D 生成与动作生成原理
- 第 11 课：LoRA 与模型微调
- 第 12 课：显存管理、量化与推理加速

## 八、第一个实践项目：8 秒角色终结技

**0–2 秒：觉醒**

![觉醒：眼睛特写](/images/2026-12/pv-awaken.jpg)

眼睛特写，角色缓缓抬头，营造压迫感。

**2–4 秒：蓄力**

![蓄力：举剑环绕](/images/2026-12/pv-charge.jpg)

能量汇聚，角色举剑，镜头环绕。

**4–6 秒：爆发**

![爆发：高速挥剑](/images/2026-12/pv-burst.jpg)

高速挥剑、剑气、空间扭曲、屏幕震动与音效。

**6–8 秒：收尾**

![收尾：镜头拉远](/images/2026-12/pv-finish.jpg)

镜头拉远，粒子消散，角色恢复姿态。

以上图片仅作为分镜风格参考。

## 九、长期学习方向

建议同时推进两条学习路线：

| 理论路线 | 创作路线 |
| --- | --- |
| 数学与深度学习 | 3D 建模 |
| Transformer | 骨骼动画 |
| Diffusion 与 Flow Matching | 材质与渲染 |
| 多模态生成 | Shader 与视觉特效 |
| 模型训练与优化 | 镜头语言与剪辑 |
| 独立理解和修改模型 | 独立制作角色 PV |

最终的发展方向可以定位为 **AI 技术美术（AI Technical Artist）+ 独立游戏开发者**。

不只是掌握如何使用 AI 生成素材，更要理解这些素材背后的数学结构、生成原理以及如何进行艺术化控制。

**以理论理解技术，以实践检验理论，以完整作品作为学习的最终成果。**
