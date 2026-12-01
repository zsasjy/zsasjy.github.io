> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MiniMax Music3 文本编码（MiniMaxMusic3TextEncode）

<div class="node-meta"><code>MiniMaxMusic3TextEncode</code><span>model/conditioning/minimax music</span><span>角色：条件编码</span></div>

MiniMax Music3 Text Encode 使用 MiniMax Music3 CLIP 模型将文本描述和歌词转换为用于音乐生成的声学条件序列。该节点返回生成的 CONDITIONING 数据，以及根据输入的最大时长计算出的实际音频时长（以秒为单位）。

## 参数

| 参数             | 类型           | 默认 / 范围               | 说明                                                                   |
| -------------- | ------------ | --------------------- | -------------------------------------------------------------------- |
| `clip`         | CLIP · 文本编码器 | —（连线输入）               | 用于文本编码和条件序列生成的 MiniMax Music3 CLIP 模型。                               |
| `caption`      | STRING       | 多行文本                  | 描述要生成的音乐的文本。支持多行文本和动态提示词。                                            |
| `lyrics`       | STRING       | 多行文本                  | —                                                                    |
| `seed`         | INT          | ≥ 0                   | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。                              |
| `max_duration` | FLOAT        | 0.04 \~ 360.0，步长 0.04 | 随机/限制范围上界。                                                           |
| `cfg_scale`    | FLOAT        | 0.0 \~ 100.0，步长 0.1   | 越高越贴提示词、对比越强，过高会过饱和/崩坏。SD1.5 7-8，SDXL 5-7，Flux 用 1（配合 FluxGuidance）。 |
| `top_k`        | INT          | 1 \~ 16384            | 用于声学 token 选择的 Top-k 采样值。默认：模型常量 CFG_TOP_K。高级参数。                     |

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

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`caption`（多行文本）、`lyrics`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![MiniMaxMusic3TextEncode 端口与连线示意](/svg/MiniMaxMusic3TextEncode.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
