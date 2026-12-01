> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeMageFlowEdit（TextEncodeMageFlowEdit）

<div class="node-meta"><code>TextEncodeMageFlowEdit</code><span>model/conditioning/mage</span><span>角色：条件编码</span></div>

此节点编码编辑指令（提示词）以及一个或多个参考图像，用于 Mage-Flow-Edit 模型。它会将所有参考图像调整为目标输出分辨率，如果提供了 VAE，则将它们编码到潜在空间，并将参考潜在向量附加到条件输出中。同时会生成一个尺寸与采样输入匹配的空白潜在张量，确保其宽高始终与输出宽度和高度一致。

## 参数

| 参数                | 类型                | 默认 / 范围         | 说明                                                 |
| ----------------- | ----------------- | --------------- | -------------------------------------------------- |
| `clip`            | CLIP · 文本编码器      | —（连线输入）         | 用于分词和编码文本提示词的 CLIP 模型。                             |
| `prompt`          | STRING            | 多行文本            | 要应用的编辑指令（正向提示词）。                                   |
| `negative_prompt` | STRING            | 多行文本            | 用于避免生成的负向提示词。默认：空字符串（留空时内部使用空格）。显示在界面的高级部分。        |
| `images`          | COMFY_AUTOGROW_V3 | —（连线输入）         | 要编辑的参考图像。所有参考图像在编码前都会调整为输出分辨率。                     |
| `width`           | INT               | 0 \~ 8192，步长 16 | 输出宽度（像素）。如果设为 0，则使用第一个参考图像的宽度。始终向下取整为 16 的倍数。默认：0。 |
| `height`          | INT               | 0 \~ 8192，步长 16 | 输出高度（像素）。回落行为与宽度相同。默认：0。                           |
| `batch_size`      | INT               | 1 \~ 4096       | 要生成的潜在样本数量。默认：1。                                   |
| `vae`（选填）         | VAE · 自编码器        | —（连线输入）         | 用于将参考图像编码到潜在空间的 VAE 模型。如未提供，则不会向条件输出添加参考潜在向量。      |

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

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`negative_prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![TextEncodeMageFlowEdit 端口与连线示意](/svg/TextEncodeMageFlowEdit.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
