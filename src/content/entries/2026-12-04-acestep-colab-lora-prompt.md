---
title: 提示词存档：ACE-Step 1.5 国风纯音乐 LoRA 微调提示词（Colab 版）
date: 2026-12-04
category: 提示词
tags: [prompt, ace-step, lora, colab, AI音乐, 微调]
---

六首国风钢琴纯音乐（东风志、叹云兮、烟笼长安、倾尽天下、典狱司、牵丝戏）已经用 Gemini 完成国风风格标注，数据集校验闭环（官方数据模型反序列化通过、原音频与副本 SHA256 一致、Caption 与侧车一致）。本版提示词是**交接合同**：训练平台从本地 Windows 改为 Google Colab，标注已完成、明令不许重调 Gemini，直接交给 Antigravity 执行微调全流程。

这版提示词的设计重心不是「教 AI 怎么训」，而是给 AI 划三条边界：**已完成的不要重做、不确定的不要编造、免费的不要乱花钱**。

配套参考：ACE-Step 1.5 官方 LoRA 训练教程中文全译见 [译：ACE-Step 1.5 LoRA 训练官方教程](/entries/2026-12-04-acestep-lora-tutorial-zh/)。

原文完整归档如下。

## 原文归档

```text
你现在接手一个已经完成数据集标注的 ACE-Step 1.5 LoRA 微调项目。

训练平台为 Google Colab，不是在本地 Windows 训练。
请帮助我准备并运行可复现的 Colab 微调流程，完成数据预处理、LoRA 训练和生成验证。

请实际推进任务，不要只提供概念性教程。需要我执行登录、挂载 Google Drive、上传文件或连接 GPU 时，明确告诉我具体操作。

一、任务目标

使用六首已经标注的国风纯音乐训练 ACE-Step 1.5 LoRA，学习这批音乐的：
- 国风钢琴旋律与乐句特点
- 怀旧、抒情、克制的氛围
- 琶音与和弦伴奏织体
- 音色、空间感和动态变化

训练方式优先为标准 LoRA。不要直接替换为 LoKR、全参数微调或其他音乐模型。

本次已授权进行：
- Colab 环境准备
- 数据上传与路径迁移
- 数据预处理
- 本地于 Colab 运行时内的 LoRA 训练
- 保存 checkpoint
- 生成对照音频

不要购买付费服务、开通订阅或启动外部付费 GPU。
如果现有 Colab GPU 无法满足训练要求，说明限制和可选方案，不要擅自产生费用。

二、本地交付文件

以下是我的 Windows 文件路径，仅用于找到待上传文件，不能直接用于 Colab：

项目根目录：
C:\Users\yaya\Documents\Codex\2026-12-04\gemini-api-ace-step-1-5

正式数据集 JSON：
C:\Users\yaya\Documents\Codex\2026-12-04\gemini-api-ace-step-1-5\outputs\dataset.json

音频及同名 Caption/元数据：
C:\Users\yaya\Documents\Codex\2026-12-04\gemini-api-ace-step-1-5\outputs\dataset

辅助文件位于 outputs：
- metadata.json
- 中文分析报告.md
- captions.txt
- preparation_config.json
- verification.json
- completion_manifest.json
- usage_ledger.json
- README.txt
- analyses/track_01.json 至 track_06.json
- caption_prompt_v2.txt

六首原始音频：
1. 东风志.wav
2. 叹云兮.wav
3. 昼夜 - 【钢琴】烟笼长安_L.ogg
4. 昼夜 - 倾尽天下_H.ogg
5. 昼夜 - 典狱司 (钢琴版)_H.ogg
6. 牵丝戏.wav

如果你能访问我的本地文件，请先制作便于上传的独立数据包，并检查压缩包完整性。
如果不能访问，给出准确的打包和上传步骤，等待我上传；不要假装已经读取文件。

数据包应包含六首完整音频、正式 dataset.json、标注侧车以及核验所需元数据。
不需要上传 Gemini SDK、API Key、Python 环境、分析缓存或其他无关文件。

三、已完成工作与重要约束

六首已使用完整音频进行 Gemini 4 Hydrogen 分析，使用经过用户确认的国风提示词。
“东风志”的新版标注经过用户确认，其余五首按照相同流程完成。

已完成的检查：
- 官方数据模型反序列化
- 原音频与数据集副本 SHA256 一致
- 上传服务器记录的完整音频 SHA256 一致
- Caption 与原始模型响应、侧车文件一致
- Instrumental 标记一致
- 敏感信息检查

这些检查证明格式和文件一致性，不代表所有音乐学判断均经过人工核听。

不要重新调用 Gemini、重新上传音频到分析服务、重新生成 Caption 或生成歌词。
训练不需要 GEMINI_API_KEY 或 GOOGLE_API_KEY。
不要要求我把这些 Key 放进 Notebook 或 Google Drive。

当前正式结果以 dataset.json、metadata.json 和 captions.txt 为准。
annotation_review.json、caption_v2_proposal.json 和 东风志_v2_* 属于历史试验，不要用于覆盖正式标注。

原有文件中的 training_started=false、start_training=false，仅表示上一阶段没有开始训练。
本次已经授权进行 Colab 微调。

四、标注语义必须保留

六首统一：
- lyrics = "[Instrumental]"
- is_instrumental = true
- language = "instrumental"
- genre_ratio = 0
- prompt_override = "caption"
- custom_tag = ""
- tag_position = "prepend"

优先使用完整 Caption。
不要让简单 genre 标签或触发词替换 Caption。
不要因为“国风”而添加未确认的古筝、二胡、笛子等乐器。

正式数据中的：
- bpm = null
- keyscale = ""
- timesignature = ""

这是有意保留的不确定状态。
Gemini 与 Librosa 的估计、候选及分歧保存在 metadata.json 和中文报告中。

不要把候选直接当作确定真值，不要用随机值、0 或未经核验的结果填充。

如果当前训练实现要求非空字段：
先检查官方代码如何处理缺失元数据、默认条件或掩码。
使用正式支持的处理方式。
如确实无法继续，说明具体代码要求和需要我确认的选项，不要静默编造标注。

不生成实际歌词。
如果目录扫描或导入导致 Instrumental 状态变化，查明当前版本行为并修正导入方式，保持纯音乐语义。

五、首先核对官方实现和 Colab 资源

先阅读并核对：
https://github.com/ace-step/ACE-Step-1.5
https://github.com/ace-step/ACE-Step-1.5/blob/main/docs/en/LoRA_Training_Tutorial.md

同时检查实际检出版本的训练源码、依赖声明和命令帮助。
不要套用 ACE-Step 1.0 或其他项目的命令，不要编造参数。

首先检测：
- Colab GPU 型号与可用显存
- NVIDIA 驱动、PyTorch、CUDA、Python
- 系统内存和本地磁盘空间
- 当前官方训练流程的硬件要求
- 可用且兼容的基座模型
- 预处理、训练、保存、恢复和加载接口

固定并记录实际使用的仓库 commit、依赖版本和模型标识。
不要仅因为模型名称包含 base、turbo 等字样，就推断其训练能力；以当前官方实现为准。

优先采用官方支持、适合当前 GPU 的方案。
不要通过反复安装互相冲突的 CUDA/PyTorch 包来碰运气。

如果免费 Colab GPU 无法满足最低要求，请在大规模下载和长时间预处理前告知，不要承诺一定能够训练。

六、Colab 文件布局与持久化

区分：
- /content：运行时临时磁盘，适合读取训练数据和执行计算
- Google Drive：持久保存 Notebook、配置、日志、checkpoint 和最终产物

请设计清晰的目录结构，例如：

Google Drive:
ACE-Step-1.5-LoRA/
  input/
  runs/<run_id>/
    config/
    logs/
    checkpoints/
    adapters/
    samples/
    reports/

Colab 临时磁盘：
/content/ace_step_project/
/content/ace_step_data/
/content/ace_step_run/

可以根据官方实现调整名称，但必须记录实际路径。

重要要求：
1. 不直接使用 Windows 绝对路径。
2. 保留上传包中的原始 dataset.json。
3. 另生成 Colab 专用 dataset_colab.json。
4. 根据实际解压位置重建 audio_path。
5. 不要只把反斜杠替换为斜杠；必须检查每个目标文件实际存在。
6. 支持中文、空格和括号文件名，正确使用路径对象及参数列表。
7. 如果运行工具不支持中文路径，可建立英文编号工作副本，并保存与原文件的映射及 SHA256。
8. 训练输入优先复制到 /content，避免频繁从 Drive 读取大量小文件。
9. checkpoint 定期持久化到 Drive，不能只保存在临时磁盘。
10. 同步尚在写入的 checkpoint 时，使用工具支持的完整保存流程或临时目录加完成标记，避免保留损坏副本。

Notebook 必须包含明确的：
- GPU 检查
- Drive 挂载或上传入口
- 环境安装
- 数据检查与路径迁移
- 模型准备
- 预处理
- 训练配置
- 短测
- 正式训练
- checkpoint 恢复
- 生成验证
- 结果导出

安装、解压、预处理和训练步骤应可恢复，避免每次重新运行都删除成果。

七、数据预处理

1. 读取六首正式样本，检查 Caption、Instrumental 状态及实际时长。
2. 检查上传和解压后的音频 SHA256，与 metadata.json 中的记录比较。
3. 六首源音频为 44.1 kHz 双声道，时长约 153.53–234.92 秒。
4. 使用当前官方实现生成有效训练张量与清单。
5. 不运行 Auto Label、歌词转写或 Caption 重写。
6. 如必须重采样或转换格式，生成派生文件并记录，不覆盖原音频。
7. 检查默认时长上限、截断与随机裁切行为。
8. 不静默丢弃尾部；若必须切片，保存片段与原曲对应关系。
9. 不把高度相似的同曲片段分到训练和验证两边，并将结果当作独立泛化验证。
10. 核验每首或每个片段生成了有效、非空张量。

如果整个数据集都用于训练，请明确报告没有独立验证集。

八、训练策略

只有六首样本，应先建立可评估的基线，控制过拟合。
不要直接照搬大数据集的数百或上千 epoch。

根据当前官方实现与 GPU 确定配置，并完整记录：
- 基座模型、版本及来源
- LoRA rank、alpha、dropout、目标模块
- 学习率、优化器、调度器、warmup
- batch size、梯度累积、有效 batch size
- 混合精度、梯度检查点
- 时长限制、裁切和切片策略
- epochs、optimizer steps、随机种子
- 日志、checkpoint 和同步频率

区分 epoch、microbatch step 和 optimizer step，不要混淆训练量。

先执行少量 optimizer steps 的短测，确认：
- 数据加载正确
- loss 有限，无 NaN/Inf
- LoRA 参数确实参与训练并发生更新
- 基座按预期冻结
- 显存稳定
- checkpoint 可以保存并重新加载

短测通过后，执行规模受控的第一轮正式训练。
结合有效 batch size、训练步数、loss 和生成对照确定是否继续，不只追求更低训练 loss。

如显存不足，优先使用当前实现支持的：
- batch size 1
- 梯度累积
- 梯度检查点
- 合适的混合精度
- 支持的 offload 机制

不要静默删掉歌曲、改变训练方式或购买云 GPU。

如果短测可以可靠续训，复用 checkpoint；不能续训时如实记录。

九、Colab 中断和恢复

Colab 可能断开、回收或重置运行时。

请：
- 定期保存并持久化 checkpoint
- 在当前实现支持时保存 optimizer、scheduler、global step 和随机状态
- 提供从最近完整 checkpoint 恢复的独立单元格
- 恢复前检查基座、LoRA 配置、数据指纹和 checkpoint 完整性
- 如果只保存了 adapter 权重，不要宣称可以无损恢复全部训练状态
- 已完成的预处理应尽量复用，并核验与当前基座及配置兼容

不要使用违反平台规则的保活、自动点击或绕过运行时限制的方法。

如果运行时断开，先检查 Drive 已保存产物再决定下一步，避免从头重复训练。

十、生成验证

实际加载训练得到的 LoRA，比较：
- 相同基座，不加载 LoRA
- 相同基座，加载 LoRA

固定相同 prompt、seed、时长及其他主要参数，记录 LoRA 强度。

至少准备三条不同英文纯音乐提示词：
1. 宁静、怀旧的国风钢琴
2. 略带忧郁、流动琶音伴奏的国风钢琴
3. 情绪或织体有所变化的新提示词

不要只使用训练 Caption 原文。
不要要求复刻原曲名称或旋律。

保存可播放的基座/LoRA 对照音频，检查：
- 是否正常生成
- 是否出现人声、噪声或结构异常
- 风格、织体及氛围是否发生有意义的变化
- 是否仍能遵循不同提示词
- 是否出现明显重复或疑似记忆训练片段

不要把最后一个 checkpoint 自动称为最佳。
没有人工试听时，明确标为待试听候选，不声称已经获得人工确认。

十一、最终交付

所有关键产物保存到 Google Drive，并提供下载方式：

1. 可重新运行的 Colab Notebook。
2. 实际可加载的 LoRA 权重。
3. 基座名称、版本和兼容性说明。
4. 完整配置、训练与恢复命令。
5. 预处理清单及路径映射。
6. 实际训练量、耗时、显存、loss 和 checkpoint 记录。
7. 基座与 LoRA 的生成对照音频及参数。
8. 推荐 checkpoint 的依据和局限。
9. 中文训练报告。
10. 在 ACE-Step 中加载 LoRA 的操作说明。

不要将音频、数据集或权重公开上传到 Hugging Face、GitHub 等平台。
Google Drive 的共享权限也不要擅自改为公开。

执行过程中给出简短进展。
如果无法继续，说明真实阻塞点、已保留的产物，以及需要我完成的最少操作。
不要把 Notebook 编写完成、训练启动成功或短测成功当作正式训练完成。

现在先核对数据交接方式和 Colab GPU 条件，再持续推进预处理、LoRA 训练、持久化保存与生成验证。
```

## 这版提示词值得学的写法

- **烧钱步骤先封死**：开篇就写「不要重新调用 Gemini、不要重新生成 Caption、训练不需要 API Key、别要求把 Key 放进 Notebook」——标注阶段花过的钱一句一句焊死，防止接手的 AI「好心」把已完成的付费步骤重跑一遍
- **不确定性也是标注语义**：bpm=null、keyscale/timesignature 留空被明确声明为「有意保留的不确定状态」，禁止用随机值、0 或候选估计值填充；如果训练代码要求非空字段，要求 AI 先查官方代码对缺失元数据的处理方式，实在不行**停下来问**而不是静默编造——把「补齐看起来更完整」这条 LLM 本能直接堵住
- **验收定义逐级降权**：「Notebook 写完 ≠ 训练启动 ≠ 短测成功 ≠ 正式训练完成」被重复声明两次；最后一个 checkpoint 不许自动称最佳，没有人工试听只能标「待试听候选」——防止 AI 在每个里程碑抢跑宣布胜利
- **花钱边界写进合同**：不买服务、不开订阅、不启动外部付费 GPU；免费 GPU 训不了必须在「大规模下载和长时间预处理**之前**」叫停汇报——而不是下完了 17GB 再说训不了
- **临时盘/持久盘分工 + 防损坏副本**：/content 跑计算、Drive 存产物，checkpoint 定期持久化；同步「尚在写入」的 checkpoint 要用完整保存流程或「临时目录 + 完成标记」，断线恢复先查 Drive 产物再决定要不要重训——Colab 随时会杀运行时，这是按「一定会断」设计的
- **数据只有 6 首，反而更要防过拟合**：明令不照搬大数据集的数百 epoch，先做短测（loss 无 NaN、LoRA 参数真的在更新、基座冻结、checkpoint 可回读）再受控训练；同曲切片不许分到训练/验证两边冒充独立泛化——小数据集的诚实姿势
- **防幻觉条款成排**：不套用 ACE-Step 1.0 的命令、不因模型名带 base/turbo 就推断能力、不因「国风」就脑补古筝二胡笛子、不假装已读取本地文件——每一处都是 AI 最容易「想当然」的点，逐一写死
