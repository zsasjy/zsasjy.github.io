> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ClipTextEncodeHunyuanDit（CLIPTextEncodeHunyuanDiT）

<div class="node-meta"><code>CLIPTextEncodeHunyuanDiT</code><span>model/conditioning/hunyuan image</span><span>角色：条件编码</span></div>

`CLIPTextEncodeHunyuanDiT` 节点将文本描述转换为 HunyuanDiT 模型能够理解的格式。它是一个为 HunyuanDiT 双文本编码器架构设计的高级 conditioning 节点，通过不同的分词器处理两个独立的文本输入，并将其结果组合为单个 conditioning 输出。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                                                   |
| ------- | ------------ | ------- | ---------------------------------------------------- |
| `clip`  | CLIP · 文本编码器 | —（连线输入） | 用于文本分词和编码的 CLIP 模型实例，是生成 condition 的核心。              |
| `bert`  | STRING       | 多行文本    | 通过 BERT 分词器进行编码的文本输入。建议使用短语和关键词。支持多行和动态提示。           |
| `mt5xl` | STRING       | 多行文本    | 通过 mT5-XL 分词器进行编码的文本输入。支持多行和动态提示（多语言）。可以使用完整句子和复杂描述。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`bert`（多行文本）、`mt5xl`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeHunyuanDiT 端口与连线示意](/svg/CLIPTextEncodeHunyuanDiT.svg)
