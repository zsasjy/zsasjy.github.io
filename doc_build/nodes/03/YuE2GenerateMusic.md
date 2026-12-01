> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# YuE2 生成音乐（YuE2GenerateMusic）

<div class="node-meta"><code>YuE2GenerateMusic</code><span>model/conditioning/yue2</span><span>角色：条件编码</span></div>

从风格、歌词和 ABC 记谱生成音乐 token 和声学条件。它返回条件数据以及生成的时长（秒），应将其提供给 Empty YuE2 Latent Audio 节点。如果 ABC 输入留空，则忽略所选模式并自动使用 off 模式。

## 参数

| 参数                   | 类型           | 默认 / 范围               | 说明                                                                       |
| -------------------- | ------------ | --------------------- | ------------------------------------------------------------------------ |
| `clip`               | CLIP · 文本编码器 | —（连线输入）               | 用于对音乐输入进行分词和编码的 CLIP 模型。                                                 |
| `style`              | STRING       | 多行文本                  | —                                                                        |
| `lyrics`             | STRING       | 多行文本                  | —                                                                        |
| `abc`                | STRING       | 多行文本                  | 连接 ABC 生成器或提供编辑后的乐谱。留空则自动使用 off 模式。默认值：""                                |
| `seed`               | INT          | ≥ 0                   | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。                                  |
| `mode`               | COMBO        | full、melody           | —                                                                        |
| `max_duration`       | FLOAT        | 0.04 \~ 900.0，步长 0.04 | 最大时长（秒）。对于长提示会自动缩短；生成可能会提前停止。默认值：360.0                                   |
| `temperature`        | FLOAT        | 0.0 \~ 5.0，步长 0.05    | 暖冷倾向，越高越暖。                                                               |
| `top_p`              | FLOAT        | 0.01 \~ 1.0，步长 0.01   | 核采样概率阈值。默认值：0.95（高级）                                                     |
| `top_k`              | INT          | 1 \~ 32768            | Top-k 采样限制。默认值：100（高级）                                                   |
| `repetition_penalty` | FLOAT        | 0.01 \~ 10.0，步长 0.01  | 应用于重复 token 的惩罚。默认值：1.2（高级）                                              |
| `cfg_scale`（选填）      | FLOAT        | 0.0 \~ 100.0，步长 0.01  | 风格和歌词的自回归引导。1.0 禁用 CFG，与 ABC 工作流匹配。使用 1.01 匹配原始的 off 模式引导。默认值：1.0（高级，可选） |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |
| seconds      | FLOAT        | 浮点 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`style`（多行文本）、`lyrics`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![YuE2GenerateMusic 端口与连线示意](/svg/YuE2GenerateMusic.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[SheetSage2 音频转 ABC](/nodes/03/SheetSage2AudioToABC.md) · [YuE2 生成 ABC](/nodes/03/YuE2GenerateABC.md)
