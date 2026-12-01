> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文本编码（QwenImageEditPlus）（TextEncodeQwenImageEditPlus）

<div class="node-meta"><code>TextEncodeQwenImageEditPlus</code><span>model/conditioning/qwen image</span><span>角色：条件编码</span></div>

TextEncodeQwenImageEditPlus 节点处理一个文本提示词以及最多三张可选图像，用于生成图像生成或编辑任务所需的 conditioning 数据。它使用一个专用模板，先要求模型描述输入图像的关键特征，然后说明用户的文本指令应如何改变这些特征，因此编码结果既能理解图像内容，也能理解所要求的修改。当提供 VAE 时，该节点还会根据输入图像创建参考 latent。

## 参数

| 参数           | 类型           | 默认 / 范围 | 说明                             |
| ------------ | ------------ | ------- | ------------------------------ |
| `clip`       | CLIP · 文本编码器 | —（连线输入） | 用于分词和编码的 CLIP 模型               |
| `prompt`     | STRING       | 多行文本    | 文本提示内容。                        |
| `vae`（选填）    | VAE · 自编码器   | —（连线输入） | 可选，用于从输入图像生成参考 latent 的 VAE 模型 |
| `image1`（选填） | IMAGE · 图像   | —（连线输入） | 第一张图。                          |
| `image2`（选填） | IMAGE · 图像   | —（连线输入） | 第二张图。                          |
| `image3`（选填） | IMAGE · 图像   | —（连线输入） | —                              |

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

![TextEncodeQwenImageEditPlus 端口与连线示意](/svg/TextEncodeQwenImageEditPlus.svg)

## 同类节点

[QwenImage21Cache](/nodes/03/QwenImage21Cache.md) · [TextEncodeQwenImage21](/nodes/03/TextEncodeQwenImage21.md) · [文本编码（QwenImageEdit）](/nodes/03/TextEncodeQwenImageEdit.md)
