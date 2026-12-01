> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（SDXL）（CLIPTextEncodeSDXL）

<div class="node-meta"><code>CLIPTextEncodeSDXL</code><span>model/conditioning/stable diffusion</span><span>角色：条件编码</span><span class="star">★ 常用节点</span></div>

此节点专门用于通过针对 SDXL 架构定制的 CLIP 模型对文本输入进行编码。它采用双编码器系统（CLIP-L 和 CLIP-G）来处理文本描述，从而生成更精确的图像。

## 参数

| 参数              | 类型           | 默认 / 范围    | 说明                                           |
| --------------- | ------------ | ---------- | -------------------------------------------- |
| `clip`          | CLIP · 文本编码器 | —（连线输入）    | 用于文本编码的 CLIP 模型实例。                           |
| `width`         | INT          | 0 \~ 16384 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`        | INT          | 0 \~ 16384 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `crop_w`        | INT          | 0 \~ 16384 | disabled 拉伸变形；center 居中裁切保持比例。               |
| `crop_h`        | INT          | 0 \~ 16384 | disabled 拉伸变形；center 居中裁切保持比例。               |
| `target_width`  | INT          | 0 \~ 16384 | —                                            |
| `target_height` | INT          | 0 \~ 16384 | —                                            |
| `text_g`        | STRING       | 多行文本       | SDXL 的 G 塔提示词，写整体场景与风格。                      |
| `text_l`        | STRING       | 多行文本       | SDXL 的 L 塔提示词，写细节与质感。                        |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`width`（1024）、`height`（1024） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CLIPTextEncodeSDXL 端口与连线示意](/svg/CLIPTextEncodeSDXL.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[CLIP文本编码（SD3）](/nodes/03/CLIPTextEncodeSD3.md) · [CLIP文本编码（SDXLRefiner）](/nodes/03/CLIPTextEncodeSDXLRefiner.md)
