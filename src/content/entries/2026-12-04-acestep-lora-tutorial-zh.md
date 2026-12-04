---
title: 译：ACE-Step 1.5 LoRA 训练官方教程（中文全文）
date: 2026-12-04
category: 技术
tags: [ace-step, lora, lokr, AI音乐, 微调, 教程翻译]
---

ACE-Step 1.5 官方英文文档 `docs/en/LoRA_Training_Tutorial.md` 的完整中文翻译，作为上一条 [Colab 版 LoRA 微调提示词存档](/2026-12-04-acestep-colab-lora-prompt/) 的官方参考对照。截图来自原仓库 `docs/pics/`，已存到本站。

## 硬件要求

| 显存 | 说明 |
|------|------|
| 16 GB（最低） | 大体够用，但较长的歌曲可能爆显存 |
| 20 GB 及以上（推荐） | 可处理全长歌曲；训练期间显存占用通常在 17 GB 左右 |

> **注意：** 训练前的预处理阶段，你可能需要重启 Gradio 多次来释放显存。具体时机见下文步骤。

## 免责声明

本教程以 **Nayutan星人（ナユタン星人）** 的专辑《ナユタン星からの物体Y》（13 首）为演示，训练 500 epochs（batch size 1）。**本教程仅用于学习 LoRA 微调的教育目的，请使用你自己的原创作品训练 LoRA。**

作为开发者，我个人喜欢 NayutalieN 的作品，选择了他们的一张专辑作为示例。若权利持有人认为本教程侵犯了您的合法权益，请立即联系我们，收到有效通知后我们将移除相关内容。

技术应当被合理合法地使用。请尊重艺术家的创作，杜绝任何**损害**原创艺术家名誉、权利或利益的行为。

---

## 数据准备

> **提示：** 如果你不熟悉编程，可以把这份文档交给 Claude Code / Codex CLI / Cursor / Copilot 等 AI 编程工具，让它们替你完成脚本任务。

### 总览

每首歌的训练数据由以下几部分组成：

1. **音频文件** — 支持格式：`.mp3`、`.wav`、`.flac`、`.ogg`、`.opus`
2. **歌词** — 与音频同名的 `.lyrics.txt` 文件（为向后兼容也支持 `.txt`）
3. **标注数据** — 包括 `caption`（描述）、`bpm`、`keyscale`（调式）、`timesignature`（拍号）、`language`（语言）等元数据

### 标注数据格式

如果你已有完整标注数据，可以直接创建 JSON 文件，与音频、歌词放在同一目录。文件结构如下：

```
dataset/
├── song1.mp3               # 音频
├── song1.lyrics.txt        # 歌词
├── song1.json              # 标注（可选）
├── song1.caption.txt       # Caption（可选，也可写在 JSON 里）
├── song2.mp3
├── song2.lyrics.txt
├── song2.json
└── ...
```

JSON 文件结构（所有字段均可选）：

```json
{
    "caption": "A high-energy J-pop track with synthesizer leads and fast tempo",
    "bpm": 190,
    "keyscale": "D major",
    "timesignature": "4",
    "language": "ja"
}
```

如果没有标注数据，可以用后文介绍的方法获取。

### 歌词

歌词保存为与音频同名的 `.lyrics.txt` 文件，放在同一目录。请确保歌词准确。

扫描时的歌词文件查找优先级：

1. `{filename}.lyrics.txt`（推荐）
2. `{filename}.txt`（向后兼容）

#### 歌词转录

如果没有现成歌词文本，可以用以下工具转录：

| 工具 | 结构标签 | 准确率 | 易用性 | 部署方式 |
|------|----------|--------|--------|----------|
| [acestep-transcriber](https://huggingface.co/ACE-Step/acestep-transcriber) | 无 | 可能有误 | 较难（需部署模型） | 自托管 |
| [Gemini](https://aistudio.google.com/) | 有 | 可能有误 | 容易 | 付费 API |
| [Whisper](https://github.com/openai/whisper) | 无 | 可能有误 | 中等 | 自托管 / 付费 API |
| [ElevenLabs](https://elevenlabs.io/app/developers) | 无 | 可能有误 | 中等 | 付费 API（免费额度较多） |

本项目在 `scripts/lora_data_prepare/` 下提供了转录脚本：

- `whisper_transcription.py` — 通过 OpenAI Whisper API 转录
- `elevenlabs_transcription.py` — 通过 ElevenLabs Scribe API 转录

两个脚本都支持 `process_folder()` 方法批量处理整个文件夹。

#### 人工校对与清洗（必须）

转录出的歌词可能包含错误，**必须人工检查并修正**。

如果你用的是 LRC 格式歌词，需要去掉时间戳。一个简单的清洗示例：

```python
import re

def clean_lrc_content(lines):
    """Clean LRC file content by removing timestamps"""
    result = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Remove timestamps [mm:ss.x] [mm:ss.xx] [mm:ss.xxx]
        cleaned = re.sub(r"\[\d{2}:\d{2}\.\d{1,3}\]", "", line)
        result.append(cleaned)

    # Remove trailing empty lines
    while result and not result[-1]:
        result.pop()

    return result
```

#### 结构标签（可选）

在歌词里带上结构标签（如 `[Verse]`、`[Chorus]`）有助于模型学习歌曲结构。不带结构标签也可以训练。

> **提示：** 可以用 [Gemini](https://aistudio.google.com/) 给现有歌词添加结构标签。

示例：

```
[Intro]
La la la...

[Verse 1]
Walking down the empty street
Echoes dancing at my feet

[Chorus]
We are the stars tonight
Shining through the endless sky

[Bridge]
Close your eyes and feel the sound
```

### 自动标注

#### 1. 获取 BPM 和调式

用 [Key-BPM-Finder](https://vocalremover.org/key-bpm-finder) 在线获取 BPM 和调式标注：

1. 打开网页，点击 **Browse my files** 选择要处理的音频文件（一次处理太多可能卡死页面——建议分批处理再合并 CSV）。处理在本地完成，文件不会上传到服务器。
   ![key-bpm-finder-0](/images/2026-12/acestep-key-bpm-finder-0.jpg)
2. 处理完成后点击 **Export CSV** 下载 CSV 文件。
   ![key-bpm-finder-1](/images/2026-12/acestep-key-bpm-finder-1.jpg)
3. CSV 文件内容示例：

   ```csv
   File,Artist,Title,BPM,Key,Camelot
   song1.wav,,,190,D major,10B
   song2.wav,,,128,A minor,8A
   ```

4. 把 CSV 文件放进数据集文件夹。如需带上 caption 数据，在 `Camelot` 后面加一列即可。

#### 2. 获取 Caption

Caption 可以通过以下方式获取：

- **用 acestep-5Hz-lm**（0.6B / 1.7B / 4B）— 通过 Gradio UI 的 Auto Label 功能（见后续步骤）
- **用 Gemini API** — 参考脚本 `scripts/lora_data_prepare/gemini_caption.py`，支持 `process_folder()` 批量处理，为每个音频生成：
  - `{filename}.lyrics.txt` — 歌词
  - `{filename}.caption.txt` — Caption 描述

---

## 数据预处理

数据准备好后，用 Gradio UI 进行数据审查和预处理。

> **重要：** 如果使用启动脚本，需要修改启动参数关闭服务预初始化：
>
> - **Windows**（`start_gradio_ui.bat`）：把 `if not defined INIT_SERVICE set INIT_SERVICE=--init_service true` 改为 `if not defined INIT_SERVICE set INIT_SERVICE=--init_service false`
> - **Linux/macOS**（`start_gradio_ui.sh`）：把 `: "${INIT_SERVICE:=--init_service true}"` 改为 `: "${INIT_SERVICE:=--init_service false}"`

启动 Gradio UI（通过启动脚本，或直接运行 `acestep/acestep_v15_pipeline.py`）。

### 第 1 步：加载模型

- **需要用 LM 生成 caption：** 初始化时选择想要的 LM 模型（acestep-5Hz-lm-0.6B / 1.7B / 4B）。
  ![00_select_model_to_load](/images/2026-12/acestep-00_select_model_to_load.jpg)
- **不需要 LM：** 不要选择任何 LM 模型。
  ![00_select_model_to_load_1](/images/2026-12/acestep-00_select_model_to_load_1.jpg)

### 第 2 步：加载数据

切到 **LoRA Training** 标签页，填入数据集目录路径，点击 **Scan**。

扫描器会自动识别以下文件：

| 文件 | 说明 |
|------|------|
| `*.mp3` / `*.wav` / `*.flac` / ... | 音频文件 |
| `{filename}.lyrics.txt`（或 `{filename}.txt`） | 歌词 |
| `{filename}.caption.txt` | Caption 描述 |
| `{filename}.json` | 标注元数据（caption / bpm / keyscale / timesignature / language） |
| `*.csv` | 批量 BPM / 调式标注（Key-BPM-Finder 导出） |

![01_load_dataset_path](/images/2026-12/acestep-01_load_dataset_path.jpg)

### 第 3 步：审查与调整数据集

- **Duration（时长）** — 自动从音频文件读取
- **Lyrics（歌词）** — 需要对应的 `.lyrics.txt` 文件（也支持 `.txt`）
- **Labeled（已标注）** — 有 caption 显示 ✅，否则 ❌
- **BPM / Key / Caption** — 从 JSON 或 CSV 文件加载
- 如果数据集不全是纯音乐，取消勾选 **All Instrumental**
- **Format Lyrics** 和 **Transcribe Lyrics** 目前禁用（尚未与 [acestep-transcriber](https://huggingface.co/ACE-Step/acestep-transcriber) 集成；直接用 LM 容易产生幻觉）
- 填入 **Custom Trigger Tag**（目前效果有限，除 `Replace Caption` 外任选即可）
- **Genre Ratio** 控制使用 genre 替代 caption 的样本比例。由于当前 LM 生成的 genre 描述远不如 caption 有信息量，保持为 0

![02_preview_dataset](/images/2026-12/acestep-02_preview_dataset.jpg)

### 第 4 步：Auto Label 自动标注

- 如果已有 caption，可跳过此步
- 如果数据缺 caption，用 LM 推理生成
- 如果缺 BPM / Key，先用 [Key-BPM-Finder](https://vocalremover.org/key-bpm-finder) 获取——直接用 LM 生成会产生幻觉

![03_label_data](/images/2026-12/acestep-03_label_data.jpg)

### 第 5 步：逐条审查与编辑

如有需要，可以逐条审查和修改数据。**每编辑完一条记得点 Save。**

![04_edit_data](/images/2026-12/acestep-04_edit_data.jpg)

### 第 6 步：保存数据集

填入保存路径，将数据集导出为 JSON 文件。

![05_save_dataset](/images/2026-12/acestep-05_save_dataset.jpg)

### 第 7 步：预处理生成 Tensor 文件

> **注意：** 如果之前用 LM 生成过 caption 且显存不足，先重启 Gradio 释放显存。重启时**不要选择 LM 模型**。重启后填入刚保存的 JSON 文件路径加载。

填入 tensor 文件保存路径，点击开始预处理，等待完成。

![06_preprocess_tensor](/images/2026-12/acestep-06_preprocess_tensor.jpg)

---

## 训练

> **注意：** 生成 tensor 文件后，同样建议重启 Gradio 释放显存。

1. 切到 **Train LoRA** 标签页，填入 tensor 文件路径，加载数据集。
2. 如果不熟悉训练参数，默认值一般就可以。

### 参数参考

| 参数 | 说明 | 建议值 |
|------|------|--------|
| **Max Epochs** | 根据数据集大小调整 | 约 100 首 → 500 epochs；10–20 首 → 800 epochs（仅供参考） |
| **Batch Size** | 显存充足可以加大 | 1（默认）；显存允许可以试 2 或 4 |
| **Save Every N Epochs** | checkpoint 保存间隔 | Max Epochs 少就设小，多就设大 |

> 以上数值仅供参考，请根据实际情况调整。

> **💡 LoKr 推荐：** LoKr 大幅提升了训练效率。原来一小时的训练现在只要 5 分钟——快 10 倍以上。这对消费级显卡训练非常关键。可以在 **Train LoKr** 标签页尝试 LoKr 训练，或用 [Side-Step](https://github.com/koda-dernet/Side-Step) 工具包走 CLI 工作流。详见（仓库内）`docs/sidestep/Training Guide.md`。

3. 点击 **Start Training**，等待训练完成。

![07_train](/images/2026-12/acestep-07_train.jpg)

---

## LoKr 训练（LoRA 的替代方案）

LoKr（Low-rank Kronecker product，低秩克罗内克积）是一种替代的 adapter 方法，用克罗内克分解代替低秩矩阵分解。相比标准 LoRA，LoKr 的训练时间显著缩短——原来一小时的训练通常 5 分钟左右就能完成——特别适合消费级显卡。

### LoKr 与 LoRA 的区别

| 方面 | LoRA | LoKr |
|------|------|------|
| 分解方式 | 低秩矩阵分解 | 克罗内克积分解 |
| 训练速度 | 基准 | 最快 10 倍 |
| 默认学习率 | 1e-4 | 0.03 |
| 默认 epochs | 10 | 500 |
| DoRA 支持 | 否 | 是（通过 `weight_decompose` 默认启用） |

### LoKr 参数

#### Adapter 专属参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| **lokr_linear_dim** | 64 | LoKr adapter 的线性维度（1-256） |
| **lokr_linear_alpha** | 128 | 线性 alpha 缩放因子（1-512，通常为 dim 的 2 倍） |
| **lokr_factor** | -1（自动） | 克罗内克因子。-1 让算法自动选择，手动设置时有效范围 1-8 |
| **lokr_decompose_both** | false | 对克罗内克积中的两个矩阵都做分解 |
| **lokr_use_tucker** | false | 使用 Tucker 分解做额外压缩 |
| **lokr_use_scalar** | false | 启用标量校准 |
| **lokr_weight_decompose** | true | 启用 DoRA（Weight-Decomposed Low-Rank Adaptation）模式 |

#### 共享训练参数

以下参数 LoRA 和 LoKr 训练共用：

| 参数 | LoRA 默认 | LoKr 默认 | 说明 |
|------|-----------|-----------|------|
| **learning_rate** | 1e-4 | 0.03 | 优化学习率 |
| **train_epochs** | 10 | 500 | 最大训练 epochs |
| **train_batch_size** | 1 | 1 | 训练 batch size |
| **gradient_accumulation** | 4 | 4 | 梯度累积步数（有效 batch = batch_size × accumulation） |
| **save_every_n_epochs** | 5 | 5 | checkpoint 保存频率 |
| **training_shift** | 3.0 | 3.0 | turbo 模型的时间步 shift |
| **training_seed** | 42 | 42 | 随机种子（保证可复现） |
| **gradient_checkpointing** | false | false | 用计算速度换更低显存占用。训练爆显存时开启 |
| **use_fp8** | false | 不适用 | 运行时支持时使用 FP8 精度（仅 LoRA） |

### 在 Gradio UI 中使用 LoKr

1. 切到 **Train LoKr** 标签页（在 Train LoRA 旁边）
2. 加载预处理好的 tensor 数据集（和 LoRA 训练用的是同一份 tensors）
3. 按需调整 LoKr 专属参数（默认值对大多数情况就够了）
4. 点击 **Start Training**，观察 loss 曲线
5. 训练完成后导出训练好的 adapter

### 通过 API 使用 LoKr

LoKr 训练也可以通过 HTTP API 调用：

```bash
curl -X POST http://localhost:8001/v1/training/start_lokr \
  -H 'Content-Type: application/json' \
  -d '{
    "tensor_dir": "/path/to/preprocessed/tensors",
    "output_dir": "./lokr_output",
    "lokr_linear_dim": 64,
    "lokr_linear_alpha": 128,
    "lokr_factor": -1,
    "lokr_weight_decompose": true,
    "learning_rate": 0.03,
    "train_epochs": 500,
    "train_batch_size": 1,
    "gradient_accumulation": 4,
    "save_every_n_epochs": 5
  }'
```

该端点与 LoRA 训练 API（`POST /v1/training/start`）结构一致，只是用 LoKr 专属参数替换了 LoRA 的 rank/alpha/dropout 字段。训练进度可复用 LoRA 的 status 和 stop 端点监控。

---

## 使用 LoRA

1. 训练完成后，**重启 Gradio** 并重新加载模型（不要选择 LM 模型）。
2. 模型初始化完成后，加载训练好的 LoRA 权重。
   ![08_load_lora](/images/2026-12/acestep-08_load_lora.jpg)
3. 开始生成音乐。

恭喜！你已完成整个 LoRA 训练流程。

---

## 用 Side-Step 做进阶训练

想要更强控制力的用户——包括修正版 timestep 采样、LoKR adapter、CLI 工作流、显存优化、梯度敏感性分析——可以使用社区开发的 **[Side-Step](https://github.com/koda-dernet/Side-Step)** 工具包，它是内置训练器之外的高级替代。其文档在本仓库 `docs/sidestep/` 目录下：

| 主题 | 说明 |
|------|------|
| Getting Started | 安装、前置条件、首次运行设置 |
| End-to-End Tutorial | 从原始音频到生成的完整流程 |
| Dataset Preparation | JSON schema、音频格式、元数据字段、自定义标签 |
| Training Guide | LoRA vs LoKR、corrected vs vanilla 模式、超参指南 |
| Using Your Adapter | 输出目录结构、Gradio 加载、LoKr 限制 |
| VRAM Optimization Guide | GPU 显存配置档与优化策略 |
| Estimation Guide | 用于定向训练的梯度敏感性分析 |
| Shift and Timestep Sampling | 训练 timestep 原理，以及 Side-Step 与内置训练器的差异 |
| Preset Management | 内置预设、保存/加载/导入/导出 |
| The Settings Wizard | 向导设置完整参考 |
| Model Management | Checkpoint 结构与微调支持 |
| Windows Notes | Windows 专属设置与 workaround |

---

*源文档：ACE-Step-1.5 仓库 `docs/en/LoRA_Training_Tutorial.md`。译文保留全部代码块与参数表原义，仅供学习参考。*
