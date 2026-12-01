> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（SDXLRefiner）（CLIPTextEncodeSDXLRefiner）

<div class="node-meta"><code>CLIPTextEncodeSDXLRefiner</code><span>model/conditioning/stable diffusion</span><span>角色：条件编码</span><span class="star">★ 常用节点</span></div>

此节点专为 SDXL Refiner 模型设计，通过引入美学评分和尺寸信息，将文本提示转换为条件信息，以增强生成任务的条件，从而提升最终的细化效果。它就像一位专业的艺术总监，不仅传达您的创作意图，还能为作品注入精确的美学标准与规格要求。 SDXL Refiner 是一个专门的细化模型，专注于在 SDXL 基础模型的基础上增强图像细节和质量。此过程类似于拥有一位修图师： 1. 首先，它接收基础模型生成的初步图像或文本描述 2. 然后，通过精确的美学评分和尺寸参数来引导细化过程 3. 最后，专注于处理图像的高频细节以提升整体质量 Refiner 可以通过两种方式使用： - 作为独立的细化步骤，对基础模型生成的图像进行后处理 - 作为专家集成系统的一部分，在生成过程的低噪声阶段接管处理

## 参数

| 参数       | 类型           | 默认 / 范围               | 说明                                           |
| -------- | ------------ | --------------------- | -------------------------------------------- |
| `ascore` | FLOAT        | 0.0 \~ 1000.0，步长 0.01 | —                                            |
| `width`  | INT          | 0 \~ 16384            | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT          | 0 \~ 16384            | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `text`   | STRING       | 多行文本                  | 要叠加的文字内容。                                    |
| `clip`   | CLIP · 文本编码器 | —（连线输入）               | 用于文本分词和编码的 CLIP 模型实例，是将文本转换为模型可理解格式的核心组件     |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `ascore`（6.0）、`width`（1024）、`height`（1024） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CLIPTextEncodeSDXLRefiner 端口与连线示意](/svg/CLIPTextEncodeSDXLRefiner.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[CLIP文本编码（SD3）](/nodes/03/CLIPTextEncodeSD3.md) · [CLIP文本编码（SDXL）](/nodes/03/CLIPTextEncodeSDXL.md)
