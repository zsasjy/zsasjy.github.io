> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeZImageOmni（TextEncodeZImageOmni）

<div class="node-meta"><code>TextEncodeZImageOmni</code><span>model/conditioning/z-image</span><span>角色：条件编码</span></div>

TextEncodeZImageOmni 将文本提示词与最多三张可选参考图像一起编码为图像生成模型的条件格式。提示词会使用 CLIP 模型进行分词和编码，每张连接的图像可以选择性地由视觉编码器和/或 VAE 处理，从而将视觉参考与文本一起嵌入。此节点标记为实验性。

## 参数

| 参数                   | 类型                  | 默认 / 范围      | 说明                                                                   |
| -------------------- | ------------------- | ------------ | -------------------------------------------------------------------- |
| `clip`               | CLIP · 文本编码器        | —（连线输入）      | 用于对文本提示词进行分词和编码的 CLIP 模型。                                            |
| `prompt`             | STRING              | 多行文本         | 要编码的文本提示词。支持多行输入和动态提示词。                                              |
| `auto_resize_images` | BOOLEAN · 布尔        | true / false | 启用时（默认：True），输入图像会在 VAE 编码前自动调整大小，使其总像素面积接近 1024x1024，且尺寸会舍入为 8 的倍数。 |
| `image_encoder`（选填）  | CLIP_VISION · 视觉编码器 | —（连线输入）      | 可选的视觉编码器模型。如果提供，则用于编码输入图像，并将生成的嵌入添加到条件化数据中。                          |
| `vae`（选填）            | VAE · 自编码器          | —（连线输入）      | 可选的 VAE 模型。如果提供，则用于将输入图像编码为潜空间表示，这些表示会作为参考 latent 添加到条件化数据中。         |
| `image1`（选填）         | IMAGE · 图像          | —（连线输入）      | 第一张可选参考图像。                                                           |
| `image2`（选填）         | IMAGE · 图像          | —（连线输入）      | 第二张可选参考图像。                                                           |
| `image3`（选填）         | IMAGE · 图像          | —（连线输入）      | 第三张可选参考图像。                                                           |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`auto_resize_images`（True） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeZImageOmni 端口与连线示意](/svg/TextEncodeZImageOmni.svg)
