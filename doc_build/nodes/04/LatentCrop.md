> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪Latent（LatentCrop）

<div class="node-meta"><code>LatentCrop</code><span>model/latent/transform</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentCrop 节点用于对图像的潜在表示执行裁剪操作。它允许指定裁剪的尺寸和位置，从而实现对潜在空间的目标性修改。

## 参数

| 参数        | 类型           | 默认 / 范围          | 说明                                           |
| --------- | ------------ | ---------------- | -------------------------------------------- |
| `samples` | LATENT · 潜空间 | —（连线输入）          | LATENT。采样器的输入/输出，需 VAE 解码才能看图。               |
| `width`   | INT          | 64 \~ 16384，步长 8 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`  | INT          | 64 \~ 16384，步长 8 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `x`       | INT          | 0 \~ 16384，步长 8  | 确定裁剪区域的起始 x 坐标，影响裁剪在原始潜在表示中的位置。              |
| `y`       | INT          | 0 \~ 16384，步长 8  | 确定裁剪区域的起始 y 坐标，设定裁剪在原始潜在表示中的位置。              |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![LatentCrop 端口与连线示意](/svg/LatentCrop.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[翻转Latent](/nodes/04/LatentFlip.md) · [旋转Latent](/nodes/04/LatentRotate.md)
