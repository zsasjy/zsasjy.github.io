> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（Kandinsky5）（CLIPTextEncodeKandinsky5）

<div class="node-meta"><code>CLIPTextEncodeKandinsky5</code><span>model/conditioning/kandinsky</span><span>角色：条件编码</span></div>

CLIP Text Encode (Kandinsky 5) 节点为 Kandinsky 5 模型准备文本提示词。它接收两个独立的文本输入，使用提供的 CLIP 模型对其进行分词，并将它们组合成单个 conditioning 输出，用于指导图像生成过程。

## 参数

| 参数          | 类型           | 默认 / 范围 | 说明                        |
| ----------- | ------------ | ------- | ------------------------- |
| `clip`      | CLIP · 文本编码器 | —（连线输入） | 用于对文本提示词进行分词和编码的 CLIP 模型。 |
| `clip_l`    | STRING       | 多行文本    | 主文本提示词。此输入支持多行文本和动态提示词。   |
| `qwen25_7b` | STRING       | 多行文本    | 次要文本提示词。此输入支持多行文本和动态提示词。  |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`clip_l`（多行文本）、`qwen25_7b`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeKandinsky5 端口与连线示意](/svg/CLIPTextEncodeKandinsky5.svg)

## 同类节点

[图像到视频（Kandinsky5）](/nodes/03/Kandinsky5ImageToVideo.md)
