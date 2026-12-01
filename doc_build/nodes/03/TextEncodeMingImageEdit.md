> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Text Encode Ming Image Edit（TextEncodeMingImageEdit）

<div class="node-meta"><code>TextEncodeMingImageEdit</code><span>model/conditioning/ming image</span><span>角色：条件编码</span></div>

Text Encode Ming Image Edit 将文本提示词编码为用于 Ming 图像编辑的 CONDITIONING，并可选择混入参考图像。提示词和参考图像由 CLIP 模型进行分词；当连接 VAE 时，参考图像还会被编码为追加到 CONDITIONING 的 latent 帧。

## 参数

| 参数        | 类型                | 默认 / 范围 | 说明                                                                                       |
| --------- | ----------------- | ------- | ---------------------------------------------------------------------------------------- |
| `clip`    | CLIP · 文本编码器      | —（连线输入） | 用于对提示词和参考图像进行分词的 CLIP 模型。                                                                |
| `prompt`  | STRING            | 多行文本    | 文本提示内容。                                                                                  |
| `images`  | COMFY_AUTOGROW_V3 | —（连线输入） | IMAGE 张量批次，可一次处理多张。                                                                      |
| `vae`（选填） | VAE · 自编码器        | —（连线输入） | 可选 VAE，用于将参考图像编码为追加到 CONDITIONING 的 latent 帧。没有 VAE 时，图像仅通过视觉塔（vision tower）对文本编码器进行条件化。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`images` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeMingImageEdit 端口与连线示意](/svg/TextEncodeMingImageEdit.svg)
