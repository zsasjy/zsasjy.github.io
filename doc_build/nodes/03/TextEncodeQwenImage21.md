> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeQwenImage21（TextEncodeQwenImage21）

<div class="node-meta"><code>TextEncodeQwenImage21</code><span>model/conditioning/qwen image</span><span>角色：条件编码</span></div>

TextEncodeQwenImage21 节点为 Qwen-Image 2.1 模型编码提示词和负面提示词，并可选择附加参考图像。参考图像会被文本编码器读取，并且在连接 VAE 时，还会被编码为 latent 并拼接到序列中，因此条件化数据同时携带文本指令和视觉参考。该节点返回正向和负向条件化数据，以及一个根据第一张参考图像调整大小的空 latent，可直接用于采样。

## 参数

| 参数                | 类型                | 默认 / 范围         | 说明                                                                                                 |
| ----------------- | ----------------- | --------------- | -------------------------------------------------------------------------------------------------- |
| `clip`            | CLIP · 文本编码器      | —（连线输入）         | 用于对提示词进行分词和编码的 Qwen-Image 2.1 文本编码器。                                                               |
| `prompt`          | STRING            | 多行文本            | 描述要生成的图像或要应用的编辑的文本提示词。支持多行输入和动态提示词。                                                                |
| `negative_prompt` | STRING            | 多行文本            | 描述结果应避免内容的文本提示词。支持多行输入和动态提示词。                                                                      |
| `resolution`      | INT               | 0 \~ 4096，步长 32 | 参考图像会被调整为大约 `resolution` x `resolution` 像素，尺寸为 32 的倍数，并保持宽高比。0 会保留每张参考图自身的尺寸，并舍入到 32 的倍数（默认：1024）。 |
| `images`          | COMFY_AUTOGROW_V3 | —（连线输入）         | 参考图像，会由文本编码器读取，并作为 VAE latent 拼接到序列中。可扩展槽位：最多可连接 16 张图像（`image_1` ... `image_16`）。                 |
| `vae`（选填）         | VAE · 自编码器        | —（连线输入）         | 用于将参考图像编码为参考 latent 的 VAE。省略时，参考图像仅通过文本编码器对结果进行条件化。                                                |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`negative_prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeQwenImage21 端口与连线示意](/svg/TextEncodeQwenImage21.svg)

## 同类节点

[QwenImage21Cache](/nodes/03/QwenImage21Cache.md) · [文本编码（QwenImageEdit）](/nodes/03/TextEncodeQwenImageEdit.md) · [文本编码（QwenImageEditPlus）](/nodes/03/TextEncodeQwenImageEditPlus.md)
