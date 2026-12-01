> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（PixArtAlpha）（CLIPTextEncodePixArtAlpha）

<div class="node-meta"><code>CLIPTextEncodePixArtAlpha</code><span>model/conditioning/pixart</span><span>角色：条件编码</span></div>

对文本进行编码，并为 PixArt Alpha 设置分辨率条件。此节点处理文本输入，并添加宽度和高度信息，以创建专门针对 PixArt Alpha 模型的条件数据。它不适用于 PixArt Sigma 模型。

## 参数

| 参数       | 类型           | 默认 / 范围    | 说明                                           |
| -------- | ------------ | ---------- | -------------------------------------------- |
| `width`  | INT          | 0 \~ 16384 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT          | 0 \~ 16384 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `text`   | STRING       | 多行文本       | 要叠加的文字内容。                                    |
| `clip`   | CLIP · 文本编码器 | —（连线输入）    | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `width`（1024）、`height`（1024）、`text`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CLIPTextEncodePixArtAlpha 端口与连线示意](/svg/CLIPTextEncodePixArtAlpha.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
