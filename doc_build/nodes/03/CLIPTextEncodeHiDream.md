> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（HiDream）（CLIPTextEncodeHiDream）

<div class="node-meta"><code>CLIPTextEncodeHiDream</code><span>model/conditioning/hidream</span><span>角色：条件编码</span></div>

CLIPTextEncodeHiDream 节点使用不同的语言模型（CLIP-L、CLIP-G、T5-XXL 和 LLaMA）处理四个独立的文本输入，并将它们组合成单个 conditioning 输出。它使用相应的模型对每个文本输入进行分词，并通过调度编码方法将它们一起编码，从而同时利用多个语言模型实现更复杂的文本 conditioning。

## 参数

| 参数       | 类型           | 默认 / 范围 | 说明                               |
| -------- | ------------ | ------- | -------------------------------- |
| `clip`   | CLIP · 文本编码器 | —（连线输入） | 用于分词和编码的 CLIP 模型                 |
| `clip_l` | STRING       | 多行文本    | 供 CLIP-L 模型处理的文本输入。支持多行文本和动态提示词。 |
| `clip_g` | STRING       | 多行文本    | 供 CLIP-G 模型处理的文本输入。支持多行文本和动态提示词。 |
| `t5xxl`  | STRING       | 多行文本    | 供 T5-XXL 模型处理的文本输入。支持多行文本和动态提示词。 |
| `llama`  | STRING       | 多行文本    | 供 LLaMA 模型处理的文本输入。支持多行文本和动态提示词。  |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`clip_l`（多行文本）、`clip_g`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeHiDream 端口与连线示意](/svg/CLIPTextEncodeHiDream.svg)

## 同类节点

[HiDream-O1 参考图像](/nodes/03/HiDreamO1ReferenceImages.md)
