> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeJoyImageEdit（TextEncodeJoyImageEdit）

<div class="node-meta"><code>TextEncodeJoyImageEdit</code><span>model/conditioning/joyimage</span><span>角色：条件编码</span></div>

此节点将文本提示和可选图像编码为条件数据，用于 JoyImage 模型。它结合了 CLIP 文本编码器与可选的图像输入，以创建丰富的条件数据，从而引导图像生成或编辑任务。

## 参数

| 参数           | 类型                | 默认 / 范围 | 说明                   |
| ------------ | ----------------- | ------- | -------------------- |
| `clip`       | CLIP · 文本编码器      | —（连线输入） | 用于编码文本提示的 CLIP 模型    |
| `prompt`     | STRING            | 多行文本    | 文本提示内容。              |
| `vae`（选填）    | VAE · 自编码器        | —（连线输入） | 用于将图像编码到潜在空间的 VAE 模型 |
| `images`（选填） | COMFY_AUTOGROW_V3 | —（连线输入） | IMAGE 张量批次，可一次处理多张。  |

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

![TextEncodeJoyImageEdit 端口与连线示意](/svg/TextEncodeJoyImageEdit.svg)
