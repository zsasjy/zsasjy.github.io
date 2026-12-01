> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文本编码（QwenImageEdit）（TextEncodeQwenImageEdit）

<div class="node-meta"><code>TextEncodeQwenImageEdit</code><span>model/conditioning/qwen image</span><span>角色：条件编码</span></div>

TextEncodeQwenImageEdit 节点将文本提示和可选图像转换为用于图像生成或编辑的条件数据。它使用 CLIP 模型对输入进行分词，并可选地使用 VAE 对参考图像进行编码以生成参考潜变量。当提供图像时，会自动调整其大小以保持一致的处理尺度。

## 参数

| 参数          | 类型           | 默认 / 范围 | 说明                      |
| ----------- | ------------ | ------- | ----------------------- |
| `clip`      | CLIP · 文本编码器 | —（连线输入） | 用于文本和图像分词的 CLIP 模型      |
| `prompt`    | STRING       | 多行文本    | 文本提示内容。                 |
| `vae`（选填）   | VAE · 自编码器   | —（连线输入） | 可选 VAE 模型，用于将参考图像编码为潜变量 |
| `image`（选填） | IMAGE · 图像   | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。  |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeQwenImageEdit 端口与连线示意](/svg/TextEncodeQwenImageEdit.svg)

## 同类节点

[QwenImage21Cache](/nodes/03/QwenImage21Cache.md) · [TextEncodeQwenImage21](/nodes/03/TextEncodeQwenImage21.md) · [文本编码（QwenImageEditPlus）](/nodes/03/TextEncodeQwenImageEditPlus.md)
