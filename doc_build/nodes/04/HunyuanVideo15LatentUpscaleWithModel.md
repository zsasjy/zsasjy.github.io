> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Hunyuan Video 15 Latent 使用模型放大（HunyuanVideo15LatentUpscaleWithModel）

<div class="node-meta"><code>HunyuanVideo15LatentUpscaleWithModel</code><span>model/latent/hunyuan video</span><span>角色：潜空间处理</span></div>

Hunyuan Video 15 Latent Upscale With Model 节点可提高潜在图像表示的分辨率。它首先使用选定的插值方法将潜在样本放大到指定尺寸，然后使用专门的 Hunyuan Video 1.5 放大模型对放大结果进行细化以提高质量。

## 参数

| 参数               | 类型                   | 默认 / 范围                                    | 说明                                                       |
| ---------------- | -------------------- | ------------------------------------------ | -------------------------------------------------------- |
| `model`          | LATENT_UPSCALE_MODEL | —（连线输入）                                    | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `samples`        | LATENT · 潜空间         | —（连线输入）                                    | LATENT。采样器的输入/输出，需 VAE 解码才能看图。                           |
| `upscale_method` | COMBO                | nearest-exact、bilinear、area、bicubic …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。                 |
| `width`          | INT                  | 0 \~ 16384，步长 8                            | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。             |
| `height`         | INT                  | 0 \~ 16384，步长 8                            | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                     |
| `crop`           | COMBO                | disabled、center                            | disabled 拉伸变形；center 居中裁切保持比例。                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：KSampler / VAEEncode / EmptyLatentImage
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `model`、`samples`、`upscale_method`（bilinear） 开始填就能跑起来。典型接法：`KSampler` → 本节点 → `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![HunyuanVideo15LatentUpscaleWithModel 端口与连线示意](/svg/HunyuanVideo15LatentUpscaleWithModel.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[空Latent视频（Hunyuan）](/nodes/04/EmptyHunyuanLatentVideo.md) · [空Latent视频（Hunyuan1.5）](/nodes/04/EmptyHunyuanVideo15Latent.md)
